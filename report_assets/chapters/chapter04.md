# Chương 4. Cải tiến Length-Aware Multi-Prototype

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Động cơ và phạm vi thay đổi

LA-MP mở rộng một đại diện Anomaly thành tối đa hai đại diện theo độ dài support; vẫn dùng checkpoint baseline 100 và centroid Normal như Single. Phân nhóm nhằm giữ hai dạng biểu diễn Anomaly trong thực nghiệm development. Không khẳng định độ dài là nguyên nhân lỗi hoặc LA-MP giải quyết mọi domain. Nguồn `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/prototype_experiments_seed123/experiment_runs.csv`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`.

## Thuật toán và fallback

L 2 normalize từng embedding; tính normalized mean theo nhóm. Short có length≤4, long có length>4. Nếu một nhóm dưới hai mẫu thì dùng toàn Anomaly như Single. Query score=max cosine Anomaly−cosine Normal, anomaly nếu>0; không clustering và không route theo query length/label. Boundary 4 chọn trên development, đã khóa trước mở final. Source `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`; A10, D07/D09.

## Protocol so sánh công bằng

Mỗi seed 1000–1019 dùng PCG64 hoán vị Normal rồi Anomaly, lấy 10 mẫu/lớp; hai phương pháp cùng support IDs. Query 200 session cố định và disjoint support. Mean±SD dùng ddof=1. Các seed chia sẻ query/checkpoint, nên chỉ đo support sensitivity, không phải retraining hay 20 dataset độc lập. Nguồn protocol và final_runs.csv.

## Chi phí và triển khai

Số cosine/query từ 2 lên tối đa 3. Với 768 D float 32, sốbyte centroid là 2×768×4=6144 và 3×768×4=9216; đây là tính từ shape, không đo RAM toàn model. app/prototypes.py đóng gói pure scorer và overlap checks cho tích hợp tương lai; readiness domain Microservices vẫn chặn scoring. Source `thesis-log-anomaly/app/prototypes.py`, `thesis-log-anomaly/app/hybrid_detection.py`.

## Giới hạn kết luận

F1/ROC-AUC tăng trên final nhưng FPR tăng mạnh ở ngưỡng 0. Không tuning threshold bằng final, không chọn seed tốt nhất, không suy generalization trên trace Microservices. Báo cả MacroF 1 và Precision để tránh chọn metric thuận lợi. Source `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`, `THREATS_TO_VALIDITY.md`.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D07 | Length-Aware Multi-Prototype | diagrams/07_length_aware_multi_prototype.pdf | fig:length-aware-multi-prototype |
| D08 | So sánh hai cách dựng prototype | diagrams/08_prototype_comparison.pdf | fig:prototype-comparison |
| D09 | Lưu đồ thuật toán LA-MP | diagrams/09_lamp_flowchart.pdf | fig:lamp-flowchart |
| C02 | Phân bố độ dài session | charts/02_session_length_distribution.pdf | fig:session-length-distribution |
| C14 | Ảnh hưởng số lượng support | charts/14_support_samples.pdf | fig:support-samples |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T07 | So sánh Single-Prototype và LA-MP | tables/07_single_vs_lamp.tex | tab:single-vs-lamp |
| T08 | Kết quả thực nghiệm HDFS final: Mean ± SD | tables/08_experiment_results.tex | tab:experiment-results |
| T10 | Kết quả theo độ dài session | tables/10_length_results.tex | tab:length-results |
| T11 | Kết quả theo từng random seed | tables/11_seed_results.tex | tab:seed-results |

## Công thức và thuật toán

Các nhãn công thức: `eq:centroid`, `eq:lamp-partition`, `eq:lamp-score`.
- `A09`: [Single-Prototype](../algorithms/09_single_prototype.md).
- `A10`: [Length-Aware Multi-Prototype (LA-MP)](../algorithms/10_length_aware_multi_prototype.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/prototypes.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:35-38 (anomaly_partition)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:48-54 (score)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/prototype_experiments_seed123/experiment_runs.csv`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
