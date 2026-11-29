# D05. Quy trình Meta-testing đã khóa

**Chú thích hình:** Quy trình Meta-testing đã khóa. Sơ đồ protocol locked final khác vòng lặp tổng quát trong meta_test.py. Không chạy lại final.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 3. Label `fig:meta-testing`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
