# T21. Cấu trúc dữ liệu Benchmark

Chương 7; label `tab:benchmark-dataset-structure`.

| Artifact | Cấu trúc | Nguồn |
| --- | --- | --- |
| HDFS NPZ | x, y, p_key, p_type, p_val, p_num; metadata vocab | tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py |
| HDFS predictions | seed, method, block_id, length, label, score, prediction | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv |
| LLM observation snapshot | trace_id, mode, events, timeline, dependencies, completeness_status | thesis-log-anomaly/app/incident_context.py |
| LLM evaluation manifest | case_id, cutoff, pairing, snapshots.path/sha256 | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/evaluation_manifest.json |
| Reference labels | candidate mechanism/service/handling/group, event IDs, source, status | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json |
| LLM output | case_id, mode, attempt, source_snapshot, parsed_output, usage, latency | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json |
| Pipeline results | cases, detections, jobs, revisions, evidence, resources, mechanisms | thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json |



Nguồn: tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py; thesis-log-anomaly/app/incident_context.py; thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json; thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json
