# T08. Kết quả thực nghiệm HDFS final: Mean ± SD

Chương 8; label `tab:experiment-results`.

| Phương pháp | Metric | Mean ± SD (ddof=1) | n seed | Nguồn |
| --- | --- | --- | --- | --- |
| single | binary_precision | 0.960272 ± 0.097115 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| single | binary_recall | 0.490000 ± 0.000000 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| single | binary_f1 | 0.647263 ± 0.025568 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| single | macro_f1 | 0.715204 ± 0.029507 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| single | roc_auc | 0.610388 ± 0.027943 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| single | average_precision | 0.747874 ± 0.015473 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| single | fpr | 0.026500 ± 0.064830 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | binary_precision | 0.734683 ± 0.128983 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | binary_recall | 0.867500 ± 0.085216 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | binary_f1 | 0.789659 ± 0.089109 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | macro_f1 | 0.756585 ± 0.115516 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | roc_auc | 0.911620 ± 0.044384 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | average_precision | 0.936257 ± 0.029334 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| length_two | fpr | 0.341500 ± 0.192389 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |

Tính lại từ 8.000 predictions đã lưu, 40 run, cùng 200 query; không chạy inference. Final lấy recovery; initial final lỗi serialization. FPR là tỷ lệ 0–1.

Nguồn: tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json
