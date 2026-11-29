# D19. Context Retrieval và Context Package

**Chú thích hình:** Context Retrieval và Context Package. Giới hạn Context tối đa 512 raw documents; COMPLETE cần proof tin cậy, không suy từ quiet period.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:context-retrieval`.

**Nguồn:**

- `thesis-log-anomaly/app/context_store.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/app/context_integration_models.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
