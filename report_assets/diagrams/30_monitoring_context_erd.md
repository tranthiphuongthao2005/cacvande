# D30. ERD Monitoring và Context

**Chú thích hình:** ERD Monitoring và Context. Các nhóm bảng thuộc database riêng; thuộc tính chi tiết nằm trong bảng T14 và schema SQL trích xuất.

**Nhận xét:** Nguồn xác nhận schema khai báo trong mã, không phải introspection database đang chạy. Không tồn tại foreign key xuyên PostgreSQL services.

**Phạm vi:** VERIFIED_FROM_SAVED_ARTIFACTS. Chương 5. Label `fig:monitoring-context-erd`.

**Nguồn:**

- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/context_integration_store.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
