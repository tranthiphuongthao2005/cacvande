# Asymmetric Prototype Contrastive Loss (APCL)

**Đóng góp:** Kế thừa MeCoLog.

**Mục đích:** Phạt query Anomaly giống prototype Normal qua margin bất đối xứng.

**Input:** Support/query embeddings và labels 0/1; temperature; adaptive hoặc fixed margin.

**Output:** Scalar loss mean trên query; zero differentiable loss nếu episode thiếu support class/empty query.

## Quy trình triển khai

1. L 2 normalize support và query; tạo normalized class means.
2. Tính cosine sim_norm và sim_anom cho từng query.
3. Adaptive: delta=margin_scale*1[y=1]*Re LU(sim_norm); fixed: delta=fixed_margin*1[y=1].
4. Denominator logsumexp chứa (sim_norm+delta)/tau và sim_anom/tau.
5. Target logit dùng cosine của lớp đúng chưa cộng delta; trả mean negative log likelihood.

## Công thức theo mã

$$\delta_q=\lambda\mathbf1[y_q=1]\max(0,a_q),\quad a_q=z_q^\top c_N,\ b_q=z_q^\top c_A.$$
$$\mathcal L=-\frac1{|Q|}\sum_{q\in Q}\left[\frac{\mathbf1[y_q=0]a_q+\mathbf1[y_q=1]b_q}{\tau}-\log\left(e^{(a_q+\delta_q)/\tau}+e^{b_q/\tau}\right)\right].$$

## Pseudocode

```text
01  L2 normalize support và query; tạo normalized class means.
02  Tính cosine sim_norm và sim_anom cho từng query.
03  Adaptive: delta=margin_scale*1[y=1]*ReLU(sim_norm); fixed: delta=fixed_margin*1[y=1].
04  Denominator logsumexp chứa (sim_norm+delta)/tau và sim_anom/tau.
05  Target logit dùng cosine của lớp đúng chưa cộng delta; trả mean negative log likelihood.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Baseline 100 τ=0.07, margin_mode=adaptive, margin_scale=1.0. Config mặc định τ=0.2 nên phải trích argv thực chạy.

## Hạn chế

Loss chỉ điều chỉnh training baseline. LA-MP hiện cải tiến inference, không thay APCL và không retrain. Không suy tiêu chuẩn tuning khác từ chữ asymmetric.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/losses.py:83-155 (asymmetric_prototype_contrastive_loss)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/losses.py:83-155 (asymmetric_prototype_contrastive_loss)`.

```python
def asymmetric_prototype_contrastive_loss(
    z_support,
    y_support,
    z_query,
    y_query,
    temperature=0.2,
    margin_scale=1.0,
    margin_mode="adaptive",
    fixed_margin=0.0,
    warn_on_degenerate=True,
):
    """
    Asymmetric Prototype Contrastive Loss (APCL), episodic form.

    Labels: 0 = normal, 1 = anomaly

    Episodic prototypes from support:
        mu_norm = mean(z_support[y_support==0])
        mu_anom = mean(z_support[y_support==1])

    Unified query loss:
        delta(z_q, y_q) = 1[y_q==1] * ReLU(z_q . mu_norm)
        L_q = -log(
            exp(z_q . mu_{y_q} / tau) /
            (
                exp((z_q . mu_norm + delta) / tau) +
                exp(z_q . mu_anom / tau)
            )
        )
    """
    device = z_query.device
    z_support = torch.nn.functional.normalize(z_support, dim=1)
    z_query = torch.nn.functional.normalize(z_query, dim=1)
    y_support = y_support.view(-1)
    y_query = y_query.view(-1)

    support_norm_mask = (y_support == 0)
    support_anom_mask = (y_support == 1)
    if support_norm_mask.sum() == 0 or support_anom_mask.sum() == 0 or z_query.size(0) == 0:
        if warn_on_degenerate:
            warnings.warn(
                "APCL received a degenerate episode (missing support class or empty query); "
                "returning zero loss. Check episode sampler / label distribution.",
                RuntimeWarning,
                stacklevel=2,
            )
        return torch.tensor(0.0, device=device, requires_grad=True)

    mu_norm = z_support[support_norm_mask].mean(dim=0, keepdim=True)
    mu_anom = z_support[support_anom_mask].mean(dim=0, keepdim=True)
    mu_norm = torch.nn.functional.normalize(mu_norm, dim=1)
    mu_anom = torch.nn.functional.normalize(mu_anom, dim=1)

    sim_norm = torch.matmul(z_query, mu_norm.t()).squeeze(1)  # z_q . mu_norm
    sim_anom = torch.matmul(z_query, mu_anom.t()).squeeze(1)  # z_q . mu_anom

    anom_query = (y_query == 1).to(sim_norm.dtype)
    if margin_mode == "adaptive":
        # delta(z_q, y_q) = lambda * 1[y_q==anom] * ReLU(z_q . mu_norm)
        delta = margin_scale * anom_query * torch.relu(sim_norm)
    elif margin_mode == "fixed":
        delta = fixed_margin * anom_query
    else:
        raise ValueError(f"Unsupported APCL margin_mode: {margin_mode}")

    logit_norm = (sim_norm + delta) / temperature
    logit_anom = sim_anom / temperature
    denom_log = torch.logsumexp(torch.stack([logit_norm, logit_anom], dim=1), dim=1)

    target_sim = torch.where(y_query == 0, sim_norm, sim_anom)
    target_logit = target_sim / temperature
    loss = -(target_logit - denom_log).mean()
    return loss
```
