# T04. Thống kê dataset và cohort

Chương 7; label `tab:dataset-statistics`.

| Dataset/split | Normal | Anomaly | Đơn vị | Nguồn |
| --- | --- | --- | --- | --- |
| BGL training | 104 | 100 | session subset | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json |
| BGL testing | 38 | 14 | session subset | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json |
| HDFS training | 102 | 102 | session subset | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json |
| HDFS testing | 26 | 26 | session subset | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json |
| HDFS development_support | 20 | 20 | locked session pool | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json |
| HDFS development_query | 100 | 100 | locked session pool | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json |
| HDFS final_support | 20 | 20 | locked session pool | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json |
| HDFS final_query | 100 | 100 | locked session pool | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json |
| Microservices pilot | 2 | 12 | 14 trace / 62 event | thesis-log-anomaly/experiments/micro_compatibility_seed123.json |
| LLM development cohort | 2 | 8 | 10 case / 20 paired contexts | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json |
| Local pipeline evaluation | 1 | 4 | 5 business trace | thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json |

Các cohort là chiến dịch khác nhau, có thể liên quan nguồn; không cộng thành một dataset. Không dùng số subset thay thống kê toàn HDFS/BGL.

Nguồn: tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json; thesis-log-anomaly/experiments/micro_compatibility_seed123.json
