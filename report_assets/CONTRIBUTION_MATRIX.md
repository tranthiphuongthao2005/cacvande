# Ma trận đóng góp

| Loại | Thành phần | Ranh giới | Nguồn |
| --- | --- | --- | --- |
| Kế thừa | Drain, Semantic/Parameter Embedding, GKI, RoPE, Transformer, Meta-learning, APCL, Single-Prototype | Không nhận là thuật toán do nhóm tạo mới | tuanmartin-MeCoLog-8c446ac/model.py; tuanmartin-MeCoLog-8c446ac/losses.py; thesis-log-anomaly/docs/MECOLOG_HANDOFF.md |
| Cải tiến | Length-Aware Multi-Prototype | Chia Anomaly support theo length; max cosine; fallback; giữ encoder/threshold | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Xây dựng tái lập/thực nghiệm | Preprocess adapters, development protocol, support-seed studies, locked final recovery reporting | Không gộp phần wrapper tái lập với MeCoLog paper gốc | tuanmartin-MeCoLog-8c446ac/preprocess/; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/thesis_results/ |
| Xây dựng mới | Microservices + JSON telemetry + ELK + tracing | Đóng góp hệ thống/lab | thesis-log-anomaly/app/api.py; thesis-log-anomaly/logging/ |
| Xây dựng mới | Rules, Hybrid routing, Monitoring, Context integration | Phát hiện live hiện dùng rule fallback | thesis-log-anomaly/app/rule_detection.py; thesis-log-anomaly/app/monitoring_worker.py |
| Xây dựng mới | LLM Evidence Validation, n8n orchestration, Incident/Dashboard | Đóng góp tích hợp; semantic/causal quality còn cần review | thesis-log-anomaly/app/llm_analysis.py; thesis-log-anomaly/app/incident_store.py |
| Xây dựng mới | Benchmark A/B/C, freeze, labels/scoring protocol, runtime evidence | Exploratory frozen ≠ formal independently labeled benchmark | thesis-log-anomaly/experiments/; thesis-log-anomaly/docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md |
