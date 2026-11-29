# D04. Quy trình Meta-training

**Chú thích hình:** Quy trình Meta-training. Checkpoint đánh giá đã lưu: 100 episode, seed 123, APCL τ=0,07; khác mặc định config.py 2.000 episode.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 3. Label `fig:meta-training`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/meta_train.py`
- `tuanmartin-MeCoLog-8c446ac/dataloader.py`
- `tuanmartin-MeCoLog-8c446ac/losses.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
