# C19. Trạng thái phân tích LLM

**Chú thích hình:** Số đầu ra ANALYZED và INSUFFICIENT_EVIDENCE của 10 cặp development.

**Nhận xét:** Cross ANALYZED 6/10, Single 2/10; đây là tỷ lệ model đưa ra phân tích. Nhãn vẫn DERIVED_UNVERIFIED nên không được gọi là Root Cause Accuracy.

**Phạm vi:** LIVE_OUTPUT_SAVED; DEVELOPMENT_NOT_BLIND; NOT_INDEPENDENTLY_SCORED. Chương 8. Label `fig:llm-analysis-status`.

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
