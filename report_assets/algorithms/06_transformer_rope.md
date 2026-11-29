# Transformer và Ro PE

**Đóng góp:** Kế thừa MeCoLog.

**Mục đích:** Mã hóa thứ tự tương đối và quan hệ trong chuỗi event.

**Input:** Q/K đã GKI, V, tần số Ro PE theo head dimension; semantic sequence có CLS.

**Output:** Hidden states sau attention, residual/LayerNorm, FFN; CLS cuối.

## Quy trình triển khai

1. Ro PE tạo inverse frequencies theo base 10000 và vị trí sequence; head_dim phải chẵn.
2. rotate_half chia đôi vector rồi ghép [-x 2, x 1]; Q và K xoay bằng cos/sin cache.
3. Attention dùng softmax(QKᵀ/sqrt(head_dim)); dropout rồi nhân V và out_proj.
4. Residual + LayerNorm; FFN Linear → GELU → Linear, dropout, residual + LayerNorm.
5. Model.encode lặp layers và trả x[:,0,:].

## Công thức theo mã

$$R(q)=q\odot\cos\phi+\operatorname{rotateHalf}(q)\odot\sin\phi,$$
$$\phi_{t,j}=t\cdot 10000^{-2j/d_h},\qquad H=\operatorname{softmax}\!\left(\frac{R(Q)R(K)^\top}{\sqrt{d_h}}\right)V.$$
Cos/sin được nhân bản hai nửa theo layout code; không thay bằng xoay cặp liền kề.

## Pseudocode

```text
01  RoPE tạo inverse frequencies theo base 10000 và vị trí sequence; head_dim phải chẵn.
02  rotate_half chia đôi vector rồi ghép [-x2,x1]; Q và K xoay bằng cos/sin cache.
03  Attention dùng softmax(QKᵀ/sqrt(head_dim)); dropout rồi nhân V và out_proj.
04  Residual + LayerNorm; FFN Linear → GELU → Linear, dropout, residual + LayerNorm.
05  Model.encode lặp layers và trả x[:,0,:].
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Cấu hình khóa: 1 layer, 8 heads, feedforward=3072, dropout=0.1; window HDFS 50. Model constructor mặc định 4 layers nhưng không dùng cho checkpoint đánh giá.

## Hạn chế

Layer có khả năng nhận padding mask nhưng Model.encode không truyền. Ro PE max_len hữu hạn và throw nếu vượt; log session bị truncate theo preprocessing.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/model.py:31-81 (RotaryEmbedding)`
- `tuanmartin-MeCoLog-8c446ac/model.py:21-28 (apply_rotary_pos_emb)`
- `tuanmartin-MeCoLog-8c446ac/model.py:120-204 (ParamAwareEncoderLayer)`
- `tuanmartin-MeCoLog-8c446ac/model.py:207-252 (Model)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/model.py:31-81 (RotaryEmbedding)`.

```python
class RotaryEmbedding(nn.Module):
    """
    RoPE frequencies for relative positional encoding (Su et al., RoFormer).
    Caches cos/sin up to max_len; call update(seq_len, device, dtype) if longer.
    """

    def __init__(self, head_dim, max_len=512, base=10000.0):
        super().__init__()
        if head_dim % 2 != 0:
            raise ValueError(f"RoPE requires even head_dim, got {head_dim}")
        self.head_dim = head_dim
        self.max_len = max_len
        self.base = base
        inv_freq = 1.0 / (
            base ** (torch.arange(0, head_dim, 2, dtype=torch.float32) / head_dim)
        )
        self.register_buffer("inv_freq", inv_freq, persistent=False)
        self._cache_len = 0
        self._cos_cached = None
        self._sin_cached = None

    def _build_cache(self, seq_len, device, dtype):
        t = torch.arange(seq_len, device=device, dtype=self.inv_freq.dtype)
        freqs = torch.outer(t, self.inv_freq)  # (seq_len, head_dim/2)
        emb = torch.cat((freqs, freqs), dim=-1)  # (seq_len, head_dim)
        cos = emb.cos().to(dtype)
        sin = emb.sin().to(dtype)
        return cos, sin

    def forward(self, seq_len, device, dtype):
        if seq_len > self.max_len:
            raise ValueError(
                f"Sequence length {seq_len} exceeds RoPE max_len={self.max_len}. "
                "Increase max_len in Model / ParamAwareEncoderLayer."
            )
        stale = (
            self._cos_cached is None
            or self._cache_len < seq_len
            or self._cos_cached.device != device
            or self._cos_cached.dtype != dtype
        )
        if stale:
            cos, sin = self._build_cache(seq_len, device, dtype)
            self._cos_cached = cos
            self._sin_cached = sin
            self._cache_len = seq_len
        else:
            cos = self._cos_cached[:seq_len]
            sin = self._sin_cached[:seq_len]
        # (1, 1, seq_len, head_dim) for broadcasting over batch and heads
        return cos.unsqueeze(0).unsqueeze(0), sin.unsqueeze(0).unsqueeze(0)
```
