# D08. So sánh hai cách dựng prototype

**Chú thích hình:** So sánh hai cách dựng prototype. Trung bình 20 seed support; query 200 session dùng chung. Không phải 20 bộ dữ liệu độc lập.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 4. Label `fig:prototype-comparison`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
