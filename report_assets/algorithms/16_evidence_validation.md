# Evidence Validation

**Đóng góp:** Xây dựng mới.

**Mục đích:** Chặn output trái bằng chứng cấu trúc và giữ giới hạn suy luận.

**Input:** ModelAnalysis và Prepared events; binding context/job/trace/version/hash cho workflow.

**Output:** Report hợp lệ + warnings hoặc ValueError/typed error; không commit report sai.

## Quy trình triển khai

1. Parse strict ModelAnalysis; từ chối nội dung cấm và unknown/out-of-scope evidence IDs.
2. Observation event/service khớp; message bằng event.message; status là digits chính xác; dependency_failure đúng trường.
3. Hypotheses và suspected cause phải có grounded references; affected service cần observation của chính service.
4. Nếu INSUFFICIENT_EVIDENCE thì cause/service phải null; ANALYZED cần cause/service và event của service đó.
5. Giữ CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW và completeness warning; validate workflow binding/hash trước khi persist.

## Công thức theo mã

Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.

## Pseudocode

```text
01  Parse strict ModelAnalysis; từ chối nội dung cấm và unknown/out-of-scope evidence IDs.
02  Observation event/service khớp; message bằng event.message; status là digits chính xác; dependency_failure đúng trường.
03  Hypotheses và suspected cause phải có grounded references; affected service cần observation của chính service.
04  Nếu INSUFFICIENT_EVIDENCE thì cause/service phải null; ANALYZED cần cause/service và event của service đó.
05  Giữ CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW và completeness warning; validate workflow binding/hash trước khi persist.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Database pipeline có database_connection_failed vàOrder 503 được dẫn event; giả thuyết database thật ngừng hoạt động chưa được xác minh vì runner thay DSN ởOrder.

## Hạn chế

FactsChecked không xác minh ngữ nghĩa supports_claim/causality. Không gán EvidenceSupportRate=100% chỉ vì report qua validator.

## File và hàm thực tế

- `thesis-log-anomaly/app/llm_analysis.py:166-216 (validate_model)`
- `thesis-log-anomaly/app/workflow_gemini.py:31-46 (validate_gemini_result)`

## Trích đoạn thực thi

Nguồn đối chiếu: `thesis-log-anomaly/app/llm_analysis.py:166-216 (validate_model)`.

```python
def validate_model(result, prepared):
    model = ModelAnalysis.model_validate(result)
    if SENSITIVE_OUTPUT.search(model.model_dump_json()):
        raise ValueError("Output contains disallowed content")

    def verify(observation, location, index):
        e = prepared.events.get(observation.event_id)
        if not e or observation.service_name != e["service_name"]:
            raise ValueError("Unknown or out-of-scope evidence")
        facts = {"status": str(e["status_code"]) if e["status_code"] is not None else None,
                 "message": e["message"],
                 "dependency_failure": e["dependency_service"] if e["message"] in {
                     "dependency_attempt_failed", "dependency_exhausted"} else None}
        if observation.value != facts[observation.kind]:
            raise ObservationMismatch(observation, facts[observation.kind], location, index)

    for index, observation in enumerate(model.observations):
        verify(observation, "observations", index)
    for index, evidence in enumerate(model.evidence):
        verify(evidence.observation, "evidence", index)
        if (evidence.event_id != evidence.observation.event_id or evidence.service_name != evidence.observation.service_name
                or not evidence.supports_claim.strip()):
            raise ValueError("Evidence fields disagree")
    captured = {o.service_name for o in model.observations}
    if not set(model.affected_services) <= captured:
        raise ValueError("Affected service lacks a grounded observation")
    cause = model.suspected_root_cause
    if ((cause is None) != (model.suspected_root_cause_service is None)
            or (model.analysis_status == "INSUFFICIENT_EVIDENCE" and cause is not None)):
        raise ValueError("Invalid suspected cause for analysis status")
    claims = model.hypotheses + ([cause] if cause else [])
    cited_by_observations = {o.event_id for o in model.observations} | {e.event_id for e in model.evidence}
    for claim in claims:
        if not claim.text.strip() or not claim.event_ids or not set(claim.event_ids) <= cited_by_observations:
            raise ValueError("Hypothesis lacks grounded references")
    if cause and model.suspected_root_cause_service not in {
        prepared.events[event_id]["service_name"] for event_id in cause.event_ids
    }:
        raise ValueError("Suspected service lacks an in-scope cited event")
    if model.analysis_status == "ANALYZED" and not model.observations:
        raise ValueError("Analysis lacks grounded observations")
    warnings = []
    if claims or model.evidence:
        warnings.append("CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW")
    if prepared.completeness != "COMPLETE":
        warnings.append("CONTEXT_INCOMPLETE_DO_NOT_INFER_ABSENCE")
    if prepared.omitted:
        warnings.append("EVIDENCE_OMITTED_BY_BUDGET")
    if prepared.redacted:
        warnings.append("UNRECOGNIZED_TEXT_REMOVED")
    return model, warnings
```
