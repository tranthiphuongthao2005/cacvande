# Khảo sát hệ thống thực tế

- **MeCoLog Encoder/GKI/RoPE/APCL**: IMPLEMENTED; offline/mock: OFFLINE_SAVED; live: NOT_TESTED_LIVE trên Microservices. Nguồn `tuanmartin-MeCoLog-8c446ac/model.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json`.
- **LA-MP**: IMPLEMENTED; offline/mock: OFFLINE_LOCKED_FINAL_RECOVERY; live: NOT_READY_FOR_SCORING trên Microservices. Nguồn `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`.
- **User/Product/Order + PostgreSQL**: IMPLEMENTED; offline/mock: UNIT + INTEGRATION_SAVED; live: LIVE_SAVED. Nguồn `thesis-log-anomaly/docs/VERIFICATION.md`.
- **ELK + Kibana**: IMPLEMENTED; offline/mock: CONFIG + SAVED_VERIFICATION; live: LIVE_SAVED. Nguồn `thesis-log-anomaly/experiments/elk_verification.json`.
- **Rule R01–R08**: IMPLEMENTED; offline/mock: UNIT/MOCK_SAVED; live: LIVE_SAVED: 5 trace. Nguồn `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.
- **Hybrid AUTO / RULE_BASED**: IMPLEMENTED; offline/mock: UNIT/MOCK_MODEL_READY_SAVED; live: LIVE_SAVED: fallback DOMAIN_NOT_VALIDATED. Nguồn `thesis-log-anomaly/app/hybrid_detection.py; thesis-log-anomaly/experiments/pipeline_runtime_001.json`.
- **Hybrid MECOLOG_ONLY**: IMPLEMENTED_GATE; offline/mock: MOCK_ROUTING_SAVED; live: 503 NOT_READY_FOR_SCORING. Nguồn `thesis-log-anomaly/docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md`.
- **Monitoring Worker**: IMPLEMENTED; offline/mock: OFFLINE/MOCK_SAVED; live: LIVE_SAVED + replay/restart. Nguồn `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`.
- **Context Retrieval/Integration**: IMPLEMENTED; offline/mock: OFFLINE/MOCK_SAVED; live: LIVE_SAVED; completeness PARTIAL/UNKNOWN. Nguồn `thesis-log-anomaly/app/context_integration_models.py; thesis-log-anomaly/experiments/context_verification.json`.
- **LLM mock**: IMPLEMENTED; offline/mock: MOCK_PROVIDER; HTTP local; live: LIVE_LOCAL_WITH_MOCK, không phải real LLM. Nguồn `thesis-log-anomaly/experiments/llm_mock_verification.json`.
- **Gemini LLM**: IMPLEMENTED; offline/mock: 20 development outputs + 4 pipeline reports; live: LIVE_SAVED; causal quality UNVERIFIED. Nguồn `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.
- **OpenAI adapter**: IMPLEMENTED; offline/mock: SDK_FIXTURE_SAVED; live: NOT_TESTED_LIVE. Nguồn `thesis-log-anomaly/app/llm_provider.py; thesis-log-anomaly/docs/LLM_VERIFICATION.md`.
- **Evidence Validation**: IMPLEMENTED; offline/mock: FACT/SCHEMA_SAVED; live: LIVE_SAVED; semantic claim review missing. Nguồn `thesis-log-anomaly/app/llm_analysis.py`.
- **n8n + Dispatcher**: IMPLEMENTED; offline/mock: STUB/LOCAL_MOCK_SAVED; live: LIVE_SAVED; execution 25–28. Nguồn `thesis-log-anomaly/workflows/detection-gemini-incident.json; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.
- **Incident/Dashboard**: IMPLEMENTED; offline/mock: UNIT/INTEGRATION_SAVED; live: LIVE_SAVED; 4 automatic incidents. Nguồn `thesis-log-anomaly/app/incident_store.py; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.
- **LLM benchmark formal**: PREPARED_NOT_FORMALLY_LOCKED; offline/mock: FROZEN_EXPLORATORY; DERIVED_UNVERIFIED; live: BLOCKED_PROTOCOL_MISMATCH. Nguồn `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`.
- **Stage 9.7 isolated full campaign**: PREPARATION_ONLY; offline/mock: 303 PASS / 10 SKIP documented; live: NOT_TESTED_LIVE theo campaign cũ. Nguồn `thesis-log-anomaly/experiments/system_e2e_9_7/limitations.json`.
- **Local automatic pipeline evaluation**: EXECUTED_SAVED; offline/mock: 5 business cases + replay/restart; live: LIVE_SAVED; scope riêng Stage 9.7. Nguồn `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.

## Nguồn trích xuất chi tiết

- DIRECTORY_TREE.md: cây thư mục.
- SOURCE_ATLAS.md / source_symbols.json: tất cả Python module, hàm và phạm vi dòng.
- api_routes.json và T13: endpoints (bao gồm factory CRUD và inherited Gemini package routes).
- sql_schema.json / schema_complete.sql / T14: database schema.
- data_inventory.json: JSON/CSV/NPZ schemas/counts, archive members.
- document_index.json: tài liệu và cảnh báo theo thời điểm.
- T01/T02: công nghệ/version/environment.
- algorithms/: input/output/quy trình/công thức/pseudocode/ví dụ/hạn chế.

## Phạm vi đọc

Đã đọc toàn bộ văn bản công khai trong inventory và parse AST/JSON/CSV/JSONL/NPZ. ZIP chỉ lập member index; checkpoint, weights và ảnh không được diễn giải như source, chỉ băm byte hoặc QA ảnh chọn lọc. Không nạp checkpoint/deserialization pickle; không giải nén/quét lại toàn raw archive HDFS/BGL vì báo cáo dựa dữ liệu subset/results đã lưu. .env thực và môi trường phụ thuộc được loại khỏi nội dung công bố. Đây là giới hạn khảo sát được công bố, không khẳng định từng byte nhị phân đã được hiểu ngữ nghĩa.
