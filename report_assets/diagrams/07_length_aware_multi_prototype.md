# D07. Length-Aware Multi-Prototype

**Chú thích hình:** Length-Aware Multi-Prototype. Độ dài support quyết định phân nhóm; không thay encoder, checkpoint hoặc threshold.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 4. Label `fig:length-aware-multi-prototype`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:35-38 (anomaly_partition)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:48-54 (score)`
- `thesis-log-anomaly/app/prototypes.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
