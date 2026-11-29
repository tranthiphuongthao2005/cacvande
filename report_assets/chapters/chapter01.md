# Chương 1. Tổng quan đề tài

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Bối cảnh và vấn đề nghiên cứu

Hệ thống nghiên cứu kế thừa nằm trong `tuanmartin-MeCoLog-8c446ac`; phần dịch vụ mở rộng nằm trong `thesis-log-anomaly`. MeCoLog biểu diễn template và tham số, meta-train encoder trên nguồn rồi dựng prototype từ support của miền đích. Đề tài khảo sát cơ chế kế thừa, cải tiến bước đại diện Anomaly và mở rộng thành luồng giám sát log Microservices. Nguồn: `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`, `tuanmartin-MeCoLog-8c446ac/model.py`.

## Mục tiêu và đóng góp

Đóng góp phương pháp là LA-MP: chia Anomaly support theo độ dài rồi dùng maximum cosine, giữ nguyên encoder/checkpoint/threshold. Đóng góp hệ thống gồm User/Product/Order, ELK, rules, Hybrid routing, Monitoring, Context Retrieval, LLM có kiểm bằng chứng, n 8 n và Incident Management. GKI, Ro PE, APCL và Single-Prototype thuộc baseline kế thừa; không trình bày là thuật toán mới của nhóm. Xem T28, `CONTRIBUTION_MATRIX.md`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`.

## Phạm vi thực hiện

Nhóm A dùng kết quả offline đã khóa trên BGL → HDFS; nhóm B có 10 cặp LLM development chưa chấm độc lập; nhóm C có năm trace live local. Tách ba phạm vi giúp tránh dùng chất lượng offline để khẳng định hiệu quả Microservices online, hoặc dùng VALID_OUTPUT làm RCA accuracy. Nguồn: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`, `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`, `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`.

## Câu hỏi nghiên cứu có thể trả lời

LA-MP thay đổi F1, ranking và FPR thế nào khi cùng encoder/support/query? Cross-service bổ sung những event nào so với Single-service, và model có đưa ra phân tích hay abstain? Luồng tự động có bảo toàn binding, evidence, idempotency và kết quả qua restart trong lab không? Câu hỏi RCA đúng và khả năng tổng quát chưa được trả lời đầy đủ nếu thiếu independent review hoặc thêm cohort độc lập.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D10 | Kiến trúc trước và sau mở rộng | diagrams/10_before_after_extension.pdf | fig:extended-architecture |
| D27 | Kiến trúc ba nhóm Benchmark | diagrams/27_benchmark_architecture.pdf | fig:benchmark-pipeline |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T28 | Phần kế thừa, cải tiến và xây dựng mới | tables/28_contributions.tex | tab:contributions |
| T27 | Tổng hợp trạng thái triển khai | tables/27_implementation_status.tex | tab:implementation-status |

## Công thức và thuật toán

Chương này không cần thêm công thức ngoài phần dẫn chiếu.

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`
- `thesis-log-anomaly/docs/PROJECT_PROGRESS.md`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/thesis_results/METHODOLOGY.md`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
