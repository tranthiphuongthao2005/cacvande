# Chương 6. Triển khai hệ thống

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## API và công nghệ

T01 tổng hợp version pins và image tags, T12 liệt kê app/worker/hạ tầng, T13 khai triển CRUD factory cho users/products/orders và các API Detection/Context/LLM/Incident/n 8 n. Khai báo version pin không đồng nghĩa binary đang chạy; chỉ runtime audit có thể xác nhận execution environment. Các endpoint có gate 503 vẫn là implemented endpoint, chưa phải scoring đã hoạt động. Nguồn requirements, Dockerfiles, decorator AST và `thesis-log-anomaly/app/detection_api.py`.

## Monitoring và Context

Worker lưu cursor, overlap polling, event dedup, trace_version và lease. Cấu hình pipeline đã lưu là poll 2 s, quiet 8 s, concurrency 1. Context dùng PIT/search_after, giới hạn 512 rawdocuments; COMPLETE yêu cầu trusted proof và watermark, không suy từ Order completion đơn lẻ. Context package reconcile Detection IDs và giữ hash/namespace/version. Source `thesis-log-anomaly/app/monitoring_worker.py`, `thesis-log-anomaly/app/context_store.py`, `thesis-log-anomaly/app/context_integration_models.py`.

## LLM và workflow

Prompt hiện tại rca-evidence-v4; provider Gemini dùng JSON schema, thinking MINIMAL và tắt automatic function calling. Development Single/Cross max 1200 token; package pipeline max 2400 token và durable generation budget. Export workflow JSON có active=false; bằng chứng Published live nằm ở receipt/ảnh, không trong file export. Source `thesis-log-anomaly/app/llm_provider.py`, `thesis-log-anomaly/app/gemini_package_api.py`, `thesis-log-anomaly/workflows/detection-gemini-incident.json`, `thesis-log-anomaly/experiments/pipeline_runtime_001.json`.

## Evidence Validation và vận hành Incident

Preflight kiểm scope/trace/IDs/timestamps, project allowlist. Postflight so exact message/status/dependency fields, service của suspected cause và grounded references. Nhận định vẫn mang CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW. Incident dựa eligible anomalies, tạo trước analysis trong live campaign, giữ revisions và dashboard projection. Không nêu secret thực tế trong báo cáo, không đưa .env, token, raw Authorization vào Overleaf.

## Minh chứng giao diện và terminal

Dùng SCREENSHOT_GUIDE.md và các ảnh đã lưu được sao chép byte-identical. Không gọi API hay start Docker để tạo hình mới trong nhiệm vụ này. Ảnh dài nên người viết chọn vùng cần đọc khi dàn trang; không gắn ảnh scenario Gemini cũ thành ảnh pipeline tự động mới.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D14 | Quy trình thu thập log | diagrams/14_log_collection.pdf | fig:log-collection |
| D15 | Distributed Tracing theo W3C | diagrams/15_distributed_tracing.pdf | fig:distributed-tracing |
| D16 | Rule-based Detection R01–R08 | diagrams/16_rule_based_detection.pdf | fig:rule-based-detection |
| D17 | Hybrid Detection Router | diagrams/17_hybrid_detection_router.pdf | fig:hybrid-detection-router |
| D18 | Automatic Log Monitoring | diagrams/18_automatic_log_monitoring.pdf | fig:automatic-log-monitoring |
| D19 | Context Retrieval và Context Package | diagrams/19_context_retrieval.pdf | fig:context-retrieval |
| D21 | Quy trình phân tích bằng LLM | diagrams/21_llm_analysis.pdf | fig:llm-analysis |
| D22 | Evidence Validation | diagrams/22_evidence_validation.pdf | fig:evidence-validation |
| D23 | Workflow n8n nhánh tự động | diagrams/23_n8n_workflow.pdf | fig:n8n-workflow |
| D24 | Incident Management | diagrams/24_incident_management.pdf | fig:incident-management |
| D25 | Sequence toàn hệ thống | diagrams/25_system_sequence.pdf | fig:system-sequence |
| D26 | Sequence Cascade Failure | diagrams/26_cascade_failure_sequence.pdf | fig:cascade-failure-sequence |
| C17 | Phân bố log theo Microservice | charts/17_logs_by_microservice.pdf | fig:logs-by-microservice |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T01 | Công nghệ và phiên bản | tables/01_technologies_versions.tex | tab:technologies-versions |
| T13 | Danh sách API và webhook | tables/13_api_endpoints.tex | tab:api-endpoints |
| T15 | Danh sách Detection Rule | tables/15_detection_rules.tex | tab:detection-rules |
| T16 | Các chế độ Hybrid Detection | tables/16_hybrid_modes.tex | tab:hybrid-modes |
| T17 | Trạng thái và chuyển trạng thái Incident | tables/17_incident_states.tex | tab:incident-states |
| T18 | Cấu hình LLM theo từng nhánh | tables/18_llm_configuration.tex | tab:llm-configuration |
| T19 | Cấu trúc prompt và Output Schema | tables/19_prompt_output_schema.tex | tab:prompt-output-schema |

