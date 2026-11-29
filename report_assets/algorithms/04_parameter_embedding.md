# Parameter Embedding

**Đóng góp:** Kế thừa ParamEncoder; wrapper typed preprocessing thuộc tái lập.

**Mục đích:** Giữ thông tin có kiểu của tham số song song semantic template.

**Input:** Explicit key=value hoặc wildcard span; vocabulary frozen từ BGL training.

**Output:** p_key, p_type, p_val, p_num với P=8/C=16; param vector 768 D mỗi event.

## Quy trình triển khai

1. Extract explicit assignments; phần wildcard không overlap dùng key pos:index; lấy tối đa 8 tham số.
2. Phân loại theo thứ tự IP → HEX → NUM → PATH → STR; PAD=0 và UNK=1 cho key/char.
3. NUM dùng signed log 1 p; PATH chuẩn hóa volatile segment; STR/PATH cắt 16 ký tự.
4. ParamEncoder cộng key embedding, type embedding, Linear số và Char CNN value theo mask kiểu.
5. Sum trên trục parameter để nhận một vector mỗi event.

## Công thức theo mã

$$g(v)=\operatorname{sign}(v)\log(1+|v|).$$
$$p_t=\sum_j[e_k(k_{tj})+e_{type}(r_{tj})+\mathbf1_{r=NUM}W_n g(v_{tj})+\mathbf1_{r\in\{STR,PATH\}}\operatorname{CharCNN}(v_{tj})].$$

## Pseudocode

```text
01  Extract explicit assignments; phần wildcard không overlap dùng key pos:index; lấy tối đa 8 tham số.
02  Phân loại theo thứ tự IP → HEX → NUM → PATH → STR; PAD=0 và UNK=1 cho key/char.
03  NUM dùng signed log1p; PATH chuẩn hóa volatile segment; STR/PATH cắt 16 ký tự.
04  ParamEncoder cộng key embedding, type embedding, Linear số và CharCNN value theo mask kiểu.
05  Sum trên trục parameter để nhận một vector mỗi event.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

HTTP status trong pilot: named key `key:status` có OOV 58/58; positional có OOV 0/58. Nguồn: `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`. Đây là cùng số đo tensor candidate, chưa có forward.

## Hạn chế

IP/HEX không dùng value CNN hoặc numeric branch trong ParamEncoder hiện tại, chỉ key/type. Embedding không khai padding_idx; zero ID không bảo đảm vector zero. NUM type ID cũng bằng 0.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/model.py:84-117 (ParamEncoder)`
- `tuanmartin-MeCoLog-8c446ac/preprocess/parameters.py:108-121 (encode_parameters)`
- `tuanmartin-MeCoLog-8c446ac/preprocess/parameters.py:60-81 (extract_parameters)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/model.py:84-117 (ParamEncoder)`.

```python
class ParamEncoder(nn.Module):
    def __init__(self, dim, key_vocab_size, char_vocab_size, max_chars,
                 type_vocab_size=5, char_emb_dim=32, char_conv_channels=64, char_kernel_size=3):
        super().__init__()
        self.key_emb = nn.Embedding(key_vocab_size, dim)
        self.type_emb = nn.Embedding(type_vocab_size, dim)
        self.num_linear = nn.Linear(1, dim)
        self.char_emb = nn.Embedding(char_vocab_size, char_emb_dim)
        self.char_conv = nn.Conv1d(
            char_emb_dim, char_conv_channels, kernel_size=char_kernel_size, padding=char_kernel_size // 2
        )
        self.char_proj = nn.Linear(char_conv_channels, dim)
        self.max_chars = max_chars

    def forward(self, key_idx, type_idx, val_chars, num_val):
        key_e = self.key_emb(key_idx)
        type_e = self.type_emb(type_idx)
        num_e = self.num_linear(num_val.unsqueeze(-1))

        num_mask = (type_idx == TYPE_NUM).unsqueeze(-1)
        str_or_path_mask = ((type_idx == TYPE_STR) | (type_idx == TYPE_PATH)).unsqueeze(-1)

        bsz, seq_len, n_params, _ = val_chars.size()
        flat_chars = val_chars.view(bsz * seq_len * n_params, self.max_chars)
        char_e = self.char_emb(flat_chars)
        char_e = char_e.transpose(1, 2)
        char_h = torch.relu(self.char_conv(char_e))
        char_pooled = torch.amax(char_h, dim=-1)
        val_e = self.char_proj(char_pooled).view(bsz, seq_len, n_params, -1)
        val_e = val_e * str_or_path_mask
        num_e = num_e * num_mask

        param_e = key_e + type_e + val_e + num_e
        return param_e.sum(dim=2)
```
