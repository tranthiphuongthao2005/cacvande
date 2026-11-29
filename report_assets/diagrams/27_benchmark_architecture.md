# D27. Kiến trúc ba nhóm Benchmark

**Chú thích hình:** Kiến trúc ba nhóm Benchmark. A là locked final recovery; B không phải blind benchmark; C là local evaluation mẫu nhỏ.

**Nhận xét:** Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.

**Phạm vi:** SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE. Chương 7. Label `fig:benchmark-pipeline`.

**Nguồn:**

- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
