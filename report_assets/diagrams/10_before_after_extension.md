# D10. Kiến trúc trước và sau mở rộng

**Chú thích hình:** Kiến trúc trước và sau mở rộng. Đây là quan hệ phát triển hệ thống, không phải pipeline online chạy LA-MP.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 5. Label `fig:extended-architecture`.

**Nguồn:**

- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
