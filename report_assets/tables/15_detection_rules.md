# T15. Danh sách Detection Rule

Chương 6; label `tab:detection-rules`.

| Rule | Loại | Điều kiện thực tế | Nguồn |
| --- | --- | --- | --- |
| R01 | HTTP_SERVER_ERROR | request_completed và status≥500 | thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules) |
| R02 | REQUEST_TIMEOUT | dependency_attempt_failed/exhausted; error_type=dependency_timeout | thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules) |
| R03 | DATABASE_FAILURE | message=database_connection_failed | thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules) |
| R04 | PROCESSING_FAILURE | order_processing_failed hoặc request_failed + internal_error | thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules) |
| R05 | DEPENDENCY_UNAVAILABLE | dependency_exhausted + dependency_unavailable + dependency thuộc allowlist | thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules) |
| R06 | RETRY_EXHAUSTED | message=dependency_exhausted | thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules) |
| R07 | CASCADE_FAILURE | Chuỗi downstream 502/503 GET endpoint → attempt failed → exhausted → Order POST /orders 502; ràng buộc thời gian/request | thesis-log-anomaly/app/rule_detection.py:126-153 (cascade_evidence) |
| R08 | ERROR_EVENT | ERROR/CRITICAL chưa thuộc evidence của rule cụ thể | thesis-log-anomaly/app/rule_detection.py:156-203 (detect) |

R07 không chạy khi truncated/invalid/conflicting. Rule có bằng chứng và severity; không xác nhận causal ground truth.

Nguồn: thesis-log-anomaly/app/rule_detection.py