## Công thức và thuật toán

Các nhãn công thức: `eq:context-hash`.
- `A11`: [Rule-based Detection](../algorithms/11_rule_based_detection.md).
- `A12`: [Hybrid Detection](../algorithms/12_hybrid_detection.md).
- `A13`: [Monitoring Worker](../algorithms/13_monitoring_worker.md).
- `A14`: [Context Retrieval](../algorithms/14_context_retrieval.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).
- `A17`: [Workflow n 8 n và Dispatcher](../algorithms/17_n 8 n_workflow.md).
- `A18`: [Incident Management](../algorithms/18_incident_management.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/api.py`
- `thesis-log-anomaly/app/context_integration_models.py`
- `thesis-log-anomaly/app/context_store.py`
- `thesis-log-anomaly/app/detection_api.py`
- `thesis-log-anomaly/app/gemini_package_api.py`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/hybrid_detection.py:128-149 (route)`
- `thesis-log-anomaly/app/hybrid_detection.py:151-179 (score)`
- `thesis-log-anomaly/app/hybrid_detection.py:30-39 (blocker)`
- `thesis-log-anomaly/app/incident_api.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/app/incident_dashboard_projection.py`
- `thesis-log-anomaly/app/incident_handoff.py`
- `thesis-log-anomaly/app/incident_models.py`
- `thesis-log-anomaly/app/incident_store.py`
- `thesis-log-anomaly/app/llm_analysis.py`
- `thesis-log-anomaly/app/llm_analysis.py:121-157 (prepare)`
- `thesis-log-anomaly/app/llm_analysis.py:166-216 (validate_model)`
- `thesis-log-anomaly/app/llm_provider.py`
- `thesis-log-anomaly/app/mock_analysis_api.py`
- `thesis-log-anomaly/app/monitoring_client.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/monitoring_worker.py`
- `thesis-log-anomaly/app/rule_detection.py`
- `thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules)`
- `thesis-log-anomaly/app/rule_detection.py:126-153 (cascade_evidence)`
- `thesis-log-anomaly/app/rule_detection.py:156-203 (detect)`
- `thesis-log-anomaly/app/rule_detection.py:79-104 (normalize)`
- `thesis-log-anomaly/app/telemetry.py`
- `thesis-log-anomaly/app/workflow_dispatcher.py`
- `thesis-log-anomaly/app/workflow_gemini.py`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/experiments/elk_verification.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `thesis-log-anomaly/logging/bootstrap.py`
- `thesis-log-anomaly/logging/filebeat.yml`
- `thesis-log-anomaly/requirements.txt`
- `thesis-log-anomaly/workflows/detection-gemini-incident.json`
- `tuanmartin-MeCoLog-8c446ac/requirements.txt`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
