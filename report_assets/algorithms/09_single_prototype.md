# Single-Prototype

**Đóng góp:** Kế thừa baseline; locked scorer tái lập.

**Mục đích:** Tạo một đại diện mỗi lớp support.

**Input:** Unit support embeddings; labels; unit query embedding.

**Output:** Hai centroids; anomaly score; prediction threshold 0.

## Quy trình triển khai

1. Lấy embeddings Normal và Anomaly theo support label.
2. Mỗi lớp lấy mean rồi L 2 normalize; từ chối centroid rỗng/norm quá nhỏ.
3. Tính cosine query với hai centroids.
4. Score=cosine_anomaly−cosine_normal; prediction=(score>0).

## Công thức theo mã

$$c(S)=\operatorname{L2Norm}\left(\frac1{|S|}\sum_{i\in S}z_i\right),\quad s(z)=z^\top c(A)-z^\top c(N).$$

## Pseudocode

```text
01  Lấy embeddings Normal và Anomaly theo support label.
02  Mỗi lớp lấy mean rồi L2 normalize; từ chối centroid rỗng/norm quá nhỏ.
03  Tính cosine query với hai centroids.
04  Score=cosine_anomaly−cosine_normal; prediction=(score>0).
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Final Single mean F1=0.647263, ROC-AUC=0.610388, FPR=0.0265; seed 1000 TN 100/FP 0/FN 51/TP 49. Nguồn: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`.

## Hạn chế

Một centroid Anomaly có thể không bao phủ các nhóm khác nhau. Kết quả hiện có chỉ trên query subset khóa; không diễn giải thành benchmark công bố.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:41-45 (unit_mean)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:48-54 (score)`
- `tuanmartin-MeCoLog-8c446ac/meta_test.py:385-393 (compute_prototypes)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:41-45 (unit_mean)`.

```python
def unit_mean(embeddings, group):
    require(bool(group), "Empty prototype")
    v = embeddings[group].mean(dim=0, keepdim=True)
    require(torch.isfinite(v).all().item() and v.norm().item() > 1e-12, "Invalid prototype norm")
    return F.normalize(v, dim=1)
```
