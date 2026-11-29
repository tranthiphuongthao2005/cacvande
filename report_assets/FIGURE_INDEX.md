# Danh mục hình

33 sơ đồ (29 yêu cầu +4 ERD bổ sung),25 biểu đồ và 13 ảnh sẵn có. Tất cả sơ đồ/biểu đồ có PNG 300 DPI, PDFvector, SVG; diagram sources .json/.mmd và renderer Python; chart CSV +script riêng.

| Mã | Tên hình | Chương | Label | File |
| --- | --- | --- | --- | --- |
| D01 | Kiến trúc baseline MeCoLog kế thừa | 3 | fig:mecolog-architecture | diagrams/01_mecolog_architecture.pdf |
| D02 | Quy trình tiền xử lý log | 3 | fig:log-preprocessing | diagrams/02_log_preprocessing.pdf |
| D03 | Encoder nhận biết tham số | 2 | fig:encoder | diagrams/03_encoder.pdf |
| D04 | Quy trình Meta-training | 3 | fig:meta-training | diagrams/04_meta_training.pdf |
| D05 | Quy trình Meta-testing đã khóa | 3 | fig:meta-testing | diagrams/05_meta_testing.pdf |
| D06 | Single-Prototype | 2 | fig:single-prototype | diagrams/06_single_prototype.pdf |
| D07 | Length-Aware Multi-Prototype | 4 | fig:length-aware-multi-prototype | diagrams/07_length_aware_multi_prototype.pdf |
| D08 | So sánh hai cách dựng prototype | 4 | fig:prototype-comparison | diagrams/08_prototype_comparison.pdf |
| D09 | Lưu đồ thuật toán LA-MP | 4 | fig:lamp-flowchart | diagrams/09_lamp_flowchart.pdf |
| D10 | Kiến trúc trước và sau mở rộng | 5 | fig:extended-architecture | diagrams/10_before_after_extension.pdf |
| D11 | Kiến trúc tổng thể hệ thống | 5 | fig:system-architecture | diagrams/11_system_architecture.pdf |
| D12 | Kiến trúc Microservices nghiệp vụ | 5 | fig:microservices-architecture | diagrams/12_microservices_architecture.pdf |
| D13 | ERD tổng quan các kho dữ liệu | 5 | fig:database-overview | diagrams/13_database_overview.pdf |
| D14 | Quy trình thu thập log | 6 | fig:log-collection | diagrams/14_log_collection.pdf |
| D15 | Distributed Tracing theo W3C | 6 | fig:distributed-tracing | diagrams/15_distributed_tracing.pdf |
| D16 | Rule-based Detection R01–R08 | 6 | fig:rule-based-detection | diagrams/16_rule_based_detection.pdf |
| D17 | Hybrid Detection Router | 6 | fig:hybrid-detection-router | diagrams/17_hybrid_detection_router.pdf |
| D18 | Automatic Log Monitoring | 6 | fig:automatic-log-monitoring | diagrams/18_automatic_log_monitoring.pdf |
| D19 | Context Retrieval và Context Package | 6 | fig:context-retrieval | diagrams/19_context_retrieval.pdf |
| D20 | Single-service và Cross-service Context | 7 | fig:single-cross-context | diagrams/20_single_cross_context.pdf |
| D21 | Quy trình phân tích bằng LLM | 6 | fig:llm-analysis | diagrams/21_llm_analysis.pdf |
| D22 | Evidence Validation | 6 | fig:evidence-validation | diagrams/22_evidence_validation.pdf |
| D23 | Workflow n8n nhánh tự động | 6 | fig:n8n-workflow | diagrams/23_n8n_workflow.pdf |
| D24 | Incident Management | 6 | fig:incident-management | diagrams/24_incident_management.pdf |
| D25 | Sequence toàn hệ thống | 6 | fig:system-sequence | diagrams/25_system_sequence.pdf |
| D26 | Sequence Cascade Failure | 6 | fig:cascade-failure-sequence | diagrams/26_cascade_failure_sequence.pdf |
| D27 | Kiến trúc ba nhóm Benchmark | 7 | fig:benchmark-pipeline | diagrams/27_benchmark_architecture.pdf |
| D28 | Quy trình xây dựng Benchmark LLM | 7 | fig:benchmark-building | diagrams/28_benchmark_building.pdf |
| D29 | Đánh giá LLM Single-service / Cross-service | 7 | fig:llm-paired-evaluation | diagrams/29_llm_paired_evaluation.pdf |
| D30 | ERD Monitoring và Context | 5 | fig:monitoring-context-erd | diagrams/30_monitoring_context_erd.pdf |
| D31 | ERD Workflow và ngân sách generation | 5 | fig:workflow-erd | diagrams/31_workflow_erd.pdf |
| D32 | ERD Incident Management | 5 | fig:incident-erd | diagrams/32_incident_erd.pdf |
| D33 | Kho dữ liệu phụ trợ và điều phối | 5 | fig:auxiliary-stores-erd | diagrams/33_auxiliary_stores_erd.pdf |
| C01 | Phân bố Normal và Anomaly | 3 | fig:normal-anomaly-distribution | charts/01_normal_anomaly_distribution.pdf |
| C02 | Phân bố độ dài session | 4 | fig:session-length-distribution | charts/02_session_length_distribution.pdf |
| C03 | Precision, Recall và F1 | 8 | fig:precision-recall-f1 | charts/03_precision_recall_f1.pdf |
| C04 | Macro F1 | 8 | fig:macro-f1 | charts/04_macro_f1.pdf |
| C05 | ROC-AUC và Average Precision | 8 | fig:roc-auc-ap | charts/05_roc_auc_ap.pdf |
| C06 | False Positive Rate | 8 | fig:false-positive-rate | charts/06_false_positive_rate.pdf |
| C07 | Confusion Matrix Single-Prototype | 8 | fig:confusion-single | charts/07_confusion_single.pdf |
| C08 | Confusion Matrix LA-MP | 8 | fig:confusion-length-two | charts/08_confusion_length_two.pdf |
| C09 | Recall theo độ dài session | 8 | fig:recall-by-length | charts/09_recall_by_length.pdf |
| C10 | FPR theo độ dài session | 8 | fig:fpr-by-length | charts/10_fpr_by_length.pdf |
| C11 | F1 theo random seed | 8 | fig:f1-by-seed | charts/11_f1_by_seed.pdf |
| C12 | ROC-AUC theo random seed | 8 | fig:auc-by-seed | charts/12_auc_by_seed.pdf |
| C13 | Boxplot độ ổn định F1 | 8 | fig:stability-boxplot | charts/13_stability_boxplot.pdf |
| C14 | Ảnh hưởng số lượng support | 4 | fig:support-samples | charts/14_support_samples.pdf |
| C15 | Domain shift và thiếu lớp trong split | 8 | fig:domain-shift-split | charts/15_domain_shift_split.pdf |
| C16 | Tỷ lệ OOV, padding và fallback | 8 | fig:oov-padding-fallback | charts/16_oov_padding_fallback.pdf |
| C17 | Phân bố log theo Microservice | 6 | fig:logs-by-microservice | charts/17_logs_by_microservice.pdf |
| C18 | Độ bao phủ Single / Cross context | 7 | fig:context-coverage | charts/18_context_coverage.pdf |
| C19 | Trạng thái phân tích LLM | 8 | fig:llm-analysis-status | charts/19_llm_analysis_status.pdf |
| C20 | Thống kê kiểm thử theo campaign | 8 | fig:documented-tests | charts/20_documented_tests.pdf |
| C21 | Latency LLM Single / Cross | 8 | fig:llm-latency | charts/21_llm_latency.pdf |
| C22 | Token LLM Single / Cross | 8 | fig:llm-tokens | charts/22_llm_tokens.pdf |
| C23 | Kết quả hệ thống tổng thể | 8 | fig:system-e2e-outcomes | charts/23_system_e2e_outcomes.pdf |
| C24 | Latency hệ thống tổng thể | 8 | fig:pipeline-latency | charts/24_pipeline_latency.pdf |
| C25 | Tài nguyên hệ thống lấy mẫu | 8 | fig:sampled-resource-usage | charts/25_sampled_resource_usage.pdf |

Xem mỗi file .md cạnh hình để lấy caption, nhận xét và nguồn; các mục chất lượng LLM chưa đủ dữ liệu ở charts/NOT_AVAILABLE.md.
