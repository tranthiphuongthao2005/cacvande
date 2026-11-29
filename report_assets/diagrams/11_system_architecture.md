# D11. Kiến trúc tổng thể hệ thống

**Chú thích hình:** Kiến trúc tổng thể hệ thống. Nhánh MeCoLog được khai báo nhưng chưa đủ readiness; live local đã dùng AUTO fallback RULE_BASED.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 5. Label `fig:system-architecture`.

**Nguồn:**

- `thesis-log-anomaly/compose.yaml`
- `thesis-log-anomaly/compose.pipeline-gemini.yaml`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/gemini_package_api.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
