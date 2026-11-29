# MeCoLog kế thừa

**Đóng góp:** Kế thừa; wrapper tái lập là phần bổ sung riêng.

**Mục đích:** Mã hóa ngữ nghĩa và tham số log để phát hiện bất thường theo prototype ở bài toán cross-system few-shot.

**Input:** Raw log BGL/HDFS, nhãn dataset, cấu hình và checkpoint.

**Output:** Embedding session CLS; anomaly score; metric/predictions CSV; checkpoint khi training.

## Quy trình triển khai

1. Tách session và label sidecar theo dataset; kiểm train/test không trùng line hoặc session.
2. Drain sinh template; SBERT sinh semantic vector; encode typed parameters.
3. Model.encode prepend CLS; ParamEncoder → GKI → Ro PE → Transformer.
4. Meta-training nguồn BGL cập nhật encoder bằng APCL trên episode.
5. Meta-testing HDFS dựng Normal/Anomaly prototypes từ support và chấm query.

## Công thức theo mã

$$z_i=\operatorname{L2Norm}(f_\theta(x_i,p_i)).$$
Model trả CLS; phép L 2 Norm thực hiện trong scorer/training loss, không nằm cuối Model.encode.

## Pseudocode

```text
01  Tách session và label sidecar theo dataset; kiểm train/test không trùng line hoặc session.
02  Drain sinh template; SBERT sinh semantic vector; encode typed parameters.
03  Model.encode prepend CLS; ParamEncoder → GKI → RoPE → Transformer.
04  Meta-training nguồn BGL cập nhật encoder bằng APCL trên episode.
05  Meta-testing HDFS dựng Normal/Anomaly prototypes từ support và chấm query.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Checkpoint baseline 100 có 1 layer, 8 heads, 768 chiều, 32 tensor; training audit ghi 100 episode BGL, seed 123. Nguồn: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json`.

## Hạn chế

Baseline ở workspace là bản kế thừa có fingerprint, chưa chứng minh toàn bộ file giống phát hành upstream. README nhắc một số script không tồn tại. Không có bằng chứng scoring MeCoLog live trên Microservices.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/model.py:207-252 (Model)`
- `tuanmartin-MeCoLog-8c446ac/meta_train.py:28-60 (sample_episode)`
- `tuanmartin-MeCoLog-8c446ac/meta_test.py:385-393 (compute_prototypes)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/model.py:207-252 (Model)`.

```python
class Model(nn.Module):
    def __init__(self, num_layers=4, max_params=8, key_vocab_size=2, char_vocab_size=129,
                 max_chars=16, dim=768, window_size=100, nhead=8, dim_feedforward=3072, dropout=0.1,
                 use_rope=True):
        super(Model, self).__init__()
        self.param_encoder = ParamEncoder(dim, key_vocab_size, char_vocab_size, max_chars)
        # +2: [CLS] + log events (window_size positions) with small margin
        rope_max = max(window_size + 2, 32)
        self.layers = nn.ModuleList([
            ParamAwareEncoderLayer(
                dim, nhead, param_dim=dim, dim_feedforward=dim_feedforward, dropout=dropout,
                batch_first=True, max_seq_len=rope_max,
            )
            for _ in range(num_layers)
        ])
        self.cls_token = nn.Parameter(torch.zeros(1, 1, dim))
        self.max_params = max_params
        self.max_chars = max_chars
        self.use_rope = use_rope
        for layer in self.layers:
            layer.use_rope = use_rope

    def encode(self, x, params=None):
        bsz, seq_len, _ = x.size()
        if params is None:
            key_idx = torch.zeros((bsz, seq_len, self.max_params), device=x.device, dtype=torch.long)
            type_idx = torch.zeros((bsz, seq_len, self.max_params), device=x.device, dtype=torch.long)
            val_idx = torch.zeros(
                (bsz, seq_len, self.max_params, self.max_chars), device=x.device, dtype=torch.long
            )
            num_val = torch.zeros((bsz, seq_len, self.max_params), device=x.device, dtype=x.dtype)
        else:
            key_idx, type_idx, val_idx, num_val = params
        param_vec = self.param_encoder(key_idx, type_idx, val_idx, num_val)

        cls_token = self.cls_token.expand(bsz, -1, -1)
        x = torch.cat([cls_token, x], dim=1)
        cls_params = torch.zeros((bsz, 1, param_vec.size(-1)), device=x.device, dtype=x.dtype)
        param_vec = torch.cat([cls_params, param_vec], dim=1)

        for layer in self.layers:
            x = layer(x, param_vec)
        return x[:, 0, :]

    def forward(self, x, params=None):
        return self.encode(x, params)
```
