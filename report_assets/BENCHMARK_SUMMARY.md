# Tổng hợp Benchmark A / B / C

| Nhóm | Artifact chính | Kết quả có thật | Phạm vi / trạng thái |
|---|---|---|---|
| A — Phát hiện | `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/` | 40 run, 8.000 predictions; F1 0,6473→0,7897; AUC 0,6104→0,9116; FPR 2,65%→34,15% | OFFLINE_LOCKED_FINAL_RECOVERY; query200 chung; train checkpoint1 |
| B — LLM | `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/` | 10 cặp/20 valid output; 25 attempts/5 retries; ANALYZED Single2/Cross6 | DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK; labels DERIVED_UNVERIFIED; accuracy/ESR/UCR NOT_AVAILABLE |
| C — Hệ thống | `thesis-log-anomaly/experiments/pipeline_evaluation_001/` | 5/5 detection match; 4 incident/4 report; replay/restart giữ4generation | LOCAL_AUTOMATIC_PIPELINE_EVALUATION; real Gemini; RCA independent review chưa có |

## A. Protocol phát hiện

Checkpoint meta-train BGL 100 episode seed 123; HDFS có support 40 và query 200 cho mỗi split development/final. Lấy 10 Normal+10 Anomaly theo 20 seed 1000–1019, PCG64 Normal permutation trước Anomaly. Hai phương pháp cùng IDs/checkpoint/query/threshold 0; boundary 4/mincluster 2 chọn trước final. Query labels chỉ phục vụ scoring metric. Mean±SD dùng ddof=1. Không rerun final trong nhiệm vụ này.

Lần final đầu lỗi serialize NumPy int 32 khi lưu artifact; không có metrics được xác minh từ run đó. Recovery giữ protocol/model/scorer/data, chỉ wrapper serialization và output directory, cung cấp dữ liệu báo cáo hiện có. Nguồn: frozen_protocol.json, FINAL_REPORT.md, recovery_manifest.json và final_predictions.csv. Bộ tài nguyên tính lại metrics từ predictions, không model inference.

## B. LLM paired evaluation

5 cấu hình ×2 repetitions=10 case;2 Normal/8 fault;20 Single/Cross slots. Pairing cùng trace/cutoff; Single là Order projection. Reference có mechanism/service/handling/group và evidence từ lab fault/runtime, trạng thái DERIVED_UNVERIFIED, independently_verified 0. Exploratory freeze chỉ bảo toàn byte. Formal lock còn BLOCKED_PROTOCOL_MISMATCH và blind_eligible/verified_ground_truth/verified_groups đều 0. 8 fault executions không phải 8 cấu hình độc lập.

Primary: mean paired Cross−Single exact RCA trên fault pair hai output valid ANALYZED và reference resolved. Exact cần mechanism/service/evidence; partial tính 0. Sensitivity: exact/8 planned faults, abstention/provider failure/invalid/missing/unresolved tính không thành công. Khi scorable denominator 0 thì metric null, không gán 0 cho primary.

Thực chạy development dùng Gemini gemini-3.1-flash-lite, promptv 4, max output 1200. 20/20 VALID_OUTPUT; Single ANALYZED 2/10, Cross 6/10. Median final-valid-attempt latency 3212,5725 ms/3681,421 ms; input 7656/10152, output 7270/9256. Token/latency này chỉ output cuối; không phải tổng billing hoặc E2E. 19/20 có cảnh báo human review. Quality accuracy/ESR/UCR chưa có independent review; cost NOT_AVAILABLE. Các mock artifacts ở llm_mock_verification.json phải tách khỏi Gemini thật.

## C. End-to-End

Năm trace nghiệp vụ: Normal 201, Processing 500, Database 503, Timeout 504, Cascade 502. AUTO tất cả fallback RULE_BASED với DOMAIN_NOT_VALIDATED. Detection khớp 5/5; Normal 0 incident/0 generation;4 fault có 4 Context Package MATCHED,4 workflow COMPLETED,4 incident và 4 Gemini report hợp lệ. RCA 3 ANALYZED/1 abstain; suspected service trùng nhãn lab 2/4, chưa phải exact RCAaccuracy độc lập.

Report lưu sau 28,875–45,492 s từ Order completion; có ingestion/poll/queue và clock chưa hiệu chuẩn. Replay vàrestart giữ 4 generation. Resource có 6 snapshot, khôngcontinuous peak. Scenario Unavailable/Retry có artifacts riêng từ collection/scenario, không thuộc 5 business cases trong campaign này. Full Stage 9.7 isolated campaign làPREPARATION_ONLY và plan hash lệch. Không quy đồng hai campaign.

## Integrity và điều kiện dùng số liệu

Xem `evidence/historical_integrity_summary.json`: giữ nguyên mismatch code LLM theo freeze cũ/development, plan Stage 9.7 và raw smoke capture. Những phạm vi đó không được trình bày như formal reproducibility đã đạt. Số liệu HDFS được băm đối chiếu và metrics tính lại riêng; live pipeline có plan/source hash của campaign riêng. Bộ asset có checksum riêng không thay thế kiểm tra nguồn cũ.
