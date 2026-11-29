# Chương 9. Kết luận và hướng phát triển

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Kết quả đạt được

Bộ tài nguyên xác lập ba đóng góp có ranh giới: khảo sát baseline MeCoLog, cải tiến LA-MP ở inference và hệ thống tự động Microservices với rules/LLM/Incident. LA-MP cải thiện ranking và Recall trên HDFS subset đã khóa, kèm chi phí FPR. Luồng AUTO fallback Rule-based đã có artifact live từ log tới dashboard, giữ evidence binding và idempotency trong phạm vi lab.

## Các mục chưa hoàn thành

MeCoLog Microservices scoring chưa được domain validation/approved support protocol; model-ready routing mới được test double. LLM formal benchmark chưa có independent ground-truth/claim scoring; Stage 9.7 isolated campaign chưa có full live acceptance và plan hash còn lệch. Open AI real provider chưa có live evidence. Human verification và automatic remediation chưa được triển khai. Xem T27/T29 và SYSTEM_STATUS_MATRIX.md.

## Hướng phát triển có căn cứ

Trước hết xác minh độc lập nhãn/reference/grouping và claim support, giữ run development khỏi blind benchmark. Xây cohort support/development/evaluation Microservices có đủ lớp và cơ chế độc lập, đánh giá biểu diễn/padding/domain trước mở scoring. Thử calibration threshold trên development mới để nghiên cứu trade-off FPR, không chỉnh HDFS final. Mở rộng E2E độc lập cho lỗi context/provider/infrastructure, đo clock offset và resource liên tục. Mọi kiến trúc mới nếu đưa vào tương lai phải ghi Proposed Architecture, không ghép vào sơ đồ actual.

## Tính minh bạch

Giữ sự cố final serialization/recovery và mismatch integrity trong phần tái lập; báo đúng NOT_AVAILABLE/NOT_TESTED_LIVE. Các tài nguyên được tạo từ dữ liệu lưu sẵn; không thay source, checkpoint, dataset, labels hay protocol và không thực thi hệ thống hoặc API ngoài. Nguồn ràng buộc: SOURCE_BASELINE.sha 256, ASSET_MANIFEST.sha 256, VERIFICATION_REPORT.md.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D08 | So sánh hai cách dựng prototype | diagrams/08_prototype_comparison.pdf | fig:prototype-comparison |
| D11 | Kiến trúc tổng thể hệ thống | diagrams/11_system_architecture.pdf | fig:system-architecture |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T27 | Tổng hợp trạng thái triển khai | tables/27_implementation_status.tex | tab:implementation-status |
| T29 | Hạn chế kỹ thuật và tính hợp lệ | tables/29_system_limitations.tex | tab:system-limitations |
| T28 | Phần kế thừa, cải tiến và xây dựng mới | tables/28_contributions.tex | tab:contributions |

## Công thức và thuật toán

Chương này không cần thêm công thức ngoài phần dẫn chiếu.

## Nguồn bằng chứng và phạm vi xác minh

- `report_assets/evidence/historical_integrity_checks.csv`
- `thesis-log-anomaly/app/api.py`
- `thesis-log-anomaly/app/gemini_package_api.py`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/app/llm_analysis.py`
- `thesis-log-anomaly/compose.pipeline-gemini.yaml`
- `thesis-log-anomaly/compose.yaml`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/INCIDENT_API_CONTRACT.md`
- `thesis-log-anomaly/docs/LLM_VERIFICATION.md`
- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`
- `thesis-log-anomaly/docs/PROJECT_PROGRESS.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`
- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `tuanmartin-MeCoLog-8c446ac/README.md`
- `tuanmartin-MeCoLog-8c446ac/model.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/RECOVERY_REPORT.md`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/thesis_results/METHODOLOGY.md`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
