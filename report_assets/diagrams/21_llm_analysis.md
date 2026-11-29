# D21. Quy trình phân tích bằng LLM

**Chú thích hình:** Quy trình phân tích bằng LLM. Live tự động dùng Gemini 2400 output token; run Single/Cross phát triển dùng 1200 token.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:llm-analysis`.

**Nguồn:**

- `thesis-log-anomaly/app/llm_analysis.py`
- `thesis-log-anomaly/app/llm_provider.py`
- `thesis-log-anomaly/app/gemini_package_api.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
