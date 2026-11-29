# C22. Token LLM Single / Cross

**Chú thích hình:** Tổng input/output token của 20 output hợp lệ trong run development.

**Nhận xét:** Cross dùng 10.152 input và 9.256 output token; Single dùng 7.656 và 7.270. Phạm vi này không khẳng định tổng billing của mọi attempt. estimated_cost không được lưu nên chi phí là NOT_AVAILABLE.

**Phạm vi:** VERIFIED_SAVED_DATA. Chương 8. Label `fig:llm-tokens`.

**Nguồn:**

- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/01-case-01-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/02-case-01-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/03-case-07-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/04-case-07-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/05-case-10-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/06-case-10-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/07-case-08-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/08-case-08-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/09-case-04-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/10-case-04-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/11-case-03-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/12-case-03-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/13-case-09-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/14-case-09-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/15-case-06-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/16-case-06-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/17-case-05-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/18-case-05-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/19-case-02-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/20-case-02-single_service.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
