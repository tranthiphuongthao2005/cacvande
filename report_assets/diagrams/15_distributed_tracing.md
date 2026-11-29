# D15. Distributed Tracing theo W3C

**Chú thích hình:** Distributed Tracing theo W3C. Không có Jaeger hoặc Tempo trong cấu hình đã kiểm kê; không vẽ backend tracing chưa tồn tại.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 6. Label `fig:distributed-tracing`.

**Nguồn:**

- `thesis-log-anomaly/app/api.py`
- `thesis-log-anomaly/app/telemetry.py`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
