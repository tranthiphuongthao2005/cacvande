# D22. Evidence Validation

**Chú thích hình:** Evidence Validation. Citation hợp lệ không tự chứng minh supports_claim hay nguyên nhân. Giữ CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:evidence-validation`.

**Nguồn:**

- `thesis-log-anomaly/app/llm_analysis.py:121-157 (prepare)`
- `thesis-log-anomaly/app/llm_analysis.py:166-216 (validate_model)`
- `thesis-log-anomaly/app/workflow_gemini.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
