# D02. Quy trình tiền xử lý log

**Chú thích hình:** Quy trình tiền xử lý log. BGL window 20; HDFS window 50 trong pipeline tái lập. Nhãn không đưa vào feature encoder.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 3. Label `fig:log-preprocessing`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
