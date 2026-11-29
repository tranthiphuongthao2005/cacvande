# D18. Automatic Log Monitoring

**Chú thích hình:** Automatic Log Monitoring. Cấu hình live đã lưu: polling 2 s, quiet 8 s, concurrency 1. Restart giữ checkpoint bền.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:automatic-log-monitoring`.

**Nguồn:**

- `thesis-log-anomaly/app/monitoring_worker.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/monitoring_client.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
