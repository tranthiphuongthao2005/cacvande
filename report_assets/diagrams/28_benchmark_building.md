# D28. Quy trình xây dựng Benchmark LLM

**Chú thích hình:** Quy trình xây dựng Benchmark LLM. Đóng băng byte không đồng nghĩa nhãn đã được xác minh độc lập hoặc protocol formal đã đạt.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 7. Label `fig:benchmark-building`.

**Nguồn:**

- `thesis-log-anomaly/docs/BENCHMARK_7A8R_DATASET_FREEZE.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_REFERENCE_LABELS.md`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
