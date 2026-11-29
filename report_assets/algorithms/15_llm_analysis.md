# LLM Analysis

**Đóng góp:** Xây dựng mới; sử dụng model bên ngoài qua adapter.

**Mục đích:** Sinh nhận định có dẫn chứng và cho phép từ chối kết luận.

**Input:** Prepared context projected, mode, promptv 4, ModelAnalysis JSON schema, provider configuration.

**Output:** IncidentAnalysis có facts/hypotheses/evidence, cause/service nullable, usage, latency, warnings.

## Quy trình triển khai

1. prepare validate trace/scope/event IDs/timestamps/completeness; tạo JSON evidence theo allowlist và byte budget.
2. Provider gửi PROMPT riêng khỏi evidence; Gemini JSON schema, candidate_count 1, thinking MINIMAL, không auto function call.
3. validate_model kiểm strict schema và fact references; rejected output không được lưu như thành công.
4. Tạo analysis metadata gồm model/prompt/config, input/omitted IDs, processing time và token usage.
5. Trace API lưu bounded memory; package adapter dùng durable workflow result và generation budget riêng.

## Công thức theo mã

Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.

## Pseudocode

```text
01  prepare validate trace/scope/event IDs/timestamps/completeness; tạo JSON evidence theo allowlist và byte budget.
02  Provider gửi PROMPT riêng khỏi evidence; Gemini JSON schema, candidate_count1, thinkingMINIMAL, không auto function call.
03  validate_model kiểm strict schema và fact references; rejected output không được lưu như thành công.
04  Tạo analysis metadata gồm model/prompt/config, input/omitted IDs, processing time và token usage.
05  Trace API lưu bounded memory; package adapter dùng durable workflow result và generation budget riêng.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Run development 20/20 VALID_OUTPUT; Single ANALYZED 2/10, Cross 6/10, 19/20 có CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW. PipelineGemini 4 báo cáo:3 ANALYZED/1 INSUFFICIENT.

## Hạn chế

ANALYZED không phải RCA correct; cause là hypothesis. Open AI chưa có live evidence. Token/latency final attempt không gồm retry cost. Giá thực trả NOT_AVAILABLE.

## File và hàm thực tế

- `thesis-log-anomaly/app/llm_analysis.py:121-157 (prepare)`
- `thesis-log-anomaly/app/llm_provider.py:104-218 (GeminiProvider)`
- `thesis-log-anomaly/app/gemini_package_api.py:45-84 (create_gemini_app)`

## Trích đoạn thực thi

Nguồn đối chiếu: `thesis-log-anomaly/app/llm_analysis.py:121-157 (prepare)`.

```python
def prepare(raw, query, budget):
    context = IncidentContext.model_validate(raw)
    ids = [e.event_id for e in context.events]
    if (context.trace_id != query.trace_id or context.mode != query.mode or
            context.selected_service != query.service_name or len(set(ids)) != len(ids) or
            set(ids) != set(context.evidence_event_ids) or len(ids) != context.event_count or
            len(ids) != len(context.evidence_event_ids) or
            set(context.services) != {e.service_name for e in context.events}):
        raise ValueError("Context scope or event lineage mismatch")
    if query.mode == "single_service" and any(e.service_name != query.service_name for e in context.events):
        raise ValueError("Context exceeds selected scope")
    order = [(e.timestamp, e.event_id) for e in context.events]
    if order != sorted(order) or (order and (context.start_time != order[0][0] or context.end_time != order[-1][0])):
        raise ValueError("Inconsistent event timestamps")
    payload = {"trace_id": context.trace_id, "completeness": context.completeness_status, "events": []}
    events, omitted, redacted = {}, [], 0

    def serialize():
        return json.dumps(payload, ensure_ascii=True, separators=(",", ":"))

    for event in context.events:
        if event.trace_id != query.trace_id or not valid_trace(event.event_id):
            raise ValueError("Invalid evidence identity")
        message = event.message if event.message in EVENTS else None
        code = event.error_type if event.error_type in ERROR_CODES else None
        redacted += message != event.message or code != event.error_type
        compact = {"event_id": event.event_id, "timestamp": event.timestamp.isoformat(),
                   "service_name": event.service_name, "span_id": event.span_id,
                   "level": event.level, "message": message, "status_code": event.status_code,
                   "dependency_service": event.dependency_service, "error_type": code}
        payload["events"].append(compact)
        if len(serialize().encode("ascii")) > budget:
            payload["events"].pop()
            omitted.append(event.event_id)
        else:
            events[event.event_id] = compact
    return Prepared(serialize(), events, omitted, redacted, context.completeness_status)
```
