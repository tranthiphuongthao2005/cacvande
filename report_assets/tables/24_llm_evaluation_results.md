# T24. Kết quả LLM development đã lưu

Chương 8; label `tab:llm-evaluation-results`.

| Mode | Valid / n | ANALYZED / insufficient | Latency median ms | Input / output token | RCA / ESR / UCR | Nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| single_service | 10/10 | 2 / 8 | 3212.5725 | 7656 / 7270 | NOT_AVAILABLE; independent review missing | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json |
| cross_service | 10/10 | 6 / 4 | 3681.4210000000003 | 10152 / 9256 | NOT_AVAILABLE; independent review missing | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json |

20 outputs hợp lệ ≠20 RCA đúng. Latency/usage chỉ attempt cuối. Không trộn mock. Cost NOT_AVAILABLE. Scoring formal chưa có.

Nguồn: thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json; thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md
