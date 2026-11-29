# D12. Kiến trúc Microservices nghiệp vụ

**Chú thích hình:** Kiến trúc Microservices nghiệp vụ. Kiểm tham chiếu bằng HTTP; không có distributed transaction hoặc FK xuyên service.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 5. Label `fig:microservices-architecture`.

**Nguồn:**

- `thesis-log-anomaly/app/api.py:86-264 (create_app)`
- `thesis-log-anomaly/app/storage.py`
- `thesis-log-anomaly/compose.yaml`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
