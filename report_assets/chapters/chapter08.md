# Chương 8. Kết quả thực nghiệm và thảo luận

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Kết quả HDFS

Từ 8.000 predictions/40 run đã lưu, tính lại confusion counts, Precision/Recall/F1/MacroF 1/AUC/AP/FPR khớp toàn bộ. Single → LA-MP: BinaryF 1 0,6473 → 0,7897; ROC-AUC 0,6104 → 0,9116; AP 0,7479 → 0,9363; Recall 0,4900 → 0,8675. Precision giảm 0,9603 → 0,7347 và FPR tăng 2,65% → 34,15%. Mean±SD chi tiết T08/C03–C06, source `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`.

## Theo seed và độ dài

F1/AUC cải thiện 20/20 cặp seed; MacroF 1 giảm 9/20 seed dù mean tăng 0,7152 → 0,7566. LA-MP F1 SD 0,0891 lớn hơn Single 0,0256; không mô tả là ổn định hơn trên mọi metric. Recall tăng rõ ở Anomaly 20–29 events; đây là hậu kiểm, không điều chỉnh boundary. C07–C14, T09–T11. Độ dài query không được dùng để route prototype; source pre_final_audit.py.

## Domain shift

Pilot 14 trace/62 event có 638/700 vị trí padding, HDFS replay 62/62 fallback và 58/58 key OOV. Catalog positional giảm key OOV 0/58 nhưng không chứng minh ý nghĩa tham số tương đương BGL. Bản split development/evaluation thiếu Normal, support không đủ Anomaly dài, toàn 14 snapshot partial. Vì vậy MeCoLog NOT_READY_FOR_SCORING là điều kiện đúng với bằng chứng. Source `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`, C15/C16.

## LLM Single/Cross development

20/20 slot có output hợp lệ,25 API attempts/5 retries. Single ANALYZED 2/10 và Cross 6/10; insufficient 8/10 và 4/10. Trung vị latency attempt cuối 3212,57 ms/3681,42 ms; Single input/output 7656/7270 token, Cross 10152/9256 token. Các số này mô tả output và tài nguyên của run, không phải RCA Accuracy. 19/20 có warning review. Chưa có ESR/UCR/quality score độc lập hoặc billing cost. Source `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`, C18/C19/C21/C22.

## Hệ thống tổng thể local live

Detection match 5/5; Normal 0 incident/0 generation;4 fault 4 incident/4 report hợp lệ/4 workflow COMPLETED. RCA 3 ANALYZED/1 INSUFFICIENT, suspected service khớp nhãn scenario 2/4 fault. Timeout chọn Order trong khi Product gây chậm: model nhận diện caller symptom, chưa đúng root service của scenario. Report latency 28,875–45,492 s tính từ Order completion, clocks chưa hiệu chuẩn. Replay/restart giữ 4 generation. Source `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`; C23–C25/T26.

## Giới hạn suy luận

Chỉ một mẫu mỗi scenario trong local E2E, bốn fault RCA chưa được chấm độc lập. Resource samples rời rạc và Kibana tạm dừng khi đo. Không gọi service-match 2/4 là exact RCA accuracy. Không cộng test counts giữa suite chồng lấn. Hash source LLM theo plan cũ và một số run không khớp checkout hiện tại, do đó không tuyên bố reproducibility formal đầy đủ; xem VERIFICATION_REPORT.md.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| C03 | Precision, Recall và F1 | charts/03_precision_recall_f1.pdf | fig:precision-recall-f1 |
| C04 | Macro F1 | charts/04_macro_f1.pdf | fig:macro-f1 |
| C05 | ROC-AUC và Average Precision | charts/05_roc_auc_ap.pdf | fig:roc-auc-ap |
| C06 | False Positive Rate | charts/06_false_positive_rate.pdf | fig:false-positive-rate |
| C07 | Confusion Matrix Single-Prototype | charts/07_confusion_single.pdf | fig:confusion-single |
| C08 | Confusion Matrix LA-MP | charts/08_confusion_length_two.pdf | fig:confusion-length-two |
| C09 | Recall theo độ dài session | charts/09_recall_by_length.pdf | fig:recall-by-length |
| C10 | FPR theo độ dài session | charts/10_fpr_by_length.pdf | fig:fpr-by-length |
| C11 | F1 theo random seed | charts/11_f1_by_seed.pdf | fig:f1-by-seed |
| C12 | ROC-AUC theo random seed | charts/12_auc_by_seed.pdf | fig:auc-by-seed |
| C13 | Boxplot độ ổn định F1 | charts/13_stability_boxplot.pdf | fig:stability-boxplot |
| C15 | Domain shift và thiếu lớp trong split | charts/15_domain_shift_split.pdf | fig:domain-shift-split |
| C16 | Tỷ lệ OOV, padding và fallback | charts/16_oov_padding_fallback.pdf | fig:oov-padding-fallback |
| C19 | Trạng thái phân tích LLM | charts/19_llm_analysis_status.pdf | fig:llm-analysis-status |
| C20 | Thống kê kiểm thử theo campaign | charts/20_documented_tests.pdf | fig:documented-tests |
| C21 | Latency LLM Single / Cross | charts/21_llm_latency.pdf | fig:llm-latency |
| C22 | Token LLM Single / Cross | charts/22_llm_tokens.pdf | fig:llm-tokens |
| C23 | Kết quả hệ thống tổng thể | charts/23_system_e2e_outcomes.pdf | fig:system-e2e-outcomes |
| C24 | Latency hệ thống tổng thể | charts/24_pipeline_latency.pdf | fig:pipeline-latency |
| C25 | Tài nguyên hệ thống lấy mẫu | charts/25_sampled_resource_usage.pdf | fig:sampled-resource-usage |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T08 | Kết quả thực nghiệm HDFS final: Mean ± SD | tables/08_experiment_results.tex | tab:experiment-results |
| T09 | Confusion Matrix trung bình mỗi seed | tables/09_confusion_matrices.tex | tab:confusion-matrices |
| T10 | Kết quả theo độ dài session | tables/10_length_results.tex | tab:length-results |
| T11 | Kết quả theo từng random seed | tables/11_seed_results.tex | tab:seed-results |
| T24 | Kết quả LLM development đã lưu | tables/24_llm_evaluation_results.tex | tab:llm-evaluation-results |
| T25 | Kết quả kiểm thử theo module/campaign | tables/25_module_test_results.tex | tab:module-test-results |
| T26 | Kết quả End-to-End live local | tables/26_end_to_end_results.tex | tab:end-to-end-results |

## Công thức và thuật toán

Các nhãn công thức: `eq:f1`, `eq:fpr`.
- `A10`: [Length-Aware Multi-Prototype (LA-MP)](../algorithms/10_length_aware_multi_prototype.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/LLM_VERIFICATION.md`
- `thesis-log-anomaly/docs/SCORING_READINESS.md`
- `thesis-log-anomaly/docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md`
- `thesis-log-anomaly/docs/STAGE_9_6_INCIDENT_MANAGEMENT.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/docs/VERIFICATION.md`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/01-case-01-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/02-case-01-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/03-case-07-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/04-case-07-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/05-case-10-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/06-case-10-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/07-case-08-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/08-case-08-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/09-case-04-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/10-case-04-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/11-case-03-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/12-case-03-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/13-case-09-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/14-case-09-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/15-case-06-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/16-case-06-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/17-case-05-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/18-case-05-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/19-case-02-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/20-case-02-single_service.json`
- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
