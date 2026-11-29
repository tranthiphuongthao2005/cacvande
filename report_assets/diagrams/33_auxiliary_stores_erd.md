# D33. Kho dữ liệu phụ trợ và điều phối

**Chú thích hình:** Kho dữ liệu phụ trợ và điều phối. Các nhóm bảng thuộc database riêng; thuộc tính chi tiết nằm trong bảng T14 và schema SQL trích xuất.

**Nhận xét:** Nguồn xác nhận schema khai báo trong mã, không phải introspection database đang chạy. Không tồn tại foreign key xuyên PostgreSQL services.

**Phạm vi:** VERIFIED_FROM_SAVED_ARTIFACTS. Chương 5. Label `fig:auxiliary-stores-erd`.

**Nguồn:**

- `thesis-log-anomaly/app/producer_accounting.py`
- `thesis-log-anomaly/app/scenario_incident_store.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/context_integration_store.py`
- `thesis-log-anomaly/app/incident_handoff.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
