# D17. Hybrid Detection Router

**Chú thích hình:** Hybrid Detection Router. Live local: DOMAIN_NOT_VALIDATED → RULE_BASED. AUTO còn fallback khi model timeout, unavailable hoặc execution error.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:hybrid-detection-router`.

**Nguồn:**

- `thesis-log-anomaly/app/hybrid_detection.py:128-149 (route)`
- `thesis-log-anomaly/app/hybrid_detection.py:30-39 (blocker)`
- `thesis-log-anomaly/app/hybrid_detection.py:151-179 (score)`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
