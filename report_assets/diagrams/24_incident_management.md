# D24. Incident Management

**Chú thích hình:** Incident Management. OPEN cũng có thể → RESOLVED; RESOLVED có thể → OPEN. CLOSED terminal; update dùng expected_version.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:incident-management`.

**Nguồn:**

- `thesis-log-anomaly/app/incident_handoff.py`
- `thesis-log-anomaly/app/incident_store.py`
- `thesis-log-anomaly/app/incident_models.py`
- `thesis-log-anomaly/app/incident_dashboard_projection.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
