# T25. Kết quả kiểm thử theo module/campaign

Chương 8; label `tab:module-test-results`.

| Module/campaign | Kết quả báo cáo | Phạm vi | Loại | Nguồn |
| --- | --- | --- | --- | --- |
| Giai đoạn 1 | 14 PASS | Unit/API + PostgreSQL/W3C/scenarios | LIVE_INTEGRATION_REPORTED | thesis-log-anomaly/docs/VERIFICATION.md |
| LLM mock giai đoạn 5 | 40 PASS | LLM mock + regression | MOCK + LOCAL HTTP | thesis-log-anomaly/docs/LLM_VERIFICATION.md |
| Micro compatibility | 26 PASS | Pilot + schema + PostgreSQL regression | LIVE_COLLECTED; MODEL_FORWARD=false | thesis-log-anomaly/docs/SCORING_READINESS.md |
| Hybrid 9.2 | 25 unit +10 API +62 regression PASS; 10 PG SKIP | Model-ready là dependency-injected test double | OFFLINE/MOCK | thesis-log-anomaly/docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md |
| Incident 9.6 | 284 PASS;10 SKIP | 15 unit/API +11 pipeline +258 regression | OFFLINE/MOCK | thesis-log-anomaly/docs/STAGE_9_6_INCIDENT_MANAGEMENT.md |
| Stage 9.7 | 303 PASS;10 SKIP | 284 regression +19 preflight | OFFLINE; live campaign preparation | thesis-log-anomaly/docs/STAGE_9_7_READINESS.md |
| Pipeline regression latest | 247 PASS | Selected affected modules; skip NOT_REPORTED | DOCUMENTED_SAVED | thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md |
| 7A.7 baseline full regression | 130 PASS/1 FAIL | Processing fixture INTERMITTENT_UNRESOLVED | HISTORICAL_FAILURE_RETAINED | thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json |

Không chạy pytest trong nhiệm vụ này. Test source inventory riêng không phải kết quả thực thi; các suite chồng lấn nên không cộng.

Nguồn: thesis-log-anomaly/docs/VERIFICATION.md; thesis-log-anomaly/docs/LLM_VERIFICATION.md; thesis-log-anomaly/docs/SCORING_READINESS.md; thesis-log-anomaly/docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md; thesis-log-anomaly/docs/STAGE_9_6_INCIDENT_MANAGEMENT.md; thesis-log-anomaly/docs/STAGE_9_7_READINESS.md; thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md; thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json
