# T13. Danh sách API và webhook

Chương 6; label `tab:api-endpoints`.

| Service | Method | Endpoint | Hàm | Phạm vi | Nguồn |
| --- | --- | --- | --- | --- | --- |
| user | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/api.py:175 |
| product | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/api.py:175 |
| order | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/api.py:175 |
| user | GET | /ready | ready | Declared route; source verified | thesis-log-anomaly/app/api.py:179 |
| product | GET | /ready | ready | Declared route; source verified | thesis-log-anomaly/app/api.py:179 |
| order | GET | /ready | ready | Declared route; source verified | thesis-log-anomaly/app/api.py:179 |
| user | POST | /users | create | Declared route; source verified | thesis-log-anomaly/app/api.py:228 |
| product | POST | /products | create | Declared route; source verified | thesis-log-anomaly/app/api.py:228 |
| order | POST | /orders | create | Declared route; source verified | thesis-log-anomaly/app/api.py:228 |
| user | GET | /users | list_records | Declared route; source verified | thesis-log-anomaly/app/api.py:233 |
| product | GET | /products | list_records | Declared route; source verified | thesis-log-anomaly/app/api.py:233 |
| order | GET | /orders | list_records | Declared route; source verified | thesis-log-anomaly/app/api.py:233 |
| user | GET | /users/{key} | get_record | Declared route; source verified | thesis-log-anomaly/app/api.py:238 |
| product | GET | /products/{key} | get_record | Declared route; source verified | thesis-log-anomaly/app/api.py:238 |
| order | GET | /orders/{key} | get_record | Declared route; source verified | thesis-log-anomaly/app/api.py:238 |
| user | PUT | /users/{key} | replace | Declared route; source verified | thesis-log-anomaly/app/api.py:249 |
| product | PUT | /products/{key} | replace | Declared route; source verified | thesis-log-anomaly/app/api.py:249 |
| order | PUT | /orders/{key} | replace | Declared route; source verified | thesis-log-anomaly/app/api.py:249 |
| user | DELETE | /users/{key} | delete | Declared route; source verified | thesis-log-anomaly/app/api.py:259 |
| product | DELETE | /products/{key} | delete | Declared route; source verified | thesis-log-anomaly/app/api.py:259 |
| order | DELETE | /orders/{key} | delete | Declared route; source verified | thesis-log-anomaly/app/api.py:259 |
| context_api | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/context_api.py:46 |
| context_api | GET | /ready | ready | Declared route; source verified | thesis-log-anomaly/app/context_api.py:50 |
| context_api | GET | /context/trace/{trace_id} | get_context | Declared route; source verified | thesis-log-anomaly/app/context_api.py:60 |
| context_api | GET | /context/v2/trace/{trace_id} | get_context_v2 | Declared route; source verified | thesis-log-anomaly/app/context_api.py:79 |
| detection_api | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/detection_api.py:93 |
| detection_api | GET | /ready | readiness | Declared route; source verified | thesis-log-anomaly/app/detection_api.py:97 |
| detection_api | POST | /detect/session | detect_session | Gate: 503 NOT_READY_FOR_SCORING nếu chưa ready | thesis-log-anomaly/app/detection_api.py:122 |
| detection_api | POST | /detect/trace | detect_trace | Gate: 503 NOT_READY_FOR_SCORING nếu chưa ready | thesis-log-anomaly/app/detection_api.py:126 |
| detection_api | POST | /detect/rule-based | detect_rule_based | Declared route; source verified | thesis-log-anomaly/app/detection_api.py:153 |
| detection_api | GET | /detect/capabilities | detection_capabilities | Declared route; source verified | thesis-log-anomaly/app/detection_api.py:185 |
| detection_api | POST | /detect/hybrid | detect_hybrid | Declared route; source verified | thesis-log-anomaly/app/detection_api.py:204 |
| incident_api | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:156 |
| incident_api | GET | /ready | ready | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:160 |
| incident_api | GET | /incidents/statistics | statistics | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:170 |
| incident_api | GET | /incidents | incidents | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:177 |
| incident_api | GET | /incidents/{incident_id} | detail | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:183 |
| incident_api | GET | /incidents/{incident_id}/timeline | timeline | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:192 |
| incident_api | GET | /incidents/{incident_id}/history | status_history | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:198 |
| incident_api | GET | /incidents/{incident_id}/revisions | revisions | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:204 |
| incident_api | GET | /incidents/{incident_id}/evidence | evidence | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:210 |
| incident_api | PATCH | /incidents/{incident_id}/status | update_status | Declared route; source verified | thesis-log-anomaly/app/incident_api.py:219 |
| incident_dashboard | GET | /dashboard | dashboard | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:43 |
| incident_dashboard | GET | / | home | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:47 |
| incident_dashboard | GET | /dashboard/assets/{name} | asset | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:51 |
| incident_dashboard | POST | /dashboard/login | login | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:55 |
| incident_dashboard | POST | /dashboard/logout | logout | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:72 |
| incident_dashboard | GET | /incidents | listing | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:79 |
| incident_dashboard | GET | /dashboard/incidents/{identity} | detail | Declared route; source verified | thesis-log-anomaly/app/incident_dashboard.py:126 |
| incident_workflow | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/incident_workflow.py:148 |
| incident_workflow | GET | /incidents/{identity} | read | Declared route; source verified | thesis-log-anomaly/app/incident_workflow.py:152 |
| incident_workflow | POST | /trigger | trigger | Declared route; source verified | thesis-log-anomaly/app/incident_workflow.py:159 |
| llm_api | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/llm_api.py:145 |
| llm_api | GET | /ready | ready | Declared route; source verified | thesis-log-anomaly/app/llm_api.py:149 |
| llm_api | GET | /analysis/{analysis_id} | get_analysis | Declared route; source verified | thesis-log-anomaly/app/llm_api.py:168 |
| llm_api | POST | /analyze/trace | analyze | Declared route; source verified | thesis-log-anomaly/app/llm_api.py:174 |
| mock_analysis_api | GET | /health | health | Declared route; source verified | thesis-log-anomaly/app/mock_analysis_api.py:42 |
| mock_analysis_api | POST | /analyze/package | execute | Declared route; source verified | thesis-log-anomaly/app/mock_analysis_api.py:48 |
| gemini-analysis | GET | /health | create_gemini_app → mock_analysis_api.create_app | Real analyze callable injected; route factory reused | thesis-log-anomaly/app/gemini_package_api.py:45-84 (create_gemini_app) |
| gemini-analysis | POST | /analyze/package | create_gemini_app → mock_analysis_api.create_app | Real analyze callable injected; route factory reused | thesis-log-anomaly/app/gemini_package_api.py:45-84 (create_gemini_app) |
| n8n detection-gemini-incident | POST | /webhook/detection-gemini-incident | Detection Webhook | Source active=false; Published live có receipt riêng | thesis-log-anomaly/workflows/detection-gemini-incident.json |
| n8n detection-incident | POST | /webhook/detection-incident | Detection Webhook | Source active=false; Published live có receipt riêng | thesis-log-anomaly/workflows/detection-incident.json |
| n8n scenario-incident | POST | /webhook/scenario-incident | Scenario Webhook | Source active=false; Published live có receipt riêng | thesis-log-anomaly/workflows/scenario-incident.json |

Endpoint FastAPI /docs và /openapi.json là tự động; không đếm trong danh sách decorator. Tất cả route ở đây được trích AST và mở rộng factory CRUD.

Nguồn: thesis-log-anomaly/app/api.py; thesis-log-anomaly/app/detection_api.py; thesis-log-anomaly/app/incident_api.py; thesis-log-anomaly/workflows/detection-gemini-incident.json
