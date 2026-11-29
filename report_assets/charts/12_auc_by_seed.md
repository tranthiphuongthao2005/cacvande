# C12. ROC-AUC theo random seed

**Chú thích hình:** ROC-AUC theo random seed trên cùng query HDFS final.

**Nhận xét:** LA-MP cải thiện chỉ số này ở 20/20 cặp seed. Các seed khảo sát biến thiên support, không phải biến thiên do retraining encoder.

**Phạm vi:** VERIFIED_SAVED_DATA. Chương 8. Label `fig:auc-by-seed`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
