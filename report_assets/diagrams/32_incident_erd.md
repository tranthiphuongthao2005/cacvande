# D32. ERD Incident Management

**Chú thích hình:** ERD Incident Management. Các nhóm bảng thuộc database riêng; thuộc tính chi tiết nằm trong bảng T14 và schema SQL trích xuất.

**Nhận xét:** Nguồn xác nhận schema khai báo trong mã, không phải introspection database đang chạy. Không tồn tại foreign key xuyên PostgreSQL services.

**Phạm vi:** VERIFIED_FROM_SAVED_ARTIFACTS. Chương 5. Label `fig:incident-erd`.

**Nguồn:**

- `thesis-log-anomaly/app/incident_store.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
