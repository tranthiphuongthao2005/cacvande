# T17. Trạng thái và chuyển trạng thái Incident

Chương 6; label `tab:incident-states`.

| Trục trạng thái | Giá trị | Chuyển/ý nghĩa | Nguồn |
| --- | --- | --- | --- |
| Lifecycle | OPEN | → INVESTIGATING hoặc RESOLVED | thesis-log-anomaly/app/incident_models.py |
| Lifecycle | INVESTIGATING | → RESOLVED | thesis-log-anomaly/app/incident_models.py |
| Lifecycle | RESOLVED | → CLOSED hoặc OPEN | thesis-log-anomaly/app/incident_models.py |
| Lifecycle | CLOSED | Terminal | thesis-log-anomaly/app/incident_models.py |
| Analysis | PENDING | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |
| Analysis | ANALYZING | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |
| Analysis | ANALYZED | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |
| Analysis | NEEDS_REVIEW | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |
| Analysis | ANALYSIS_FAILED | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |
| Analysis | INSUFFICIENT_EVIDENCE | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |
| Analysis | OUTCOME_UNKNOWN | Trạng thái phân tích độc lập lifecycle | thesis-log-anomaly/app/incident_models.py |

PATCH cần reason và expected_version. ANALYZED không tự resolve; workflow COMPLETED không thay lifecycle.

Nguồn: thesis-log-anomaly/app/incident_models.py; thesis-log-anomaly/app/incident_api.py
