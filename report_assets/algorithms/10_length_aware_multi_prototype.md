# Length-Aware Multi-Prototype (LA-MP)

**Đóng góp:** Cải tiến phương pháp của nhóm ở inference.

**Mục đích:** Mở rộng đại diện Anomaly theo hai nhóm độ dài support, giữ baseline encoder.

**Input:** Unit support embeddings, Normal/Anomaly labels, true lengths từ manifest; unit query embedding.

**Output:** Một Normal và tối đa hai Anomaly centroids; score max cosine; fallback flag.

## Quy trình triển khai

1. Chọn support 10 mẫu mỗi lớp theo PCG64 seed 1000–1019; hai phương pháp dùng cùng IDs.
2. Chia Anomaly thành short(length≤4) và long(length>4); boundary đã chọn trên development.
3. Nếu một nhóm có <2 mẫu, fallback một nhóm toàn Anomaly; nếu không giữ hai nhóm.
4. Tạo normalized means cho Normal và các nhóm Anomaly.
5. Score=max cosine tới Anomaly centroids−cosine tới Normal; query không được route bằng length/label.
6. Anomaly nếu score>0; chấm metric bằng label sau inference, không dùng label query tạo prototype.

## Công thức theo mã

$$A_s=\{i\in A:\ell_i\le4\},\quad A_l=\{i\in A:\ell_i>4\},$$
$$\mathcal G=\begin{cases}\{A_s,A_l\},&\min(|A_s|,|A_l|)\ge2,\\\{A\},&\text{ngược lại},\end{cases}$$
$$s(z)=\max_{G\in\mathcal G}z^\top c(G)-z^\top c(N),\qquad\hat y=\mathbf1[s(z)>0].$$

## Pseudocode

```text
01  Chọn support10 mẫu mỗi lớp theo PCG64 seed1000–1019; hai phương pháp dùng cùng IDs.
02  Chia Anomaly thành short(length≤4) và long(length>4); boundary đã chọn trên development.
03  Nếu một nhóm có <2 mẫu, fallback một nhóm toàn Anomaly; nếu không giữ hai nhóm.
04  Tạo normalized means cho Normal và các nhóm Anomaly.
05  Score=max cosine tới Anomaly centroids−cosine tới Normal; query không được route bằng length/label.
06  Anomaly nếu score>0; chấm metric bằng label sau inference, không dùng label query tạo prototype.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Seed 1000 có 5 short/5 long Anomaly support; LA-MP TN 78/FP 22/FN 2/TP 98. Final 20 seed không có fallback. F1 tăng nhưng FPR mean 34.15%.

## Hạn chế

Không phải k-means hay dynamic query routing. Boundary 4 chưa được xác minh cho Microservices. Trên final, MacroF 1 giảm ở 9/20 seed; FPR tăng 31.50 điểm phần trăm.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:35-38 (anomaly_partition)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:48-54 (score)`
- `thesis-log-anomaly/app/prototypes.py:30-62 (PrototypeScorer)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:35-38 (anomaly_partition)`.

```python
def anomaly_partition(selected, support_lengths):
    short = [i for i in selected if support_lengths[i] <= BOUNDARY]
    long = [i for i in selected if support_lengths[i] > BOUNDARY]
    return [short, long] if min(len(short), len(long)) >= MIN_CLUSTER else [selected]
```
