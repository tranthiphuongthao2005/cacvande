# T20. Danh sách Benchmark Scenario

Chương 7; label `tab:benchmark-scenarios`.

| Scenario | Kỳ vọng HTTP | Cơ chế | Root service (lab) | Trạng thái | Nguồn |
| --- | --- | --- | --- | --- | --- |
| normal | 201 | None | None | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |
| timeout | 504 | response_timeout | product | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |
| unavailable | 503 | service_unavailable | product | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |
| database | 503 | database_connection_failure | order | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |
| processing | 500 | processing_failure | order | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |
| retry | 502 | retry_exhaustion | product | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |
| cascade | 502 | cascading_dependency_failure | product | LIVE_SAVED scenario; không tương đương RCA độc lập | thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py |

Normal/Processing/Database/Timeout/Cascade có thêm campaign pipeline live; Unavailable/Retry có scenario/collection evidence, không tự nhận có full pipeline live.

Nguồn: thesis-log-anomaly/experiments/ground_truth.json; thesis-log-anomaly/experiments/run_scenario.py
