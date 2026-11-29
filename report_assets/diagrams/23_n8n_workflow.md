# D23. Workflow n8n nhánh tự động

**Chú thích hình:** Workflow n8n nhánh tự động. Source workflow active=false; trạng thái Published live chỉ xác nhận trong runtime receipt và ảnh đã lưu.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:n8n-workflow`.

**Nguồn:**

- `thesis-log-anomaly/workflows/detection-gemini-incident.json`
- `thesis-log-anomaly/app/workflow_dispatcher.py`
- `thesis-log-anomaly/app/mock_analysis_api.py`
- `thesis-log-anomaly/app/gemini_package_api.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
