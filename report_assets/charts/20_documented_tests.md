# C20. Thống kê kiểm thử theo campaign

**Chú thích hình:** Số test PASS và SKIP theo các báo cáo lịch sử có phạm vi chồng lấn.

**Nhận xét:** Stage 9.6 ghi 284 PASS/10 SKIP; Stage 9.7 thêm 19 preflight PASS; pipeline ghi 247 PASS. Không cộng các campaign thành số test duy nhất. Skip của pipeline không được báo cáo riêng.

**Phạm vi:** DOCUMENTED_HISTORICAL_RESULTS; NOT_RERUN. Chương 8. Label `fig:documented-tests`.

**Nguồn:**

- `thesis-log-anomaly/docs/STAGE_9_6_INCIDENT_MANAGEMENT.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
