# D13. ERD tổng quan các kho dữ liệu

**Chú thích hình:** ERD tổng quan các kho dữ liệu. Các nhóm bảng thuộc database riêng; thuộc tính chi tiết nằm trong bảng T14 và schema SQL trích xuất.

**Nhận xét:** Nguồn xác nhận schema khai báo trong mã, không phải introspection database đang chạy. Không tồn tại foreign key xuyên PostgreSQL services.

**Phạm vi:** VERIFIED_FROM_SAVED_ARTIFACTS. Chương 5. Label `fig:database-overview`.

**Nguồn:**

- `thesis-log-anomaly/app/storage.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/incident_store.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
