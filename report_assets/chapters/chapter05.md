# Chương 5. Phân tích và thiết kế hệ thống mở rộng

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Yêu cầu và kiến trúc thực tế

Ba app User/Product/Order có Postgre SQL riêng; Fast API factory dùng chung app/api.py và PostgresRepository. Order GET kiểm User/Product rồi ghi records; không có FK hay transaction xuyên service. Request có W 3 C trace context, response x-trace-id. Log JSONL đi Filebeat/Elasticsearch/Kibana. Nguồn compose.yaml, app/api.py, app/storage.py, app/telemetry.py; D11–D15/T12–T14.

## Luồng phát hiện và phân tích

Monitoring poll log, dedup/version/claim bền qua SQLite, gọi Hybrid AUTO. Domain gate chưa đạt nên live dùng RULE_BASED, không MeCoLog score. Context Integration đối chiếu Detection evidence, tạo package canonical/hash. Dispatcher → n 8 n → Gemini package adapter → validation → Workflow Result → Incident Handoff. Đây là kiến trúc có mã và artifact live; không vẽ Jaeger/Tempo/Kafka hay module đề xuất chưa có. Source `thesis-log-anomaly/compose.pipeline-gemini.yaml`, `thesis-log-anomaly/app/hybrid_detection.py`, `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`.

## Dữ liệu và consistency

Ba Postgre SQL dùng bảng records(id uuid, payload jsonb, created_at timestamptz); users thêm unique email case-insensitive. Monitoring SQLite có traces/observed/results; Context và Workflow tables dùng triggers, state/lease và unique keys. Destination Incident SQLite lưu revisions/timeline/status history/receipts cùng transaction; ACK source sau commit nên replay được chặn bằng receipt, không phải transaction phân tán. D13/D30–D33, T14, `thesis-log-anomaly/app/incident_store.py`.

## Trạng thái và ranh giới trách nhiệm

Lifecycle OPEN/INVESTIGATING/RESOLVED/CLOSED độc lập analysis status. COMPLETED là workflow đã lưu kết quả; ANALYZED là LLM đưa ra nhận định; VALID_OUTPUT là qua schema/fact checks. Các trạng thái này không chứng minh root cause đúng hoặc sự cố đã khắc phục. Chưa có auto-remediation hoặc human verification operation. Nguồn app/incident_models.py, app/workflow_models.py và app/llm_analysis.py.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D10 | Kiến trúc trước và sau mở rộng | diagrams/10_before_after_extension.pdf | fig:extended-architecture |
| D11 | Kiến trúc tổng thể hệ thống | diagrams/11_system_architecture.pdf | fig:system-architecture |
| D12 | Kiến trúc Microservices nghiệp vụ | diagrams/12_microservices_architecture.pdf | fig:microservices-architecture |
| D13 | ERD tổng quan các kho dữ liệu | diagrams/13_database_overview.pdf | fig:database-overview |
| D30 | ERD Monitoring và Context | diagrams/30_monitoring_context_erd.pdf | fig:monitoring-context-erd |
| D31 | ERD Workflow và ngân sách generation | diagrams/31_workflow_erd.pdf | fig:workflow-erd |
| D32 | ERD Incident Management | diagrams/32_incident_erd.pdf | fig:incident-erd |
| D33 | Kho dữ liệu phụ trợ và điều phối | diagrams/33_auxiliary_stores_erd.pdf | fig:auxiliary-stores-erd |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T12 | Danh sách dịch vụ và process | tables/12_microservices.tex | tab:microservices |
| T14 | Danh sách database và bảng SQL | tables/14_database_schema.tex | tab:database-schema |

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

- `thesis-log-anomaly/app/api.py:86-264 (create_app)`
- `thesis-log-anomaly/app/context_integration_store.py`
- `thesis-log-anomaly/app/gemini_package_api.py`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/incident_handoff.py`
- `thesis-log-anomaly/app/incident_store.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/producer_accounting.py`
- `thesis-log-anomaly/app/scenario_incident_store.py`
- `thesis-log-anomaly/app/storage.py`
- `thesis-log-anomaly/app/workflow_store.py`
- `thesis-log-anomaly/compose.pipeline-gemini.yaml`
- `thesis-log-anomaly/compose.yaml`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
