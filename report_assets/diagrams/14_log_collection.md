# D14. Quy trình thu thập log

**Chú thích hình:** Quy trình thu thập log. Không suy ra đầy đủ trace từ số log; parent span không nằm trong index ứng dụng.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:log-collection`.

**Nguồn:**

- `thesis-log-anomaly/app/telemetry.py`
- `thesis-log-anomaly/logging/filebeat.yml`
- `thesis-log-anomaly/logging/bootstrap.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
