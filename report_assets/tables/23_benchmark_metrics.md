# T23. Các chỉ số đánh giá Benchmark

Chương 7; label `tab:benchmark-metrics`.

| Nhóm | Chỉ số | Định nghĩa/mẫu số | Trạng thái | Nguồn |
| --- | --- | --- | --- | --- |
| A | Precision | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| A | Recall | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| A | Binary F1 | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| A | Macro F1 | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| A | ROC-AUC | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| A | AP | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| A | FPR | Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly | AVAILABLE; recomputed | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py |
| B | abstention_rate | abstained / schema-valid returned outputs | Coverage tùy artifact | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | cost | priced attempt usage with documented tariff; missing is null | Coverage tùy artifact | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | evidence_support_rate | supported / all scorable claims | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | exact_accuracy | exact correct / scorable fault outputs in eligible pairs | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | latency | per attempted call with observed latency; report coverage | Coverage tùy artifact | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | mechanism_accuracy | correct component / scorable analyzed fault outputs with resolved component | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | normal_false_attribution_rate | false fault attribution / scorable analyzed Normal outputs | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | partial_correctness | partial / scorable analyzed fault outputs | Coverage tùy artifact | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | propagation_handling_accuracy | correct handling / scorable analyzed fault outputs with resolved handling | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | root_service_accuracy | correct service / scorable analyzed fault outputs with reference service | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | token_usage | per attempt with provider usage; report coverage | Coverage tùy artifact | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| B | unsupported_claim_rate | unsupported or hallucinated / all scorable claims, including uncited claims if scorable | Protocol có; quality scoring NOT_AVAILABLE | thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json |
| C | Detection match | 5 business trace so kỳ vọng lab | LIVE_SAVED sample nhỏ | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| C | Latency | Order completion → persisted detection/incident/report; clocks chưa hiệu chuẩn | LIVE_SAVED sample nhỏ | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| C | Idempotency | Generation count trước/sau replay và restart | LIVE_SAVED sample nhỏ | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| C | Resource | Max sampled MiB/CPU từ 6 snapshot, không phải continuous peak | LIVE_SAVED sample nhỏ | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |

Primary B: paired exact RCA trên fault pair hai output valid ANALYZED và reference resolved. Sensitivity: exact /8 planned faults; null nếu mẫu số scorable bằng 0.

Nguồn: tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py; thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json
