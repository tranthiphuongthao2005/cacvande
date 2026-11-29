# D26. Sequence Cascade Failure

**Chú thích hình:** Sequence Cascade Failure. R07 yêu cầu chuỗi evidence đúng thời gian và endpoint; HTTP 502 đơn lẻ không đủ để kết luận cascade.

**Nhận xét:** Thứ tự thể hiện các ranh giới dịch vụ và nguồn bằng chứng; đây là sơ đồ dựng từ mã và artifact, không phải ảnh chụp một phiên chạy mới.

**Phạm vi:** VERIFIED_FROM_SAVED_ARTIFACTS. Chương 6. Label `fig:cascade-failure-sequence`.

**Nguồn:**

- `thesis-log-anomaly/app/api.py`
- `thesis-log-anomaly/app/rule_detection.py`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
