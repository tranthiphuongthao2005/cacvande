# Rule-based Detection

**Đóng góp:** Xây dựng mới.

**Mục đích:** Nhận diện tín hiệu lỗi có cấu trúc từ log Microservices.

**Input:** Snapshot rows của một trace; trạng thái truncated/timed_out.

**Output:** DetectionResult gồm status, rules, severity, observed/affected services, evidence IDs, diagnostics.

## Quy trình triển khai

1. normalize strict schema; kiểm trace, event_id; dedup và loại conflicting IDs.
2. event_rules áp dụng R01–R06 cho từng event.
3. cascade_evidence áp dụng R07 nếu dữ liệu không truncated/invalid/conflicting; yêu cầu chuỗi và endpoint cụ thể.
4. R08 lấy ERROR/CRITICAL chưa có evidence cụ thể.
5. Có match → ANOMALY; không match và diagnostics → INSUFFICIENT_DATA; còn lại → NO_ANOMALY_DETECTED.

## Công thức theo mã

Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.

## Pseudocode

```text
01  normalize strict schema; kiểm trace, event_id; dedup và loại conflicting IDs.
02  event_rules áp dụng R01–R06 cho từng event.
03  cascade_evidence áp dụng R07 nếu dữ liệu không truncated/invalid/conflicting; yêu cầu chuỗi và endpoint cụ thể.
04  R08 lấy ERROR/CRITICAL chưa có evidence cụ thể.
05  Có match → ANOMALY; không match và diagnostics → INSUFFICIENT_DATA; còn lại → NO_ANOMALY_DETECTED.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Pipeline cascade khớp R01/R05/R06/R07, Processing khớpR 01/R04; tất cả có event IDs trong summary/results đã lưu.

## Hạn chế

Rule phụ thuộc allowlist/event contract và topology User/Product/Order; match là tín hiệu telemetry, không causal diagnosis. Lỗi lấy snapshot phải giữ trạng thái error riêng.

## File và hàm thực tế

- `thesis-log-anomaly/app/rule_detection.py:156-203 (detect)`
- `thesis-log-anomaly/app/rule_detection.py:126-153 (cascade_evidence)`

## Trích đoạn thực thi

Nguồn đối chiếu: `thesis-log-anomaly/app/rule_detection.py:156-203 (detect)`.

```python
def detect(trace_id: str, snapshot: Snapshot, started: float) -> DetectionResult:
    events, invalid, conflicts = normalize(snapshot.rows, trace_id)
    diagnostics = []
    if snapshot.truncated:
        diagnostics.append("SNAPSHOT_TRUNCATED")
    if invalid:
        diagnostics.append("INVALID_EVENT")
    if conflicts:
        diagnostics.append("CONFLICTING_EVENT_ID")
    completions = {(event.service_name, event.request_id) for event in events
                   if event.message == "request_completed" and event.status_code is not None}
    successful = {(event.service_name, event.request_id): event.timestamp for event in events
                  if event.message == "request_completed" and event.status_code is not None
                  and 200 <= event.status_code < 300 and event.request_id}
    if not completions or any(
        event.message == "request_completed" and event.status_code is None
        or event.message == "dependency_attempt_failed"
        and successful.get((event.service_name, event.request_id), event.timestamp) <= event.timestamp
        for event in events
    ):
        diagnostics.append("MISSING_OUTCOME_EVIDENCE")

    evidence = {rule: set() for rule in RULES}
    for event in events:
        for rule in event_rules(event):
            evidence[rule].add(event.event_id)
    if not (snapshot.truncated or invalid or conflicts):
        for chain in cascade_evidence(events):
            evidence["R07"].update(event.event_id for event in chain)
    specific_ids = set().union(*evidence.values())
    evidence["R08"] = {event.event_id for event in events
                       if event.level in {"ERROR", "CRITICAL"} and event.event_id not in specific_ids}
    matches = [RuleMatch(rule_id=rule, anomaly_type=RULES[rule], evidence_event_ids=sorted(ids))
               for rule, ids in evidence.items() if ids]
    ids = set().union(*evidence.values())
    severity = None
    if matches:
        severity = "critical" if any(e.level == "CRITICAL" and e.event_id in ids for e in events) else (
            "high" if any(evidence[rule] for rule in ("R01", "R03", "R04", "R05", "R06", "R07")) else "medium"
        )
    status = "ANOMALY" if matches else "INSUFFICIENT_DATA" if diagnostics else "NO_ANOMALY_DETECTED"
    return result(
        trace_id, started, status, matched_rules=matches, anomaly_types=[m.anomaly_type for m in matches],
        severity=severity, observed_services=sorted({e.service_name for e in events}),
        affected_services=sorted({e.service_name for e in events if e.event_id in ids}),
        evidence_event_ids=sorted(ids), context_completeness="partial" if events else "unknown",
        diagnostics=diagnostics,
    )
```
