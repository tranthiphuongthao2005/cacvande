# T27. Tổng hợp trạng thái triển khai

Chương 9; label `tab:implementation-status`.

| Thành phần | Nguồn đóng góp | Triển khai | Offline/mock | Live/xác minh | Nguồn |
| --- | --- | --- | --- | --- | --- |
| MeCoLog Encoder/GKI/RoPE/APCL | Kế thừa | IMPLEMENTED | OFFLINE_SAVED | NOT_TESTED_LIVE trên Microservices | tuanmartin-MeCoLog-8c446ac/model.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json |
| LA-MP | Cải tiến | IMPLEMENTED | OFFLINE_LOCKED_FINAL_RECOVERY | NOT_READY_FOR_SCORING trên Microservices | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| User/Product/Order + PostgreSQL | Xây dựng mới | IMPLEMENTED | UNIT + INTEGRATION_SAVED | LIVE_SAVED | thesis-log-anomaly/docs/VERIFICATION.md |
| ELK + Kibana | Xây dựng mới | IMPLEMENTED | CONFIG + SAVED_VERIFICATION | LIVE_SAVED | thesis-log-anomaly/experiments/elk_verification.json |
| Rule R01–R08 | Xây dựng mới | IMPLEMENTED | UNIT/MOCK_SAVED | LIVE_SAVED: 5 trace | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| Hybrid AUTO / RULE_BASED | Xây dựng mới | IMPLEMENTED | UNIT/MOCK_MODEL_READY_SAVED | LIVE_SAVED: fallback DOMAIN_NOT_VALIDATED | thesis-log-anomaly/app/hybrid_detection.py; thesis-log-anomaly/experiments/pipeline_runtime_001.json |
| Hybrid MECOLOG_ONLY | Xây dựng mới | IMPLEMENTED_GATE | MOCK_ROUTING_SAVED | 503 NOT_READY_FOR_SCORING | thesis-log-anomaly/docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md |
| Monitoring Worker | Xây dựng mới | IMPLEMENTED | OFFLINE/MOCK_SAVED | LIVE_SAVED + replay/restart | thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json |
| Context Retrieval/Integration | Xây dựng mới | IMPLEMENTED | OFFLINE/MOCK_SAVED | LIVE_SAVED; completeness PARTIAL/UNKNOWN | thesis-log-anomaly/app/context_integration_models.py; thesis-log-anomaly/experiments/context_verification.json |
| LLM mock | Xây dựng mới | IMPLEMENTED | MOCK_PROVIDER; HTTP local | LIVE_LOCAL_WITH_MOCK, không phải real LLM | thesis-log-anomaly/experiments/llm_mock_verification.json |
| Gemini LLM | Xây dựng mới | IMPLEMENTED | 20 development outputs + 4 pipeline reports | LIVE_SAVED; causal quality UNVERIFIED | thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| OpenAI adapter | Xây dựng mới | IMPLEMENTED | SDK_FIXTURE_SAVED | NOT_TESTED_LIVE | thesis-log-anomaly/app/llm_provider.py; thesis-log-anomaly/docs/LLM_VERIFICATION.md |
| Evidence Validation | Xây dựng mới | IMPLEMENTED | FACT/SCHEMA_SAVED | LIVE_SAVED; semantic claim review missing | thesis-log-anomaly/app/llm_analysis.py |
| n8n + Dispatcher | Xây dựng mới | IMPLEMENTED | STUB/LOCAL_MOCK_SAVED | LIVE_SAVED; execution 25–28 | thesis-log-anomaly/workflows/detection-gemini-incident.json; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| Incident/Dashboard | Xây dựng mới | IMPLEMENTED | UNIT/INTEGRATION_SAVED | LIVE_SAVED; 4 automatic incidents | thesis-log-anomaly/app/incident_store.py; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| LLM benchmark formal | Xây dựng mới | PREPARED_NOT_FORMALLY_LOCKED | FROZEN_EXPLORATORY; DERIVED_UNVERIFIED | BLOCKED_PROTOCOL_MISMATCH | thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json |
| Stage 9.7 isolated full campaign | Xây dựng mới | PREPARATION_ONLY | 303 PASS / 10 SKIP documented | NOT_TESTED_LIVE theo campaign cũ | thesis-log-anomaly/experiments/system_e2e_9_7/limitations.json |
| Local automatic pipeline evaluation | Xây dựng mới | EXECUTED_SAVED | 5 business cases + replay/restart | LIVE_SAVED; scope riêng Stage 9.7 | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |

LIVE_SAVED là bằng chứng quá khứ trong workspace; không xác nhận hệ thống đang chạy ở thời điểm tạo tài nguyên.

Nguồn: thesis-log-anomaly/docs/PROJECT_PROGRESS.md; thesis-log-anomaly/app/hybrid_detection.py; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json
