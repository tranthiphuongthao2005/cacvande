# T29. Hạn chế kỹ thuật và tính hợp lệ

Chương 9; label `tab:system-limitations`.

| Mã | Phạm vi | Hạn chế | Nguồn |
| --- | --- | --- | --- |
| L01 | Domain Microservices | MeCoLog scoring chưa sẵn sàng: DOMAIN_NOT_VALIDATED; chưa có approved snapshot adapter. | thesis-log-anomaly/app/hybrid_detection.py |
| L02 | FPR LA-MP | HDFS final FPR tăng 31,50 điểm phần trăm ở ngưỡng 0; Precision giảm. | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json |
| L03 | Thống kê HDFS | 20 seed dùng chung checkpoint/query cân bằng 100/100; không phải 20 dataset độc lập; chưa kiểm prevalence tự nhiên. | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json |
| L04 | Padding encoder | Model.encode không truyền padding mask; p_type=0 cũng là NUM; vị trí pad không được chứng minh trung tính. | tuanmartin-MeCoLog-8c446ac/model.py |
| L05 | Domain shift | Pilot 62/62 HDFS fallback; 638/700 pad; split thiếu Normal ở development/evaluation. | thesis-log-anomaly/experiments/micro_compatibility_seed123.json |
| L06 | Nhãn LLM | 10 case reference DERIVED_UNVERIFIED; formal split BLOCKED_PROTOCOL_MISMATCH; chưa chấm RCA độc lập. | thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json |
| L07 | Độ đầy đủ context | Single UNKNOWN / Cross PARTIAL; chưa chứng minh source coverage và transport handoff; không suy vắng event là không có lỗi. | thesis-log-anomaly/app/incident_context.py |
| L08 | Evidence Validation | Kiểm ID/fact cấu trúc; chưa xác nhận ý nghĩa supports_claim hoặc quan hệ nhân quả. | thesis-log-anomaly/app/llm_analysis.py |
| L09 | LLM latency/chi phí | Latency development là attempt cuối hợp lệ; token coverage thiếu billing toàn attempt; estimated_cost=null. | thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md |
| L10 | E2E mẫu nhỏ | Local live chỉ 5 trace, mỗi scenario 1 mẫu; service-match 2/4 là đối chiếu kỹ thuật, không phải accuracy RCA được review. | thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json |
| L11 | Clock/tài nguyên | Clock log/API chưa hiệu chuẩn; 6 mẫu docker stats rời rạc không đại diện peak. | thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md |
| L12 | Consistency | Không có transaction/FK xuyên service; check dependency rồi insert Order có race. | thesis-log-anomaly/app/api.py |
| L13 | Incident identity | Một operator credential nội bộ; human verification chưa bật; không auto-remediation. | thesis-log-anomaly/docs/INCIDENT_API_CONTRACT.md |
| L14 | Integrity lịch sử | Digest code LLM khác plan cũ; plan Stage 9.7 và raw capture smoke có lệch byte. Phải giữ FAIL theo phạm vi. | report_assets/evidence/historical_integrity_checks.csv |
| L15 | Phạm vi kiểm thử | Campaign/suite chồng lấn; có 10 PostgreSQL SKIP trong Stage 9.7; không cộng tổng các mốc. | thesis-log-anomaly/docs/STAGE_9_7_READINESS.md |
| L16 | Tái lập final | Final ban đầu lỗi serialize NumPy int32; số liệu hợp lệ lấy từ recovery riêng, không bỏ qua sự cố. | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/RECOVERY_REPORT.md |
| L17 | OpenAI | Có adapter và fixture SDK; chưa có bằng chứng OpenAI live. Gemini live có artifact riêng. | thesis-log-anomaly/docs/LLM_VERIFICATION.md |
| L18 | Tài liệu cũ | README tham chiếu baseline/ và preprocess_hdfs.py không có trong checkout; không thể coi mọi hướng dẫn cũ là khả dụng. | tuanmartin-MeCoLog-8c446ac/README.md |



Nguồn: thesis-log-anomaly/app/hybrid_detection.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json; tuanmartin-MeCoLog-8c446ac/model.py; thesis-log-anomaly/experiments/micro_compatibility_seed123.json; thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json; thesis-log-anomaly/app/incident_context.py; thesis-log-anomaly/app/llm_analysis.py; thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md; thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json; thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md; thesis-log-anomaly/app/api.py; thesis-log-anomaly/docs/INCIDENT_API_CONTRACT.md; report_assets/evidence/historical_integrity_checks.csv; thesis-log-anomaly/docs/STAGE_9_7_READINESS.md; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/RECOVERY_REPORT.md; thesis-log-anomaly/docs/LLM_VERIFICATION.md; tuanmartin-MeCoLog-8c446ac/README.md
