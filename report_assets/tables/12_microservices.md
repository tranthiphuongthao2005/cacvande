# T12. Danh sách dịch vụ và process

Chương 5; label `tab:microservices`.

| Dịch vụ/process | Cổng host/mạng | Chức năng | Nguồn |
| --- | --- | --- | --- |
| user-service | 8011 | CRUD users; PostgreSQL users | thesis-log-anomaly/services/user/main.py |
| product-service | 8012 | CRUD products; PostgreSQL products | thesis-log-anomaly/services/product/main.py |
| order-service | 8013 | CRUD orders; lookup dependency + retries | thesis-log-anomaly/services/order/main.py |
| detection-service | 8014 | Rule/Hybrid API; MeCoLog gate | thesis-log-anomaly/app/detection_api.py |
| context-service | 8015 | Context trace single/cross | thesis-log-anomaly/app/context_api.py |
| llm-service | 8016 | Scenario trace analysis; provider adapters | thesis-log-anomaly/app/llm_api.py |
| incident-adapter/dashboard | 8017 | Scenario trigger, dashboard legacy/projection | thesis-log-anomaly/app/incident_workflow.py |
| incident-management | 18017 | Managed Incident REST + handoff | thesis-log-anomaly/app/incident_api.py |
| monitoring-worker | Không có HTTP public | Polling/scheduling/checkpoint | thesis-log-anomaly/app/monitoring_worker.py |
| context-integration | Không có HTTP public | Detection → durable Context Package | thesis-log-anomaly/app/context_integration.py |
| workflow-dispatcher | Không có HTTP public | Durable queue → n8n | thesis-log-anomaly/app/workflow_dispatcher.py |
| gemini-analysis | Internal 8000 | Package-bound real Gemini adapter | thesis-log-anomaly/services/gemini-analysis/Dockerfile |
| n8n | 5678 | Workflow orchestration | thesis-log-anomaly/compose.n8n.yaml |
| Elasticsearch / Kibana | 9200 / 5601 | Log index / dashboard | thesis-log-anomaly/compose.logging.yaml |
| Filebeat | Không có HTTP public | Ship application JSONL | thesis-log-anomaly/logging/filebeat.yml |

Cổng phụ thuộc compose overlay. Bảng phân biệt app service, worker và hạ tầng; không gọi mọi container là nghiệp vụ.

Nguồn: thesis-log-anomaly/compose.yaml; thesis-log-anomaly/compose.pipeline-gemini.yaml
