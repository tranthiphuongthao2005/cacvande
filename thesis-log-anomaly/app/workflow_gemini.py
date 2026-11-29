"""Gemini workflow result bound to the immutable detection Context Package."""

from typing import Literal

from app.llm_analysis import AnalysisRequest, IncidentAnalysis, ModelAnalysis, prepare, validate_model
from app.workflow_models import Binding, Observation, observable


class GeminiAnalysisResult(Binding):
    analysis_provider: Literal["gemini"] = "gemini"
    analysis_mode: Literal["REAL"] = "REAL"
    is_mock: Literal[False] = False
    analysis_status: Literal["ANALYZED", "INSUFFICIENT_EVIDENCE"]
    evidence_validation_scope: Literal["CONTEXT_ID_AND_OBSERVABLE_FIELDS"] = "CONTEXT_ID_AND_OBSERVABLE_FIELDS"
    observations: list[Observation]
    analysis: IncidentAnalysis


def prepared_context(request):
    query = AnalysisRequest(trace_id=request.trace_id, mode="cross_service")
    return prepare(request.context_payload.model_dump(mode="json"), query, 16000)


def observations(request, input_ids):
    return [Observation(event_id=event.event_id, service_name=event.service_name, kind=kind,
                        status_code=event.status_code)
            for event in request.context_payload.events
            if event.event_id in input_ids and (kind := observable(event))][:8]


def validate_gemini_result(request, result):
    if result.model_dump(include=set(Binding.model_fields)) != request.model_dump(include=set(Binding.model_fields)):
        raise ValueError("ANALYSIS_IDENTITY_MISMATCH")
    analysis = result.analysis
    source = prepared_context(request)
    if (analysis.provider != "gemini" or analysis.trace_id != request.trace_id
            or analysis.analysis_mode != "cross_service" or analysis.selected_service is not None
            or analysis.analysis_status != result.analysis_status
            or analysis.context_completeness != source.completeness
            or analysis.input_event_ids != list(source.events)
            or analysis.omitted_event_ids != source.omitted
            or result.observations != observations(request, set(source.events))):
        raise ValueError("ANALYSIS_EVIDENCE_MISMATCH")
    _, warnings = validate_model(analysis.model_dump(include=set(ModelAnalysis.model_fields)), source)
    if not set(warnings) <= set(analysis.validation_warnings):
        raise ValueError("MISSING_VALIDATION_WARNINGS")
