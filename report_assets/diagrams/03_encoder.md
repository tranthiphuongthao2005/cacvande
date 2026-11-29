# D03. Encoder nhận biết tham số

**Chú thích hình:** Encoder nhận biết tham số. Model.encode hiện không truyền padding mask. Zero padding vẫn tham gia attention.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 2. Label `fig:encoder`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/model.py:84-117 (ParamEncoder)`
- `tuanmartin-MeCoLog-8c446ac/model.py:120-204 (ParamAwareEncoderLayer)`
- `tuanmartin-MeCoLog-8c446ac/model.py:229-249 (encode)`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
