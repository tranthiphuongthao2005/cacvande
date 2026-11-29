# T22. Phương pháp gán nhãn Ground Truth

Chương 7; label `tab:ground-truth-labeling`.

| Phạm vi | Phương pháp | Trạng thái | Nguồn |
| --- | --- | --- | --- |
| BGL | Có alert line trong window → Anomaly; dấu - là Normal | LABEL_DERIVED_DATASET | tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py |
| HDFS | CSV BlockId/Label từ archive; sampling và split có lineage | DATASET_LABEL_SAVED | tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py |
| Microservices scenario | Runner/injection config + observed HTTP + trace; join sidecar ngoài feature | LAB_DERIVED | thesis-log-anomaly/experiments/run_scenario.py |
| LLM exploratory reference | Dossier + activation + receipt + snapshot; candidate label từ fault/runtime | DERIVED_UNVERIFIED | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json |
| Formal ground truth | Independent review/group verification/eligibility chưa hoàn tất | BLOCKED_PROTOCOL_MISMATCH | thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json |



Nguồn: tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py; thesis-log-anomaly/docs/GROUND_TRUTH_PROTOCOL.md; thesis-log-anomaly/docs/BENCHMARK_7A8R_REFERENCE_LABELS.md
