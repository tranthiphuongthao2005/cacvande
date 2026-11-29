# T26. Kết quả End-to-End live local

Chương 8; label `tab:end-to-end-results`.

| Scenario | HTTP | Detection match | Incident / Valid report | RCA status | Order completion → report s | Nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| normal | 201 | True | 0 / False | NOT_CALLED_NORMAL | N/A | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| processing | 500 | True | 1 / True | INSUFFICIENT_EVIDENCE | 33.215 | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| database | 503 | True | 1 / True | ANALYZED | 36.651 | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| timeout | 504 | True | 1 / True | ANALYZED | 28.875 | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| cascade | 502 | True | 1 / True | ANALYZED | 45.492 | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |

Đợt riêng LOCAL_AUTOMATIC_PIPELINE_EVALUATION: Normal0generation;4fault4reports;service-reference match2/4 chưa chấm độc lập. Replay/restart giữ4 generation. Full Stage9.7 campaign NOT_TESTED_LIVE.

Nguồn: thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json; thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json
