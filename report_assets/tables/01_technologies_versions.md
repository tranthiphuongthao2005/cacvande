# T01. Công nghệ và phiên bản

Chương 6; label `tab:technologies-versions`.

| Công nghệ | Phiên bản | Loại bằng chứng | Nguồn |
| --- | --- | --- | --- |
| torch | 2.7.1+cpu | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:3 |
| numpy | 1.26.4 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:4 |
| pandas | 2.2.3 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:5 |
| scikit-learn | 1.6.1 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:6 |
| tqdm | 4.67.1 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:7 |
| regex | 2024.11.6 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:8 |
| matplotlib | 3.10.3 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:9 |
| sentence-transformers | 4.1.0 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:11 |
| transformers | 4.51.3 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | tuanmartin-MeCoLog-8c446ac/requirements.txt:12 |
| fastapi | 0.115.12 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements.txt:1 |
| uvicorn | 0.34.3 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements.txt:2 |
| psycopg[binary] | 3.2.9 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements.txt:3 |
| httpx | 0.28.1 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements.txt:4 |
| opentelemetry-sdk | 1.34.1 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements.txt:5 |
| email-validator | 2.2.0 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements.txt:6 |
| pytest | 8.3.5 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements-dev.txt:2 |
| openai | 2.8.1 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements-llm.txt:2 |
| google-genai | 1.68.0 | PIN_KHAI_BÁO; chưa đo runtime hiện tại | thesis-log-anomaly/requirements-llm.txt:3 |
| Container image | python:3.11-slim | TAG_KHAI_BÁO; tag không phải immutable digest | thesis-log-anomaly/compose.logging.yaml:23 |
| Container image | docker.elastic.co/elasticsearch/elasticsearch:8.19.25 | TAG_KHAI_BÁO; tag không phải immutable digest | thesis-log-anomaly/compose.logging.yaml:32 |
| Container image | docker.elastic.co/kibana/kibana:8.19.25 | TAG_KHAI_BÁO; tag không phải immutable digest | thesis-log-anomaly/compose.logging.yaml:64 |
| Container image | docker.elastic.co/beats/filebeat:8.19.25 | TAG_KHAI_BÁO; tag không phải immutable digest | thesis-log-anomaly/compose.logging.yaml:86 |
| Container image | docker.n8n.io/n8nio/n8n:2.48.7 | TAG_KHAI_BÁO; tag không phải immutable digest | thesis-log-anomaly/compose.n8n.yaml:3 |
| Container image | postgres:16-alpine | TAG_KHAI_BÁO; tag không phải immutable digest | thesis-log-anomaly/compose.yaml:3 |
| Docker / Compose | 29.2.1 / v5.0.2 | RUNTIME_LỊCH_SỬ_ĐƯỢC_BÁO_CÁO | thesis-log-anomaly/docs/STAGE_9_7_READINESS.md |
| Python nghiên cứu | 3.11 theo requirements; chưa có binary trong checkout | MỤC_TIÊU_MÔI_TRƯỜNG | tuanmartin-MeCoLog-8c446ac/requirements.txt |

Phân biệt version pin, image tag và runtime lịch sử. Không dùng runtime tạo tài nguyên để thay cấu hình thực nghiệm.

Nguồn: tuanmartin-MeCoLog-8c446ac/requirements.txt; thesis-log-anomaly/requirements.txt; thesis-log-anomaly/docs/STAGE_9_7_READINESS.md
