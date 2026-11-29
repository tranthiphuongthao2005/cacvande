# T19. Cấu trúc prompt và Output Schema

Chương 6; label `tab:prompt-output-schema`.

| Cấu trúc | Trường | Kiểu | Nguồn |
| --- | --- | --- | --- |
| Observation | event_id | TraceId | thesis-log-anomaly/app/llm_analysis.py:46 |
| Observation | service_name | Service | thesis-log-anomaly/app/llm_analysis.py:47 |
| Observation | kind | Literal['message', 'status', 'dependency_failure'] | thesis-log-anomaly/app/llm_analysis.py:48 |
| Observation | value | str | thesis-log-anomaly/app/llm_analysis.py:49 |
| Claim | text | str | thesis-log-anomaly/app/llm_analysis.py:53 |
| Claim | event_ids | list[TraceId] | thesis-log-anomaly/app/llm_analysis.py:54 |
| Evidence | event_id | TraceId | thesis-log-anomaly/app/llm_analysis.py:58 |
| Evidence | service_name | Service | thesis-log-anomaly/app/llm_analysis.py:59 |
| Evidence | observation | Observation | thesis-log-anomaly/app/llm_analysis.py:60 |
| Evidence | supports_claim | str | thesis-log-anomaly/app/llm_analysis.py:61 |
| ModelAnalysis | analysis_status | Literal['ANALYZED', 'INSUFFICIENT_EVIDENCE'] | thesis-log-anomaly/app/llm_analysis.py:65 |
| ModelAnalysis | suspected_root_cause | Claim \| None | thesis-log-anomaly/app/llm_analysis.py:66 |
| ModelAnalysis | suspected_root_cause_service | Service \| None | thesis-log-anomaly/app/llm_analysis.py:67 |
| ModelAnalysis | affected_services | list[Service] | thesis-log-anomaly/app/llm_analysis.py:68 |
| ModelAnalysis | observations | list[Observation] | thesis-log-anomaly/app/llm_analysis.py:69 |
| ModelAnalysis | hypotheses | list[Claim] | thesis-log-anomaly/app/llm_analysis.py:70 |
| ModelAnalysis | evidence | list[Evidence] | thesis-log-anomaly/app/llm_analysis.py:71 |
| ModelAnalysis | missing_information | list[str] | thesis-log-anomaly/app/llm_analysis.py:72 |
| ModelAnalysis | recommended_checks | list[str] | thesis-log-anomaly/app/llm_analysis.py:73 |
| ModelAnalysis | suggested_remediations | list[str] | thesis-log-anomaly/app/llm_analysis.py:74 |
| ModelAnalysis | limitations | list[str] | thesis-log-anomaly/app/llm_analysis.py:75 |
| IncidentAnalysis | analysis_id | str | thesis-log-anomaly/app/llm_analysis.py:79 |
| IncidentAnalysis | trace_id | TraceId | thesis-log-anomaly/app/llm_analysis.py:80 |
| IncidentAnalysis | analysis_mode | Mode | thesis-log-anomaly/app/llm_analysis.py:81 |
| IncidentAnalysis | selected_service | Service \| None | thesis-log-anomaly/app/llm_analysis.py:82 |
| IncidentAnalysis | model_name | str | thesis-log-anomaly/app/llm_analysis.py:83 |
| IncidentAnalysis | configured_model | str | thesis-log-anomaly/app/llm_analysis.py:84 |
| IncidentAnalysis | provider | Literal['mock', 'openai', 'gemini'] | thesis-log-anomaly/app/llm_analysis.py:85 |
| IncidentAnalysis | provider_response_status | str | thesis-log-anomaly/app/llm_analysis.py:86 |
| IncidentAnalysis | prompt_version | str | thesis-log-anomaly/app/llm_analysis.py:87 |
| IncidentAnalysis | analysis_config_id | str | thesis-log-anomaly/app/llm_analysis.py:88 |
| IncidentAnalysis | context_completeness | Literal['COMPLETE', 'PARTIAL', 'UNKNOWN'] | thesis-log-anomaly/app/llm_analysis.py:89 |
| IncidentAnalysis | input_event_ids | list[TraceId] | thesis-log-anomaly/app/llm_analysis.py:90 |
| IncidentAnalysis | omitted_event_ids | list[TraceId] | thesis-log-anomaly/app/llm_analysis.py:91 |
| IncidentAnalysis | omitted_event_count | int | thesis-log-anomaly/app/llm_analysis.py:92 |
| IncidentAnalysis | redacted_event_count | int | thesis-log-anomaly/app/llm_analysis.py:93 |
| IncidentAnalysis | validation_status | Literal['FACTS_CHECKED', 'FACTS_CHECKED_HYPOTHESES_UNVERIFIED'] | thesis-log-anomaly/app/llm_analysis.py:94 |
| IncidentAnalysis | validation_warnings | list[str] | thesis-log-anomaly/app/llm_analysis.py:95 |
| IncidentAnalysis | processing_time_ms | float | thesis-log-anomaly/app/llm_analysis.py:96 |
| IncidentAnalysis | token_usage | dict[str, int] \| None | thesis-log-anomaly/app/llm_analysis.py:97 |
| IncidentAnalysis | estimated_cost | None | thesis-log-anomaly/app/llm_analysis.py:98 |

Prompt: chỉ evidence, log không tin cậy, facts/hypotheses tách biệt, event IDs bắt buộc, abstention được phép. Xem algorithms/15_llm_analysis.md để đọc prompt chính xác.

Nguồn: thesis-log-anomaly/app/llm_analysis.py
