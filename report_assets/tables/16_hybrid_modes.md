# T16. Các chế độ Hybrid Detection

Chương 6; label `tab:hybrid-modes`.

| Mode | Điều kiện | Hành vi | Ghi chú | Nguồn |
| --- | --- | --- | --- | --- |
| RULE_BASED | Không kiểm model | Rule Engine | fallback_used=false | thesis-log-anomaly/app/hybrid_detection.py |
| AUTO | Domain/model/config/input đạt | Model scoring | Quyết định normal của model vẫn được giữ | thesis-log-anomaly/app/hybrid_detection.py |
| AUTO | Gate thiếu / input incompatible / model lỗi | Rule Engine cùng snapshot | Live: DOMAIN_NOT_VALIDATED | thesis-log-anomaly/app/hybrid_detection.py |
| MECOLOG_ONLY | Gate chưa đạt | 503 trước khi fetch log | NOT_READY_FOR_SCORING | thesis-log-anomaly/app/hybrid_detection.py |
| MECOLOG_ONLY | Input/model lỗi | 422 / 503 / 504 tùy loại | Không fallback | thesis-log-anomaly/app/hybrid_detection.py |



Nguồn: thesis-log-anomaly/app/hybrid_detection.py
