# D31. ERD Workflow và ngân sách generation

**Chú thích hình:** ERD Workflow và ngân sách generation. Các nhóm bảng thuộc database riêng; thuộc tính chi tiết nằm trong bảng T14 và schema SQL trích xuất.

**Nhận xét:** Nguồn xác nhận schema khai báo trong mã, không phải introspection database đang chạy. Không tồn tại foreign key xuyên PostgreSQL services.

**Phạm vi:** VERIFIED_FROM_SAVED_ARTIFACTS. Chương 5. Label `fig:workflow-erd`.

**Nguồn:**

- `thesis-log-anomaly/app/workflow_store.py`
- `thesis-log-anomaly/app/gemini_package_api.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
