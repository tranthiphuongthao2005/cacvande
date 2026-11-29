# Meta-learning theo episode trong mã nguồn

**Đóng góp:** Kế thừa episodic learning; baseline 100 wrapper tái lập.

**Mục đích:** Học encoder dùng support/query để chuyển miền với ít support có nhãn.

**Input:** BGL train; k_norm, k_anom, m_query; typed parameter arrays.

**Output:** Encoder cập nhật sau từng episode và checkpoint.

## Quy trình triển khai

1. sample_episode chọn support của mỗi lớp; query lấy từ pool không trùng support khi đủ mẫu.
2. Encode support và query với cùng model.
3. Chọn loss APCL/proto/supcon; baseline 100 dùng APCL.
4. optimizer.zero_grad; loss.backward; clip_grad_norm_(0.5); Adam.step.
5. Lặp số episode đã cấu hình và lưu state_dict net/optimizer.

## Công thức theo mã

$$\theta\leftarrow\operatorname{Adam}(\theta,\nabla_\theta\mathcal L_{episode}).$$
Ký hiệu này mô tả lời gọi optimizer; mã không triển khai inner-loop MAML hay cập nhật task-specific riêng.

## Pseudocode

```text
01  sample_episode chọn support của mỗi lớp; query lấy từ pool không trùng support khi đủ mẫu.
02  Encode support và query với cùng model.
03  Chọn loss APCL/proto/supcon; baseline100 dùng APCL.
04  optimizer.zero_grad; loss.backward; clip_grad_norm_(0.5); Adam.step.
05  Lặp số episode đã cấu hình và lưu state_dict net/optimizer.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Training audit argv: k_norm=2, k_anom=2, m_query=1; mỗi episode có 4 support và 2 query; 100 episode; lr 1 e-5, seed 123.

## Hạn chế

Sampler có thể lấy có hoàn lại khi pool nhỏ; phải kiểm điều kiện dữ liệu. Một checkpoint/seed train chưa đánh giá độ ổn định do huấn luyện lại.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/meta_train.py:28-60 (sample_episode)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100.py:34-116 (main)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/meta_train.py:28-60 (sample_episode)`.

```python
def sample_episode(x, y, p, k_norm, k_anom, m_query):
    normal_idx = np.where(y == 0)[0]
    anomaly_idx = np.where(y == 1)[0]

    s_norm = np.random.choice(normal_idx, size=k_norm, replace=len(normal_idx) < k_norm)
    s_anom = np.random.choice(anomaly_idx, size=k_anom, replace=len(anomaly_idx) < k_anom)

    remaining_norm = np.setdiff1d(normal_idx, s_norm)
    remaining_anom = np.setdiff1d(anomaly_idx, s_anom)

    # If support sampling (with replacement) covers all unique items in a class,
    # fall back to sampling query from the full class pool to keep episodes valid.
    query_norm_pool = remaining_norm if len(remaining_norm) > 0 else normal_idx
    query_anom_pool = remaining_anom if len(remaining_anom) > 0 else anomaly_idx
    q_norm = np.random.choice(query_norm_pool, size=m_query, replace=len(query_norm_pool) < m_query)
    q_anom = np.random.choice(query_anom_pool, size=m_query, replace=len(query_anom_pool) < m_query)

    support_idx = np.concatenate([s_norm, s_anom])
    query_idx = np.concatenate([q_norm, q_anom])

    xs = x[support_idx]
    ys = y[support_idx]
    xq = x[query_idx]
    yq = y[query_idx]

    if p is None:
        ps = None
        pq = None
    else:
        ps = (p[0][support_idx], p[1][support_idx], p[2][support_idx], p[3][support_idx])
        pq = (p[0][query_idx], p[1][query_idx], p[2][query_idx], p[3][query_idx])

    return xs, ys, ps, xq, yq, pq
```
