# D16. Rule-based Detection R01–R08

**Chú thích hình:** Rule-based Detection R01–R08. R07 chỉ xét khi snapshot không truncated/invalid/conflicting. ANOMALY không đồng nghĩa root cause đã xác minh.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:rule-based-detection`.

**Nguồn:**

- `thesis-log-anomaly/app/rule_detection.py:79-104 (normalize)`
- `thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules)`
- `thesis-log-anomaly/app/rule_detection.py:126-153 (cascade_evidence)`
- `thesis-log-anomaly/app/rule_detection.py:156-203 (detect)`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
