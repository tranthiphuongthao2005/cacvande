# Chương 7. Xây dựng Benchmark và phương pháp đánh giá

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## A — Benchmark phương pháp

BGL source checkpoint 100 episode; HDFS development/final support pools 40 và query 200 mỗi split, disjoint theo BlockId/rawline. Protocol khóa seed 1000–1019, shots 10/lớp, boundary 4, min_cluster 2, threshold 0. Kết quả final lấy recovery do lần đầu lỗi NumPy int 32 serialization; bảo toàn incident trail và không tuning sau final. Nguồn `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_evaluation_locked_seed123/incident.json`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/recovery_manifest.json`.

## B — Benchmark LLM

Cohort development có 5 cấu hình×2 repetitions=10 case,2 Normal/8 fault,20 Single/Crossslots. Snapshot pairing SAME_TRACE_ORDER_PROJECTION, Single UNKNOWN/Cross PARTIAL. Freeze giữ byte của snapshot/reference/scoring protocol nhưng reference labels đều DERIVED_UNVERIFIED; independently_verified 0 và formal split BLOCKED_PROTOCOL_MISMATCH. Run hiện có được ghi DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK. Nguồn `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json`, `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`.

## Scoring LLM và mẫu số

Primary là mean paired Cross−Single exact RCA trên fault pair hai output valid ANALYZED và reference resolved; exact cần mechanism/root service/evidence đúng. Sensitivity báo exact/8 fault planned, các outcome ngoài correct tính 0; primary null nếu không có scorable pair. Evidence support và unsupported claim rate cần claim-level review. Abstention, provider failure, invalid, missing và Normal false attribution báo riêng. Không tạo quality score từ validator hay trạng thái ANALYZED. Nguồn `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json`.

## C — Benchmark hệ thống

Local campaign pipeline_evaluation_001 có 1 Normal+4 fault Processing/Database/Timeout/Cascade, riêng mẫu số 5 business trace. Phép đo gồm detection match, package reconciliation, incident/report counts, timestamp latency, replay/restart generation counts và 6 resource snapshots. Scenario Unavailable/Retry có collection evidence khác nhưng không tự đưa vào campaign 5 ca. Full isolated Stage 9.7 cũ còn PREPARATION_ONLY và plan hash lệch; không dùng local campaign thay toàn bộ acceptance plan cũ. Nguồn `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`, `thesis-log-anomaly/experiments/system_e2e_9_7/limitations.json`.

## Khả năng tái lập và integrity

Phải phân biệt hash khóa byte với canonical lock hash, code hiện tại với code tại lúc chạy và kết quả descriptive với formal comparability. evidence/historical_integrity_checks.csv giữ cả mismatch; không sửa source/protocol để làm PASS. Không rerun HDFS final hoặc live LLM để lấp bằng chứng trong quá trình tạo tài nguyên.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D20 | Single-service và Cross-service Context | diagrams/20_single_cross_context.pdf | fig:single-cross-context |
| D27 | Kiến trúc ba nhóm Benchmark | diagrams/27_benchmark_architecture.pdf | fig:benchmark-pipeline |
| D28 | Quy trình xây dựng Benchmark LLM | diagrams/28_benchmark_building.pdf | fig:benchmark-building |
| D29 | Đánh giá LLM Single-service / Cross-service | diagrams/29_llm_paired_evaluation.pdf | fig:llm-paired-evaluation |
| C18 | Độ bao phủ Single / Cross context | charts/18_context_coverage.pdf | fig:context-coverage |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T02 | Cấu hình môi trường thực nghiệm | tables/02_experiment_environment.tex | tab:experiment-environment |
| T04 | Thống kê dataset và cohort | tables/04_dataset_statistics.tex | tab:dataset-statistics |
| T20 | Danh sách Benchmark Scenario | tables/20_benchmark_scenarios.tex | tab:benchmark-scenarios |
| T21 | Cấu trúc dữ liệu Benchmark | tables/21_benchmark_dataset_structure.tex | tab:benchmark-dataset-structure |
| T22 | Phương pháp gán nhãn Ground Truth | tables/22_ground_truth_labeling.tex | tab:ground-truth-labeling |
| T23 | Các chỉ số đánh giá Benchmark | tables/23_benchmark_metrics.tex | tab:benchmark-metrics |

## Công thức và thuật toán

Các nhãn công thức: `eq:precision`, `eq:recall`, `eq:f1`, `eq:fpr`.
- `A10`: [Length-Aware Multi-Prototype (LA-MP)](../algorithms/10_length_aware_multi_prototype.md).
- `A14`: [Context Retrieval](../algorithms/14_context_retrieval.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/context_store.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_DATASET_FREEZE.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_REFERENCE_LABELS.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/GROUND_TRUTH_PROTOCOL.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/1371a475e726accb6eb78e66c8d60be4/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/1371a475e726accb6eb78e66c8d60be4/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/2c6cdbfd96c961845e8de9d9992e7b6c/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/2c6cdbfd96c961845e8de9d9992e7b6c/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/33a18e3bcbb3770cccb2fd265c3d558f/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/33a18e3bcbb3770cccb2fd265c3d558f/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/4edfedcd68661d340a39fa095801d80c/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/4edfedcd68661d340a39fa095801d80c/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/6317b3cfd046f6a225b6bb599b74a608/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/6317b3cfd046f6a225b6bb599b74a608/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/9253cc9ec0eac69e42208bc340942c69/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/9253cc9ec0eac69e42208bc340942c69/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/bc13a751d11b8b4b3115753be0620a62/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/bc13a751d11b8b4b3115753be0620a62/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/ddc0fc6e6329639fcf1ff872cc963fb8/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/ddc0fc6e6329639fcf1ff872cc963fb8/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/f06659d95c6507b75eb0a87ddbff392d/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/f06659d95c6507b75eb0a87ddbff392d/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/fcb8317f0f3ab06ce7a33b010f8b77b8/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/fcb8317f0f3ab06ce7a33b010f8b77b8/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/evaluation_manifest.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`
- `thesis-log-anomaly/experiments/ground_truth.json`
- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `thesis-log-anomaly/experiments/run_scenario.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
