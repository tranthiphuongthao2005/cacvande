# Gated Key Injection (GKI)

**Đóng góp:** Kế thừa MeCoLog.

**Mục đích:** Đưa thông tin tham số vào attention keys bằng cổng học được.

**Input:** Semantic states src và param vectors cùng event.

**Output:** K đã cộng parameter signal; Q/V giữ projection semantic.

## Quy trình triển khai

1. Tính q=q_proj(src), k_base=k_proj(src), v=v_proj(src).
2. Tính p_proj=LayerNorm(p_proj(params)); gate=sigmoid(gate_proj(params)).
3. Cộng k=k_base+gate*p_proj.
4. Chia heads và áp Ro PE lên Q/K trước attention.

## Công thức theo mã

$$Q=W_Qx+b_Q,\quad K_0=W_Kx+b_K,\quad V=W_Vx+b_V.$$
$$\widetilde p=\operatorname{LN}(W_pp+b_p),\quad g=\sigma(W_gp+b_g),\quad K=K_0+g\odot\widetilde p.$$
Các Linear có bias theo mặc định PyTorch trong constructor.

## Pseudocode

```text
01  Tính q=q_proj(src), k_base=k_proj(src), v=v_proj(src).
02  Tính p_proj=LayerNorm(p_proj(params)); gate=sigmoid(gate_proj(params)).
03  Cộng k=k_base+gate*p_proj.
04  Chia heads và áp RoPE lên Q/K trước attention.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Checkpoint khóa dùng dim=768, nhead=8 nên mỗi head có 96 chiều. Không có run ablation GKI mới trong nhiệm vụ này.

## Hạn chế

GKI không tự loại padding; biểu diễn tham số OOV có thể đổi distribution keys. Không khẳng định mức đóng góp riêng khi không có ablation tương ứng.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/model.py:120-204 (ParamAwareEncoderLayer)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/model.py:120-204 (ParamAwareEncoderLayer)`.

```python
class ParamAwareEncoderLayer(nn.Module):
    __constants__ = ['batch_first']

    def __init__(self, d_model, nhead, param_dim=8, dim_feedforward=3072, dropout=0.1,
                 layer_norm_eps=1e-5, batch_first=False, max_seq_len=2048, rope_base=10000.0,
                 device=None, dtype=None) -> None:
        super().__init__()

        factory_kwargs = {'device': device, 'dtype': dtype}
        self.d_model = d_model
        self.nhead = nhead
        self.head_dim = d_model // nhead
        if self.head_dim * nhead != d_model:
            raise ValueError("d_model must be divisible by nhead")

        self.q_proj = nn.Linear(d_model, d_model, **factory_kwargs)
        self.k_proj = nn.Linear(d_model, d_model, **factory_kwargs)
        self.v_proj = nn.Linear(d_model, d_model, **factory_kwargs)
        self.out_proj = nn.Linear(d_model, d_model, **factory_kwargs)

        self.p_proj = nn.Linear(param_dim, d_model, **factory_kwargs)
        self.gate_proj = nn.Linear(param_dim, d_model, **factory_kwargs)
        self.p_norm = nn.LayerNorm(d_model, eps=layer_norm_eps)

        # RoPE after GKI: relative position in Q/K attention (per-head dim must be even)
        self.rope = RotaryEmbedding(self.head_dim, max_len=max_seq_len, base=rope_base)
        self.use_rope = True

        self.dropout = nn.Dropout(dropout)
        self.dropout1 = nn.Dropout(dropout)
        self.norm1 = nn.LayerNorm(d_model, eps=layer_norm_eps)

        self.linear1 = nn.Linear(d_model, dim_feedforward, **factory_kwargs)
        self.activation = nn.GELU()
        self.linear2 = nn.Linear(dim_feedforward, d_model, **factory_kwargs)
        self.dropout2 = nn.Dropout(dropout)
        self.norm2 = nn.LayerNorm(d_model, eps=layer_norm_eps)

    def forward(self, src, params, src_mask=None, src_key_padding_mask=None):
        # src: (B, L, d_model), params: (B, L, param_dim)
        bsz, seq_len, _ = src.size()

        q = self.q_proj(src)
        k_base = self.k_proj(src)
        v = self.v_proj(src)

        p_proj = self.p_norm(self.p_proj(params))
        gate = torch.sigmoid(self.gate_proj(params))
        # GKI: content-augmented keys, then RoPE encodes relative order on Q and K
        k = k_base + gate * p_proj

        q = q.view(bsz, seq_len, self.nhead, self.head_dim).transpose(1, 2)
        k = k.view(bsz, seq_len, self.nhead, self.head_dim).transpose(1, 2)
        v = v.view(bsz, seq_len, self.nhead, self.head_dim).transpose(1, 2)

        if self.use_rope:
            cos, sin = self.rope(seq_len, q.device, q.dtype)
            q, k = apply_rotary_pos_emb(q, k, cos, sin)

        attn_weights = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.head_dim)

        if src_mask is not None:
            if src_mask.dim() == 2:
                attn_weights = attn_weights + src_mask.unsqueeze(0).unsqueeze(0)
            elif src_mask.dim() == 3:
                attn_weights = attn_weights + src_mask.unsqueeze(1)

        if src_key_padding_mask is not None:
            attn_weights = attn_weights.masked_fill(
                src_key_padding_mask.unsqueeze(1).unsqueeze(2), float('-inf'))

        attn_probs = torch.softmax(attn_weights, dim=-1)
        attn_probs = self.dropout(attn_probs)

        attn_out = torch.matmul(attn_probs, v)
        attn_out = attn_out.transpose(1, 2).contiguous().view(bsz, seq_len, self.d_model)
        attn_out = self.out_proj(attn_out)
        attn_out = self.dropout1(attn_out)
        src = self.norm1(src + attn_out)

        src2 = self.linear2(self.dropout(self.activation(self.linear1(src))))
        src2 = self.dropout2(src2)
        src = self.norm2(src + src2)

        return src
```
