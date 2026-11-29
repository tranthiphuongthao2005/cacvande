# Atlas mã nguồn đã đọc

Mọi file văn bản công khai trong inventory được đọc hết bởi audit_workspace.py; atlas AST không thay cho kiểm thử thực thi. Không import app, không nạp checkpoint.

## thesis-log-anomaly/app/api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Input | ClassDef | 27-28 |  |
| User | ClassDef | 31-33 |  |
| Product | ClassDef | 36-38 |  |
| Order | ClassDef | 41-44 |  |
| UserRecord | ClassDef | 47-48 |  |
| ProductRecord | ClassDef | 51-52 |  |
| OrderRecord | ClassDef | 55-56 |  |
| Settings | ClassDef | 60-83 |  |
| create_app | FunctionDef | 86-264 |  |
| from_env | FunctionDef | 72-83 |  |
| record | FunctionDef | 107-108 |  |
| lifespan | AsyncFunctionDef | 111-119 |  |
| trace_request | AsyncFunctionDef | 124-153 |  |
| http_error | AsyncFunctionDef | 156-158 |  |
| validation_error | AsyncFunctionDef | 161-163 |  |
| conflict | AsyncFunctionDef | 166-167 |  |
| database_unavailable | AsyncFunctionDef | 170-172 |  |
| health | AsyncFunctionDef | 175-176 |  |
| ready | AsyncFunctionDef | 179-181 |  |
| lookup | AsyncFunctionDef | 183-212 |  |
| check_order | AsyncFunctionDef | 214-225 |  |
| create | AsyncFunctionDef | 228-230 |  |
| list_records | AsyncFunctionDef | 233-235 |  |
| get_record | AsyncFunctionDef | 238-246 |  |
| replace | AsyncFunctionDef | 249-256 |  |
| delete | AsyncFunctionDef | 259-262 |  |

## thesis-log-anomaly/app/benchmark.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| GroundTruth | ClassDef | 27-42 |  |
| ClaimReview | ClassDef | 45-48 |  |
| Review | ClassDef | 51-69 |  |
| load | FunctionDef | 72-73 |  |
| isolate | FunctionDef | 76-87 |  |
| read_checked | FunctionDef | 90-99 |  |
| validate_context | FunctionDef | 102-111 |  |
| validate_manifest | FunctionDef | 114-187 |  |
| validate_reviews | FunctionDef | 190-223 |  |
| ratio | FunctionDef | 226-227 |  |
| summarize | FunctionDef | 230-255 |  |
| paired | FunctionDef | 258-299 |  |

## thesis-log-anomaly/app/context_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| error | FunctionDef | 18-19 |  |
| create_app | FunctionDef | 22-90 |  |
| lifespan | AsyncFunctionDef | 24-37 |  |
| invalid | AsyncFunctionDef | 42-43 |  |
| health | FunctionDef | 46-47 |  |
| ready | FunctionDef | 50-57 |  |
| get_context | FunctionDef | 60-76 |  |
| get_context_v2 | FunctionDef | 79-88 |  |

## thesis-log-anomaly/app/context_integration.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Settings | ClassDef | 23-55 |  |
| utc | FunctionDef | 58-59 |  |
| Worker | ClassDef | 62-160 |  |
| run | AsyncFunctionDef | 163-175 |  |
| main | FunctionDef | 178-202 |  |
| scope | FunctionDef | 39-50 |  |
| from_env | FunctionDef | 53-55 |  |
| __init__ | FunctionDef | 63-66 |  |
| process | AsyncFunctionDef | 68-110 |  |
| tick | AsyncFunctionDef | 112-117 |  |
| run | AsyncFunctionDef | 119-160 |  |
| finish | FunctionDef | 72-74 |  |

## thesis-log-anomaly/app/context_integration_client.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ContextFailure | ClassDef | 15-18 |  |
| unique_object | FunctionDef | 21-25 |  |
| ContextClient | ClassDef | 28-67 |  |
| __init__ | FunctionDef | 16-18 |  |
| __init__ | FunctionDef | 29-31 |  |
| ready | AsyncFunctionDef | 33-39 |  |
| retrieve | AsyncFunctionDef | 41-67 |  |

## thesis-log-anomaly/app/context_integration_models.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| TimelineEntry | ClassDef | 28-33 |  |
| Dependency | ClassDef | 36-41 |  |
| ContextPayload | ClassDef | 44-47 |  |
| ContextValidationError | ClassDef | 50-53 |  |
| canonical | FunctionDef | 56-57 |  |
| digest | FunctionDef | 60-61 |  |
| context_payload | FunctionDef | 64-115 |  |
| gate | FunctionDef | 118-123 |  |
| ContextPackage | ClassDef | 126-165 |  |
| validate_detection | FunctionDef | 168-186 |  |
| compare_event | FunctionDef | 189-195 |  |
| build_package | FunctionDef | 198-241 |  |
| verified_package | FunctionDef | 244-250 |  |
| __init__ | FunctionDef | 51-53 |  |

## thesis-log-anomaly/app/context_integration_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| StorageFailure | ClassDef | 60-61 |  |
| Claim | ClassDef | 65-72 |  |
| ContextPackageStore | ClassDef | 75-224 |  |
| __init__ | FunctionDef | 76-78 |  |
| connection | FunctionDef | 81-88 |  |
| install | FunctionDef | 90-102 |  |
| claims | FunctionDef | 104-128 |  |
| context_inputs | FunctionDef | 130-136 |  |
| finish | FunctionDef | 138-145 |  |
| transition | FunctionDef | 147-168 |  |
| read_package | FunctionDef | 170-173 |  |
| read_ready | FunctionDef | 175-180 | Read and verify a currently queued package, without claiming downstream analysis. |
| mark | FunctionDef | 182-192 |  |
| inspect | FunctionDef | 194-224 |  |

## thesis-log-anomaly/app/context_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Snapshot | ClassDef | 20-25 |  |
| ContextStore | ClassDef | 28-103 |  |
| __init__ | FunctionDef | 29-30 |  |
| ready | FunctionDef | 32-35 |  |
| close | FunctionDef | 37-41 |  |
| snapshot | FunctionDef | 43-78 |  |
| fetch | FunctionDef | 80-103 |  |

## thesis-log-anomaly/app/contracts.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| StrictRecord | ClassDef | 12-13 |  |
| SourceMetadata | ClassDef | 16-21 |  |
| LogEvent | ClassDef | 24-32 |  |
| DetectionSession | ClassDef | 35-53 |  |
| check_time_and_identity | FunctionDef | 45-53 |  |

## thesis-log-anomaly/app/detection_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| TraceRequest | ClassDef | 30-31 |  |
| InvalidRuleRequest | ClassDef | 34-38 |  |
| HybridRequest | ClassDef | 41-42 |  |
| DetectionCapabilities | ClassDef | 45-53 |  |
| failure | FunctionDef | 56-57 |  |
| create_app | FunctionDef | 60-226 |  |
| Detail | ClassDef | 35-36 |  |
| lifespan | AsyncFunctionDef | 65-84 |  |
| invalid_request | AsyncFunctionDef | 89-90 |  |
| health | FunctionDef | 93-94 |  |
| readiness | FunctionDef | 97-101 |  |
| assess | FunctionDef | 103-119 |  |
| detect_session | FunctionDef | 122-123 |  |
| detect_trace | FunctionDef | 126-140 |  |
| detect_rule_based | FunctionDef | 153-182 | Evaluate the observed log snapshot for one trace without a model score. |
| detection_capabilities | FunctionDef | 185-192 |  |
| detect_hybrid | AsyncFunctionDef | 204-224 | Route one trace through the selected detection mode. |
| finish | FunctionDef | 159-161 |  |
| evaluate | FunctionDef | 163-170 |  |

## thesis-log-anomaly/app/gemini_package_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| GenerationBudget | ClassDef | 22-42 |  |
| create_gemini_app | FunctionDef | 45-84 |  |
| __init__ | FunctionDef | 23-29 |  |
| claim | FunctionDef | 31-42 |  |
| analyze | AsyncFunctionDef | 56-82 |  |

## thesis-log-anomaly/app/hybrid_detection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ModelReadiness | ClassDef | 22-39 |  |
| DetectionError | ClassDef | 42-43 |  |
| HybridResult | ClassDef | 46-56 |  |
| ModelDecision | ClassDef | 59-66 | Expected decision from an approved snapshot-aware scoring adapter. |
| SnapshotFailure | ClassDef | 69-72 |  |
| read_snapshot | FunctionDef | 75-88 |  |
| RoutingState | ClassDef | 92-116 |  |
| HybridRouter | ClassDef | 119-185 |  |
| blocker | FunctionDef | 30-39 |  |
| __init__ | FunctionDef | 70-72 |  |
| wrap | FunctionDef | 99-109 |  |
| failure | FunctionDef | 111-116 |  |
| __init__ | FunctionDef | 120-123 |  |
| blocker | FunctionDef | 125-126 |  |
| route | FunctionDef | 128-149 |  |
| score | FunctionDef | 151-179 |  |
| deadline | FunctionDef | 181-185 |  |

## thesis-log-anomaly/app/incident_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Filters | ClassDef | 31-50 |  |
| ListQuery | ClassDef | 53-55 |  |
| error | FunctionDef | 58-59 |  |
| require | FunctionDef | 62-64 |  |
| create_app | FunctionDef | 67-237 |  |
| range_order | FunctionDef | 47-50 |  |
| lifespan | AsyncFunctionDef | 72-110 |  |
| rejected | AsyncFunctionDef | 115-116 |  |
| invalid | AsyncFunctionDef | 119-120 |  |
| db_error | AsyncFunctionDef | 123-124 |  |
| stored_error | AsyncFunctionDef | 127-128 |  |
| token_matches | FunctionDef | 130-131 |  |
| authorize | FunctionDef | 133-141 |  |
| operator | FunctionDef | 143-145 |  |
| paging | FunctionDef | 147-148 |  |
| existing | FunctionDef | 150-153 |  |
| health | FunctionDef | 156-157 |  |
| ready | FunctionDef | 160-167 |  |
| statistics | FunctionDef | 170-174 |  |
| incidents | FunctionDef | 177-180 |  |
| detail | FunctionDef | 183-189 |  |
| timeline | FunctionDef | 192-195 |  |
| status_history | FunctionDef | 198-201 |  |
| revisions | FunctionDef | 204-207 |  |
| evidence | FunctionDef | 210-213 |  |
| update_status | AsyncFunctionDef | 219-235 |  |
| pump | AsyncFunctionDef | 88-100 |  |

## thesis-log-anomaly/app/incident_config.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Settings | ClassDef | 10-51 |  |
| validate_scope | FunctionDef | 29-42 |  |
| from_env | FunctionDef | 45-51 |  |

## thesis-log-anomaly/app/incident_context.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| IncidentEvent | ClassDef | 17-27 |  |
| IncidentContext | ClassDef | 30-44 |  |
| TraceProof | ClassDef | 48-53 | Trusted collector evidence, never inferred from log count or supplied by API clients. |
| build_context | FunctionDef | 63-151 |  |

## thesis-log-anomaly/app/incident_dashboard.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Login | ClassDef | 21-22 |  |
| install_dashboard | FunctionDef | 25-137 |  |
| require_reader | FunctionDef | 28-32 |  |
| private_response | AsyncFunctionDef | 35-40 |  |
| dashboard | FunctionDef | 43-44 |  |
| home | FunctionDef | 47-48 |  |
| asset | FunctionDef | 51-52 |  |
| login | FunctionDef | 55-69 |  |
| logout | FunctionDef | 72-76 |  |
| listing | FunctionDef | 79-123 |  |
| detail | FunctionDef | 126-137 |  |

## thesis-log-anomaly/app/incident_dashboard_projection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| publish | FunctionDef | 6-38 |  |

## thesis-log-anomaly/app/incident_handoff.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Source | ClassDef | 69-121 |  |
| Worker | ClassDef | 124-147 |  |
| __init__ | FunctionDef | 70-72 |  |
| connect | FunctionDef | 75-79 |  |
| install | FunctionDef | 81-92 |  |
| claim | FunctionDef | 94-104 |  |
| finish | FunctionDef | 106-114 |  |
| counts | FunctionDef | 116-121 |  |
| __init__ | FunctionDef | 125-127 |  |
| tick | FunctionDef | 129-147 |  |

## thesis-log-anomaly/app/incident_models.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| StatusChange | ClassDef | 34-37 |  |
| Incident | ClassDef | 40-70 |  |
| IncidentPage | ClassDef | 73-77 |  |
| WorkflowSnapshot | ClassDef | 80-101 |  |
| detection_from | FunctionDef | 104-112 |  |
| package_from | FunctionDef | 115-133 |  |
| workflow_from | FunctionDef | 136-165 |  |

## thesis-log-anomaly/app/incident_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| utc | FunctionDef | 59-60 |  |
| count | FunctionDef | 63-64 |  |
| IncidentStore | ClassDef | 67-467 |  |
| __init__ | FunctionDef | 68-71 |  |
| connect | FunctionDef | 74-80 |  |
| install | FunctionDef | 82-95 |  |
| timeline | FunctionDef | 98-102 |  |
| revision | FunctionDef | 105-115 |  |
| initial | FunctionDef | 117-138 |  |
| ingest | FunctionDef | 140-156 |  |
| project | FunctionDef | 158-267 |  |
| context | FunctionDef | 269-281 |  |
| workflow | FunctionDef | 283-322 |  |
| save | FunctionDef | 325-328 |  |
| get | FunctionDef | 330-333 |  |
| change | FunctionDef | 335-369 |  |
| list | FunctionDef | 371-377 |  |
| filters | FunctionDef | 380-396 |  |
| history | FunctionDef | 398-414 |  |
| evidence | FunctionDef | 416-440 |  |
| statistics | FunctionDef | 442-467 |  |

## thesis-log-anomaly/app/incident_workflow.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Trigger | ClassDef | 30-35 |  |
| error | FunctionDef | 38-39 |  |
| classify | FunctionDef | 42-55 |  |
| execute | FunctionDef | 58-115 |  |
| create_app | FunctionDef | 118-204 |  |
| lifespan | AsyncFunctionDef | 122-135 |  |
| authorized | FunctionDef | 139-141 |  |
| invalid | AsyncFunctionDef | 144-145 |  |
| health | FunctionDef | 148-149 |  |
| read | FunctionDef | 152-156 |  |
| trigger | FunctionDef | 159-200 |  |

## thesis-log-anomaly/app/llm_analysis.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| AnalysisRequest | ClassDef | 38-42 |  |
| Observation | ClassDef | 45-49 |  |
| Claim | ClassDef | 52-54 |  |
| Evidence | ClassDef | 57-61 |  |
| ModelAnalysis | ClassDef | 64-75 |  |
| IncidentAnalysis | ClassDef | 78-98 |  |
| Prepared | ClassDef | 102-107 |  |
| ObservationMismatch | ClassDef | 110-118 |  |
| prepare | FunctionDef | 121-157 |  |
| validate_model | FunctionDef | 166-216 |  |
| __init__ | FunctionDef | 111-118 |  |
| serialize | FunctionDef | 138-139 |  |
| verify | FunctionDef | 171-180 |  |

## thesis-log-anomaly/app/llm_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| validation_diagnostic | FunctionDef | 40-55 |  |
| error | FunctionDef | 58-59 |  |
| ContextClient | ClassDef | 62-70 |  |
| configured_provider | FunctionDef | 73-93 |  |
| gemini_smoke_authorized | FunctionDef | 96-107 | Check the short-lived authorization for smoke or bounded workflow execution. |
| provider_limits | FunctionDef | 110-115 |  |
| create_app | FunctionDef | 118-255 |  |
| __init__ | FunctionDef | 63-64 |  |
| fetch | FunctionDef | 66-70 |  |
| lifespan | AsyncFunctionDef | 127-136 |  |
| invalid | AsyncFunctionDef | 141-142 |  |
| health | FunctionDef | 145-146 |  |
| ready | FunctionDef | 149-165 |  |
| get_analysis | FunctionDef | 168-171 |  |
| analyze | FunctionDef | 174-253 |  |

## thesis-log-anomaly/app/llm_provider.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ProviderFailure | ClassDef | 22-25 |  |
| ProviderResult | ClassDef | 29-34 |  |
| capture_raw_gemini_response | FunctionDef | 41-61 | Keep one failed smoke response in container tmpfs; never log its content. |
| OpenAIProvider | ClassDef | 64-101 |  |
| GeminiProvider | ClassDef | 104-218 |  |
| classify_gemini_api_error | FunctionDef | 221-240 |  |
| MockProvider | ClassDef | 243-266 |  |
| __init__ | FunctionDef | 23-25 |  |
| __init__ | FunctionDef | 67-72 |  |
| generate | FunctionDef | 74-98 |  |
| close | FunctionDef | 100-101 |  |
| __init__ | FunctionDef | 108-129 |  |
| generate | FunctionDef | 131-215 |  |
| close | FunctionDef | 217-218 |  |
| generate | FunctionDef | 247-266 |  |
| failure | FunctionDef | 139-157 |  |

## thesis-log-anomaly/app/mecolog_runtime.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| digest | FunctionDef | 23-28 |  |
| read | FunctionDef | 31-32 |  |
| bind_research | FunctionDef | 35-45 |  |
| load_encoder | FunctionDef | 48-65 |  |
| FrozenEncoder | ClassDef | 68-79 |  |
| validate_arrays | FunctionDef | 82-100 |  |
| source_drain | FunctionDef | 103-134 |  |
| verified_sbert | FunctionDef | 137-161 |  |
| normalized_event | FunctionDef | 164-168 |  |
| build_candidates | FunctionDef | 171-217 | Produce diagnostic candidates. JSON-to-Content lineage is not yet approved. |
| candidate_resources | FunctionDef | 220-233 |  |
| __init__ | FunctionDef | 69-70 |  |
| encode | FunctionDef | 72-79 |  |

## thesis-log-anomaly/app/micro_dataset.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| canonical | FunctionDef | 15-16 |  |
| checksum | FunctionDef | 19-20 |  |
| inputs_and_labels | FunctionDef | 23-43 |  |
| signatures | FunctionDef | 46-50 |  |
| groups_for | FunctionDef | 53-68 |  |
| validate_assignment | FunctionDef | 71-91 |  |
| propose_assignment | FunctionDef | 94-107 |  |
| root | FunctionDef | 57-60 |  |

## thesis-log-anomaly/app/micro_parser.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ParsedEvent | ClassDef | 10-15 |  |
| parse_event | FunctionDef | 18-23 | Use the observed message; event_name alone cannot override an unknown message. |
| typed_features | FunctionDef | 26-31 |  |

## thesis-log-anomaly/app/mock_analysis_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| simulated_analysis | AsyncFunctionDef | 19-20 |  |
| error | FunctionDef | 23-26 |  |
| create_app | FunctionDef | 29-102 |  |
| error | FunctionDef | 35-39 |  |
| health | FunctionDef | 42-45 |  |
| execute | AsyncFunctionDef | 48-100 |  |

## thesis-log-anomaly/app/monitoring_client.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| PollFailure | ClassDef | 16-17 |  |
| DetectionFailure | ClassDef | 20-26 |  |
| iso | FunctionDef | 29-30 |  |
| ElasticsearchPoller | ClassDef | 33-94 |  |
| DetectionClient | ClassDef | 97-137 |  |
| __init__ | FunctionDef | 21-26 |  |
| __init__ | FunctionDef | 34-36 |  |
| poll | AsyncFunctionDef | 38-94 |  |
| __init__ | FunctionDef | 98-99 |  |
| detect | AsyncFunctionDef | 101-122 |  |
| validate | FunctionDef | 125-137 |  |

## thesis-log-anomaly/app/monitoring_config.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Settings | ClassDef | 16-72 |  |
| validate_operating_scope | FunctionDef | 41-61 |  |
| from_env | FunctionDef | 64-66 |  |
| fingerprint | FunctionDef | 68-72 |  |

## thesis-log-anomaly/app/monitoring_models.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| DetectionEvent | ClassDef | 13-24 |  |
| eligibility | FunctionDef | 27-50 |  |
| make_event | FunctionDef | 53-66 |  |

## thesis-log-anomaly/app/monitoring_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| CheckpointError | ClassDef | 54-55 |  |
| Claim | ClassDef | 59-64 |  |
| MonitoringStore | ClassDef | 67-320 |  |
| __init__ | FunctionDef | 68-70 |  |
| transaction | FunctionDef | 73-78 |  |
| open | FunctionDef | 80-106 |  |
| uri | FunctionDef | 108-109 |  |
| validate_checkpoint | FunctionDef | 111-126 |  |
| window | FunctionDef | 128-134 |  |
| count | FunctionDef | 137-139 |  |
| gauge | FunctionDef | 142-144 |  |
| mark | FunctionDef | 146-153 |  |
| accept_page | FunctionDef | 155-191 |  |
| touch_trace | FunctionDef | 193-206 |  |
| advance | FunctionDef | 208-220 |  |
| claims | FunctionDef | 222-253 |  |
| finish | FunctionDef | 255-292 |  |
| read_status | FunctionDef | 294-320 |  |

## thesis-log-anomaly/app/monitoring_worker.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| report | FunctionDef | 19-20 |  |
| Worker | ClassDef | 23-114 |  |
| run | AsyncFunctionDef | 117-136 |  |
| main | FunctionDef | 139-164 |  |
| __init__ | FunctionDef | 24-28 |  |
| poll_once | AsyncFunctionDef | 30-50 |  |
| detect_one | AsyncFunctionDef | 52-65 |  |
| dispatch | AsyncFunctionDef | 67-71 |  |
| run | AsyncFunctionDef | 73-114 |  |
| timeout | FunctionDef | 121-122 |  |
| persist | FunctionDef | 38-45 |  |
| count | FunctionDef | 82-84 |  |

## thesis-log-anomaly/app/producer_accounting.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| stamp | FunctionDef | 15-16 |  |
| digest | FunctionDef | 19-20 |  |
| Accounting | ClassDef | 23-82 |  |
| enabled | FunctionDef | 85-90 |  |
| __init__ | FunctionDef | 24-37 |  |
| create | FunctionDef | 39-46 |  |
| outcome | FunctionDef | 48-56 |  |
| summary | FunctionDef | 58-82 |  |

## thesis-log-anomaly/app/prototypes.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Lineage | ClassDef | 7-10 |  |
| validate_pools | FunctionDef | 13-27 |  |
| PrototypeScorer | ClassDef | 30-62 |  |
| reject_support_query_overlap | FunctionDef | 65-68 |  |
| PreparedScoring | ClassDef | 71-96 | Wire an approved feature adapter and frozen reference for future deployment. |
| __init__ | FunctionDef | 31-49 |  |
| _unit | FunctionDef | 52-58 |  |
| scores | FunctionDef | 60-62 |  |
| __init__ | FunctionDef | 74-85 |  |
| detect | FunctionDef | 87-96 |  |

## thesis-log-anomaly/app/rule_detection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| TelemetryEvent | ClassDef | 28-41 |  |
| RuleMatch | ClassDef | 44-47 |  |
| DetectionResult | ClassDef | 50-67 |  |
| result | FunctionDef | 70-76 |  |
| normalize | FunctionDef | 79-104 |  |
| event_rules | FunctionDef | 107-123 |  |
| cascade_evidence | FunctionDef | 126-153 | Find a directed sequence consistent with propagation across a known Order lookup. |
| detect | FunctionDef | 156-203 |  |

## thesis-log-anomaly/app/scenario_incident_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Ledger | ClassDef | 13-77 |  |
| __init__ | FunctionDef | 14-22 |  |
| claim | FunctionDef | 24-37 |  |
| finish | FunctionDef | 39-58 |  |
| read | FunctionDef | 60-64 |  |
| record_replay | FunctionDef | 66-71 |  |
| save_context | FunctionDef | 73-77 |  |

## thesis-log-anomaly/app/storage.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| PostgresRepository | ClassDef | 8-65 | Each service owns its database and uses the same small storage contract. |
| __init__ | FunctionDef | 11-14 |  |
| connect | AsyncFunctionDef | 16-19 |  |
| initialize | AsyncFunctionDef | 21-29 |  |
| record | FunctionDef | 32-33 |  |
| ready | AsyncFunctionDef | 35-37 |  |
| create | AsyncFunctionDef | 39-43 |  |
| list | AsyncFunctionDef | 45-49 |  |
| get | AsyncFunctionDef | 51-54 |  |
| update | AsyncFunctionDef | 56-60 |  |
| delete | AsyncFunctionDef | 62-65 |  |

## thesis-log-anomaly/app/telemetry.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| EventIdentity | ClassDef | 21-33 |  |
| JsonFormatter | ClassDef | 36-49 |  |
| AccountedWrite | ClassDef | 52-72 |  |
| AccountedStream | ClassDef | 75-76 |  |
| AccountedFile | ClassDef | 79-80 |  |
| logger | FunctionDef | 83-98 |  |
| provider | FunctionDef | 101-106 |  |
| __init__ | FunctionDef | 22-24 |  |
| filter | FunctionDef | 26-33 |  |
| format | FunctionDef | 37-49 |  |
| emit | FunctionDef | 53-72 |  |

## thesis-log-anomaly/app/telemetry_receipts.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| fingerprint | FunctionDef | 15-16 |  |
| Seal | ClassDef | 19-33 |  |
| Receipt | ClassDef | 36-48 |  |
| differences | FunctionDef | 51-53 |  |
| envelope | FunctionDef | 56-58 |  |
| decode | FunctionDef | 61-79 |  |
| classify | FunctionDef | 82-125 |  |
| resolve | FunctionDef | 128-150 |  |

## thesis-log-anomaly/app/trace_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| valid_trace | FunctionDef | 20-21 |  |
| TraceStore | ClassDef | 24-100 |  |
| __init__ | FunctionDef | 25-27 |  |
| fetch | FunctionDef | 29-76 |  |
| session | FunctionDef | 78-100 |  |

## thesis-log-anomaly/app/workflow_config.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Settings | ClassDef | 13-52 |  |
| scope | FunctionDef | 30-39 |  |
| secret | FunctionDef | 41-47 |  |
| from_env | FunctionDef | 50-52 |  |

## thesis-log-anomaly/app/workflow_dispatcher.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Outcome | ClassDef | 22-25 |  |
| Client | ClassDef | 28-75 |  |
| Dispatcher | ClassDef | 78-140 |  |
| run | AsyncFunctionDef | 143-156 |  |
| main | FunctionDef | 159-181 |  |
| __init__ | FunctionDef | 29-30 |  |
| ready | AsyncFunctionDef | 32-38 |  |
| dispatch | AsyncFunctionDef | 40-75 |  |
| __init__ | FunctionDef | 79-82 |  |
| process | AsyncFunctionDef | 84-98 |  |
| tick | AsyncFunctionDef | 100-105 |  |
| run | AsyncFunctionDef | 107-140 |  |

## thesis-log-anomaly/app/workflow_gemini.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| GeminiAnalysisResult | ClassDef | 9-16 |  |
| prepared_context | FunctionDef | 19-21 |  |
| observations | FunctionDef | 24-28 |  |
| validate_gemini_result | FunctionDef | 31-46 |  |

## thesis-log-anomaly/app/workflow_models.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Binding | ClassDef | 18-25 |  |
| AnalysisRequest | ClassDef | 28-30 |  |
| Observation | ClassDef | 33-37 |  |
| AnalysisResult | ClassDef | 40-46 |  |
| identity | FunctionDef | 49-51 |  |
| verify_request | FunctionDef | 54-61 |  |
| build_request | FunctionDef | 64-71 |  |
| observable | FunctionDef | 74-79 |  |
| simulate | FunctionDef | 82-94 |  |
| validate_result | FunctionDef | 97-114 |  |
| parse_result | FunctionDef | 117-126 |  |
| execution_id | FunctionDef | 129-130 |  |

## thesis-log-anomaly/app/workflow_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Claim | ClassDef | 56-58 |  |
| AnalysisClaim | ClassDef | 62-64 |  |
| Store | ClassDef | 67-286 |  |
| __init__ | FunctionDef | 68-70 |  |
| connect | FunctionDef | 73-80 |  |
| install | FunctionDef | 82-89 |  |
| attempt | FunctionDef | 92-94 |  |
| ready_row | FunctionDef | 97-98 |  |
| current_request | FunctionDef | 100-113 |  |
| claims | FunctionDef | 115-137 |  |
| before_dispatch | FunctionDef | 139-166 |  |
| reject_claim | FunctionDef | 168-171 |  |
| dispatch_outcome | FunctionDef | 173-192 |  |
| accept | FunctionDef | 194-233 |  |
| finish_analysis | FunctionDef | 235-260 |  |
| mark | FunctionDef | 262-265 |  |
| inspect | FunctionDef | 267-286 |  |

## thesis-log-anomaly/experiments/run_scenario.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| compose_command | FunctionDef | 26-32 |  |
| compose | FunctionDef | 35-37 |  |
| wait_ready | FunctionDef | 40-49 |  |
| read_trace | FunctionDef | 52-72 |  |
| save_trace | FunctionDef | 75-81 |  |
| main | FunctionDef | 84-136 |  |

## thesis-log-anomaly/logging/bootstrap.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| put | FunctionDef | 11-15 |  |
| main | FunctionDef | 18-78 |  |

## thesis-log-anomaly/tests/test_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| MemoryRepository | ClassDef | 12-39 |  |
| test_crud_and_validation | FunctionDef | 46-59 |  |
| test_order_rejects_invalid_input_before_http | FunctionDef | 62-66 |  |
| test_fault_disabled_by_default | FunctionDef | 69-71 |  |
| test_structured_log_not_echoing_body | FunctionDef | 74-83 |  |
| __init__ | FunctionDef | 13-14 |  |
| initialize | AsyncFunctionDef | 16-17 |  |
| ready | AsyncFunctionDef | 19-20 |  |
| create | AsyncFunctionDef | 22-25 |  |
| get | AsyncFunctionDef | 27-28 |  |
| list | AsyncFunctionDef | 30-31 |  |
| update | AsyncFunctionDef | 33-36 |  |
| delete | AsyncFunctionDef | 38-39 |  |

## thesis-log-anomaly/tests/test_benchmark.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| bundle | FunctionDef | 14-66 |  |
| test_validate_manifest_detects_exposure_hash_overlap_and_campaign | FunctionDef | 69-86 |  |
| test_label_isolation_rejects_nested_fields_and_markers | FunctionDef | 89-93 |  |
| test_pairing_evidence_and_missing_data | FunctionDef | 96-114 |  |
| test_offline_cli_roundtrip | FunctionDef | 117-130 |  |
| asset | FunctionDef | 22-24 |  |
| write | FunctionDef | 62-64 |  |

## thesis-log-anomaly/tests/test_benchmark_7a4.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_campaigns_share_mechanism_without_inventing_faults | FunctionDef | 9-12 |  |
| test_technical_gate_and_review_are_distinct | FunctionDef | 15-20 |  |
| test_cascade_activation_requires_caller_event | FunctionDef | 23-33 |  |
| test_timeout_requires_product_caller_evidence | FunctionDef | 36-46 |  |
| test_rollback_retries_only_readiness | FunctionDef | 49-63 |  |
| test_database_status_requires_repository_failure_event | FunctionDef | 66-76 |  |
| route | FunctionDef | 55-59 |  |

## thesis-log-anomaly/tests/test_benchmark_7a5b.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_order_fault_evidence | FunctionDef | 27-75 |  |
| Adapter | ClassDef | 78-122 |  |
| test_bounded_collection | FunctionDef | 131-141 |  |
| test_dry_run_limits | FunctionDef | 144-149 |  |
| test_configuration_matrix_preserves_slots_and_pending_independence | FunctionDef | 152-159 |  |
| lookup | FunctionDef | 35-42 |  |
| __init__ | FunctionDef | 79-81 |  |
| preflight | AsyncFunctionDef | 83-85 |  |
| activate | AsyncFunctionDef | 87-89 |  |
| post_once | AsyncFunctionDef | 91-97 |  |
| capture | AsyncFunctionDef | 99-114 |  |
| rollback | AsyncFunctionDef | 116-118 |  |
| postflight | AsyncFunctionDef | 120-122 |  |

## thesis-log-anomaly/tests/test_benchmark_7a5c.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_cli_rejects_missing_live_gates | FunctionDef | 14-19 |  |
| test_default_cli_is_dry_run | FunctionDef | 22-28 |  |
| test_existing_output_blocks_execution | FunctionDef | 31-38 |  |

## thesis-log-anomaly/tests/test_benchmark_7a5d.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_7a5d_artifact_audit | FunctionDef | 4-8 |  |
| test_7a5d_supplement_has_no_verdict | FunctionDef | 11-17 |  |

## thesis-log-anomaly/tests/test_benchmark_7a5e.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_deadlines_with_fake_clock | FunctionDef | 9-26 |  |
| test_dry_run_and_missing_approval_do_not_enter_adapter | FunctionDef | 29-38 |  |
| test_approval_template_fails_and_scope_fields_are_required | FunctionDef | 41-52 |  |
| test_reviewer_export_matches_verified_source_manifest | FunctionDef | 55-61 |  |
| wait | FunctionDef | 20-21 |  |

## thesis-log-anomaly/tests/test_benchmark_7a5i.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_planner_defaults_to_blocked_and_forecasts_zero | FunctionDef | 6-11 |  |
| test_simulation_cannot_act_as_real_approval | FunctionDef | 14-20 |  |
| test_existing_reviewer_packet_can_be_audited_without_identity | FunctionDef | 23-24 |  |

## thesis-log-anomaly/tests/test_benchmark_collection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| app_event | FunctionDef | 12-15 |  |
| context | FunctionDef | 18-22 |  |
| test_reconcile_preserves_partial_and_detects_corruption | FunctionDef | 25-35 |  |
| test_fault_needs_causal_observation_beyond_http | FunctionDef | 38-43 |  |
| test_group_aware_known_and_unseen_are_distinct | FunctionDef | 46-62 |  |
| test_manifest_leakage_duplicates_and_snapshot_hash | FunctionDef | 65-100 |  |
| row | FunctionDef | 47-51 |  |

## thesis-log-anomaly/tests/test_collection_7a6a.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_default_and_selected_batch_fail_closed | FunctionDef | 8-17 |  |
| test_simulated_authority_never_opens_collection | FunctionDef | 20-27 |  |

## thesis-log-anomaly/tests/test_collection_7a6b.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| permit | FunctionDef | 19-26 |  |
| make_gate | FunctionDef | 29-31 |  |
| test_wrong_scope_blocks_before_post | FunctionDef | 39-44 |  |
| test_recheck_and_replay_at_transport_boundary | FunctionDef | 47-63 |  |
| test_missing_gate_and_missing_reviewer_identity | FunctionDef | 66-79 |  |
| test_different_name_does_not_prove_independence | FunctionDef | 82-87 |  |
| test_production_collector_routes_only_through_gated_post | FunctionDef | 90-98 |  |
| test_consumed_approval_survives_collector_restart | FunctionDef | 101-127 |  |
| test_import_receipt_fixture_and_evidence_rejection | FunctionDef | 130-147 |  |

## thesis-log-anomaly/tests/test_collection_7a6c.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_supported_adapters_and_dry_run | FunctionDef | 14-20 |  |
| test_adapter_contract_on_historical_evidence | FunctionDef | 26-39 |  |
| test_timeout_capture_waits_for_late_closed_product_span | FunctionDef | 42-55 |  |
| test_activation_failure_attempts_rollback_and_retains_failed_stop_marker | FunctionDef | 59-92 |  |
| wait | FunctionDef | 50-51 |  |
| compose | FunctionDef | 73-77 |  |

## thesis-log-anomaly/tests/test_consolidate_7a4.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_consolidated_batches_remain_excluded_and_review_unfilled | FunctionDef | 7-16 |  |
| test_snapshot_checksum_and_scope_changes_rejected | FunctionDef | 19-26 |  |

## thesis-log-anomaly/tests/test_context.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| event | FunctionDef | 14-17 |  |
| test_single_scope_is_pushed_down_and_pit_closed | FunctionDef | 20-40 |  |
| test_duplicate_conflict_ties_and_invalid_fields | FunctionDef | 43-55 |  |
| test_cross_service_timeline_preserves_only_linked_evidence | FunctionDef | 58-68 |  |
| test_complete_requires_trusted_closed_manifest | FunctionDef | 71-78 |  |
| test_polling_opens_a_new_snapshot_and_records_change | FunctionDef | 81-89 |  |
| test_context_http_contract_and_timeout | FunctionDef | 92-112 |  |
| handler | FunctionDef | 23-35 |  |
| Store | ClassDef | 93-102 |  |
| ready | FunctionDef | 94-95 |  |
| fetch | FunctionDef | 97-102 |  |

## thesis-log-anomaly/tests/test_context_integration.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| context | FunctionDef | 19-20 |  |
| detection | FunctionDef | 23-28 |  |
| test_eligibility_gate | FunctionDef | 38-42 |  |
| test_package_preserves_evidence_and_completeness | FunctionDef | 56-82 |  |
| test_context_client_validation | FunctionDef | 100-144 |  |
| test_disabled_has_no_storage_or_http_side_effect | FunctionDef | 147-148 |  |
| exercise | AsyncFunctionDef | 101-143 |  |
| mock | AsyncFunctionDef | 123-132 |  |

## thesis-log-anomaly/tests/test_context_integration_pipeline.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_elasticsearch_monitoring_hybrid_context_sqlite | FunctionDef | 23-152 |  |
| prohibit_real_network | FunctionDef | 156-160 |  |
| exercise | AsyncFunctionDef | 24-150 |  |
| blocked | FunctionDef | 157-158 |  |
| elastic | FunctionDef | 49-60 |  |
| observe | AsyncFunctionDef | 69-81 |  |

## thesis-log-anomaly/tests/test_context_integration_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| insert | FunctionDef | 19-24 |  |
| store | FunctionDef | 28-33 |  |
| states | FunctionDef | 36-38 |  |
| package | FunctionDef | 41-43 |  |
| test_migration_has_no_backfill_and_is_idempotent | FunctionDef | 46-56 |  |
| test_retry_limit_and_exponential_backoff | FunctionDef | 59-75 |  |
| test_concurrency_and_expired_claim_fencing | FunctionDef | 78-93 |  |
| test_concurrency_limit_applies_to_different_traces | FunctionDef | 96-103 |  |
| test_atomic_commit_if_worker_crashes_before_acknowledgement | FunctionDef | 106-124 |  |
| test_newer_trace_supersedes_analysis_queue_preserving_history | FunctionDef | 127-139 |  |
| test_storage_missing_and_namespace_mismatch_fail_closed | FunctionDef | 142-148 |  |
| test_hash_corruption_blocks_handoff | FunctionDef | 151-161 |  |
| test_worker_run_processes_job_and_dry_run_is_read_only | FunctionDef | 164-180 |  |
| exercise | AsyncFunctionDef | 60-74 |  |
| retrieve | AsyncFunctionDef | 172-173 |  |
| unavailable | AsyncFunctionDef | 63-64 |  |

## thesis-log-anomaly/tests/test_contract.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_detection_contract_rejects_ground_truth_and_bad_time_order | FunctionDef | 7-18 |  |

## thesis-log-anomaly/tests/test_detection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| row | FunctionDef | 19-22 |  |
| test_es_pagination_dedup_and_order | FunctionDef | 25-51 |  |
| test_conflicting_duplicate_rejected | FunctionDef | 54-62 |  |
| test_api_not_ready_and_no_label_echo | FunctionDef | 65-84 |  |
| test_pool_and_online_overlap_guards | FunctionDef | 87-98 |  |
| research_root | FunctionDef | 101-106 |  |
| test_candidate_shapes_oov_padding_truncation | FunctionDef | 109-128 |  |
| test_checkpoint_digest_mismatch_stops_before_load | FunctionDef | 131-142 |  |
| test_prototype_scoring_and_fallback | FunctionDef | 145-156 |  |
| test_wrapper_uses_inference_context_on_fixture | FunctionDef | 159-173 |  |
| handler | FunctionDef | 30-44 |  |
| inspect_fixture | FunctionDef | 164-167 |  |

## thesis-log-anomaly/tests/test_gemini_pipeline.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_gemini_package_binding_replay_persistence_and_incident_projection | FunctionDef | 20-70 |  |
| FakeGemini | ClassDef | 39-45 |  |
| generate | FunctionDef | 43-45 |  |

## thesis-log-anomaly/tests/test_gemini_provider.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| authorized | FunctionDef | 16-28 |  |
| test_missing_configuration_blocks_provider | FunctionDef | 36-39 |  |
| test_bounded_workflow_authorization_keeps_expiry_gate | FunctionDef | 42-50 |  |
| offline_sdk | FunctionDef | 54-75 |  |
| test_sdk_structured_request_scope_and_two_call_cap | FunctionDef | 78-119 |  |
| test_sdk_does_not_retry_or_disclose_errors | FunctionDef | 126-140 |  |
| test_failed_gemini_response_is_captured_once_when_scoped | FunctionDef | 144-171 |  |
| test_upstream_diagnostics_preserve_public_contract | FunctionDef | 186-214 |  |
| test_network_and_malformed_diagnostics | FunctionDef | 223-242 |  |
| install | FunctionDef | 59-73 |  |
| succeeded | FunctionDef | 79-104 |  |
| failed | FunctionDef | 127-134 |  |
| failed | FunctionDef | 153-163 |  |
| unexpected_fallback | FunctionDef | 189-190 |  |
| fail | FunctionDef | 224-233 |  |
| send | FunctionDef | 62-64 |  |
| init | FunctionDef | 66-70 |  |

## thesis-log-anomaly/tests/test_ground_truth_7a2.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| source | FunctionDef | 14-17 |  |
| test_dossier_links_order_product_and_preserves_blank_review | FunctionDef | 20-34 |  |
| test_sealed_trace_and_delayed_ack | FunctionDef | 37-63 |  |
| test_repeat_audit_preserves_pilot_and_isolates_ground_truth | FunctionDef | 66-77 |  |

## thesis-log-anomaly/tests/test_hybrid_api.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| disallow_live_http | FunctionDef | 14-19 |  |
| test_hybrid_pit_isolation_and_evidence | FunctionDef | 23-59 |  |
| test_backend_errors_remain_errors | FunctionDef | 68-94 |  |
| test_contract_validation_capabilities_and_legacy | FunctionDef | 97-114 |  |
| test_model_only_no_query_and_capabilities_even_with_legacy_runtime | FunctionDef | 117-134 |  |
| test_request_deadline_returns_early_and_worker_cleans_up_pit | FunctionDef | 137-159 |  |
| fail | FunctionDef | 15-16 |  |
| elastic | FunctionDef | 29-43 |  |
| elastic | FunctionDef | 71-83 |  |
| Never | ClassDef | 118-123 |  |
| elastic | FunctionDef | 141-148 |  |
| snapshot | FunctionDef | 119-120 |  |
| detect | FunctionDef | 122-123 |  |

## thesis-log-anomaly/tests/test_hybrid_detection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_auto_uses_rules_when_domain_unverified | FunctionDef | 15-22 |  |
| test_rules_do_not_inspect_model | FunctionDef | 25-33 |  |
| test_model_only_preserves_readiness_guard | FunctionDef | 44-52 |  |
| test_model_fallback_policy | FunctionDef | 62-82 |  |
| test_approved_model_double_stops_routing_after_decision | FunctionDef | 86-100 |  |
| test_model_evidence_is_validated | FunctionDef | 104-113 |  |
| test_rule_context_and_duplicates | FunctionDef | 121-125 |  |
| test_rule_failure_after_model_failure_remains_error | FunctionDef | 128-138 |  |
| test_snapshot_failure_does_not_score_or_run_rules | FunctionDef | 141-148 |  |

## thesis-log-anomaly/tests/test_incident_dashboard.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_dashboard_auth_filters_legacy_and_retention | FunctionDef | 10-40 |  |

## thesis-log-anomaly/tests/test_incident_integration.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_pipeline_to_incident_rest_api | FunctionDef | 34-211 |  |
| forbid_real_http | FunctionDef | 215-219 |  |
| exercise | AsyncFunctionDef | 35-209 |  |
| forbidden | FunctionDef | 216-217 |  |
| transfer | FunctionDef | 59-61 |  |
| transport | FunctionDef | 71-82 |  |
| analyze | AsyncFunctionDef | 87-96 |  |
| elastic | FunctionDef | 72-81 |  |
| webhook | AsyncFunctionDef | 114-118 |  |
| Unavailable | ClassDef | 124-126 |  |
| revision | AsyncFunctionDef | 135-138 |  |
| retrieve | AsyncFunctionDef | 125-126 |  |

## thesis-log-anomaly/tests/test_incident_management.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| setup | FunctionDef | 32-47 |  |
| managed | FunctionDef | 50-51 |  |
| transfer | FunctionDef | 54-56 |  |
| test_early_detection_eligibility_before_context | FunctionDef | 65-77 |  |
| test_no_historical_backfill_and_idempotent_migration | FunctionDef | 80-94 |  |
| test_crash_before_and_after_persistence_replay_by_receipt | FunctionDef | 97-110 |  |
| test_status_conflicts_history_and_reopen | FunctionDef | 113-142 |  |
| test_api_filters_paging_auth_history_and_legacy_preservation | FunctionDef | 145-193 |  |
| test_database_failure_and_disabled_worker_are_safe | FunctionDef | 196-213 |  |
| test_forbidden_source_metadata_is_quarantined | FunctionDef | 216-222 |  |
| test_namespace_distinguishes_same_trace_and_replay_keeps_identity | FunctionDef | 225-235 |  |
| test_late_detection_does_not_auto_reopen_resolved_incident | FunctionDef | 238-250 |  |
| advance | FunctionDef | 122-124 |  |

## thesis-log-anomaly/tests/test_incident_workflow.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| context | FunctionDef | 19-24 |  |
| test_authenticated_workflow_idempotency_and_persistence | FunctionDef | 27-61 |  |
| test_failure_classification_suppresses_notifications | FunctionDef | 70-81 |  |
| test_openai_configuration_is_rejected_before_execution_by_scope_header | FunctionDef | 84-94 |  |
| test_pending_claim_and_local_notification_cooldown | FunctionDef | 97-113 |  |
| test_gemini_workflow_requires_configured_provider_and_preserves_report | FunctionDef | 118-142 |  |
| route | FunctionDef | 71-75 |  |
| Other | ClassDef | 85-89 |  |
| route | FunctionDef | 31-39 |  |
| generate | FunctionDef | 88-89 |  |
| route | FunctionDef | 123-132 |  |

## thesis-log-anomaly/tests/test_integration.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| db_configs | FunctionDef | 29-45 |  |
| serve | FunctionDef | 49-65 |  |
| stack | FunctionDef | 69-82 |  |
| populate | FunctionDef | 85-89 |  |
| test_live_services_postgresql_crud_and_w3c_trace | FunctionDef | 92-119 |  |
| test_fault_scenarios | FunctionDef | 129-151 |  |
| test_user_originated_order_failures | FunctionDef | 157-168 |  |
| launch | FunctionDef | 72-78 |  |

## thesis-log-anomaly/tests/test_llm.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| context | FunctionDef | 20-26 |  |
| test_context_validation_duplicate_wrong_trace_scope_and_timestamp | FunctionDef | 29-43 |  |
| test_injection_projection_and_budget | FunctionDef | 46-55 |  |
| test_output_schema_and_valid_id_does_not_ground_false_observation | FunctionDef | 58-74 |  |
| test_dependency_exhausted_is_citable_but_other_messages_are_not | FunctionDef | 77-96 |  |
| test_single_service_cannot_assign_root_cause_to_uncited_dependency | FunctionDef | 99-115 |  |
| test_single_service_cannot_list_dependency_without_direct_observation | FunctionDef | 118-126 |  |
| test_mock_single_cross_pair_and_cached_get | FunctionDef | 129-140 |  |
| test_provider_errors_are_structured | FunctionDef | 144-151 |  |
| test_retry_consumes_one_external_budget_unit_each | FunctionDef | 154-172 |  |
| test_invalid_model_output_logs_only_fixed_reason | FunctionDef | 180-211 |  |
| test_readiness_without_key_and_context_timeout | FunctionDef | 214-225 |  |
| test_real_smoke_requires_credentials_and_explicit_approval | FunctionDef | 228-242 |  |
| test_real_smoke_preflight_refuses_retries_and_nonfresh_budget | FunctionDef | 245-252 |  |
| Failing | ClassDef | 145-147 |  |
| Retrying | ClassDef | 155-162 |  |
| Invalid | ClassDef | 181-191 |  |
| unavailable | FunctionDef | 220-221 |  |
| generate | FunctionDef | 146-147 |  |
| generate | FunctionDef | 159-162 |  |
| generate | FunctionDef | 182-191 |  |

## thesis-log-anomaly/tests/test_logging_file.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_file_and_docker_handlers_emit_same_event | FunctionDef | 7-28 |  |

## thesis-log-anomaly/tests/test_micro_domain.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| make_session | FunctionDef | 8-12 |  |
| test_parser_uses_observed_message_and_preserves_lineage | FunctionDef | 15-25 |  |
| test_family_and_observed_signatures_cannot_cross_split | FunctionDef | 28-37 |  |
| test_split_can_accept_independent_groups | FunctionDef | 40-50 |  |

## thesis-log-anomaly/tests/test_monitoring_integration.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_entire_pipeline_restart_replay_and_late_evidence | FunctionDef | 18-109 |  |
| prohibit_live_http | FunctionDef | 113-117 |  |
| exercise | AsyncFunctionDef | 19-107 |  |
| blocked | FunctionDef | 114-115 |  |
| handler | FunctionDef | 31-51 |  |
| poll_es | FunctionDef | 53-55 |  |
| hybrid_es | FunctionDef | 57-58 |  |
| capture | AsyncFunctionDef | 64-66 |  |

## thesis-log-anomaly/tests/test_monitoring_store.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| settings | FunctionDef | 22-24 |  |
| store | FunctionDef | 28-31 |  |
| query | FunctionDef | 34-36 |  |
| hit | FunctionDef | 39-40 |  |
| add | FunctionDef | 43-44 |  |
| output | FunctionDef | 47-48 |  |
| test_duplicates_persist_across_batches_and_restart | FunctionDef | 52-60 |  |
| test_conflict_missing_identifiers_and_trace_grouping | FunctionDef | 63-71 |  |
| test_quiet_and_max_wait_with_new_events | FunctionDef | 74-80 |  |
| test_concurrent_claims_limited_and_same_trace_fenced | FunctionDef | 83-88 |  |
| test_late_event_during_detection_retains_prior_version | FunctionDef | 91-102 |  |
| test_max_retries_and_timeout_cooldown | FunctionDef | 105-117 |  |
| test_regular_backoff_exponent | FunctionDef | 120-126 |  |
| test_checkpoint_scope_and_initial_policy | FunctionDef | 129-135 |  |
| test_lookback_and_resume | FunctionDef | 138-147 |  |
| test_corrupt_checkpoint_fails_closed | FunctionDef | 151-160 |  |
| test_restart_recovers_durable_state | FunctionDef | 164-193 |  |
| test_result_and_trace_transition_roll_back_together | FunctionDef | 196-207 |  |
| test_processing_results_and_eligibility | FunctionDef | 217-225 |  |
| test_unpolled_evidence_is_preserved_without_assuming_consistency | FunctionDef | 228-235 |  |
| interrupted | FunctionDef | 168-170 |  |

## thesis-log-anomaly/tests/test_monitoring_worker.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_poll_outcomes_and_pit_cleanup | FunctionDef | 28-57 |  |
| test_detection_client_validates_and_classifies | FunctionDef | 69-95 |  |
| test_disabled_and_dry_run_have_no_local_or_detection_side_effects | FunctionDef | 99-112 |  |
| test_graceful_shutdown_drains_inflight_and_stops_scheduling | FunctionDef | 115-142 |  |
| test_poll_failure_after_page_persistence_keeps_watermark | FunctionDef | 145-166 |  |
| test_invalid_configuration_fails_closed | FunctionDef | 178-180 |  |
| test_detector_failure_degrades_status_without_claiming_readiness | FunctionDef | 183-194 |  |
| exercise | AsyncFunctionDef | 29-56 |  |
| exercise | AsyncFunctionDef | 70-94 |  |
| exercise | AsyncFunctionDef | 100-111 |  |
| exercise | AsyncFunctionDef | 116-141 |  |
| exercise | AsyncFunctionDef | 146-165 |  |
| handler | FunctionDef | 31-46 |  |
| handler | AsyncFunctionDef | 71-89 |  |
| poll | AsyncFunctionDef | 104-107 |  |
| detect | AsyncFunctionDef | 124-127 |  |
| poll | AsyncFunctionDef | 129-131 |  |
| handler | FunctionDef | 148-157 |  |
| unavailable | FunctionDef | 84-85 |  |

## thesis-log-anomaly/tests/test_producer_accounting.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_producer_sequence_seal_and_after_seal | FunctionDef | 13-26 |  |
| test_flush_failure_distinguished_from_handoff | FunctionDef | 29-44 |  |
| test_multiservice_detects_missing_duplicate_delayed_and_late | FunctionDef | 47-65 |  |
| test_7a3_bundle_backward_compatible | FunctionDef | 68-75 |  |
| Broken | ClassDef | 30-32 |  |
| flush | FunctionDef | 31-32 |  |

## thesis-log-anomaly/tests/test_raw_smoke_capture.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_container_capture_is_scoped_bounded_and_exclusive | FunctionDef | 8-20 |  |
| test_operator_copies_exact_bytes_to_local_file_once | FunctionDef | 23-36 |  |

## thesis-log-anomaly/tests/test_rule_detection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| event | FunctionDef | 18-24 |  |
| completion | FunctionDef | 27-28 |  |
| dependency | FunctionDef | 31-34 |  |
| cascade | FunctionDef | 37-42 |  |
| decisions | FunctionDef | 45-46 |  |
| test_rules | FunctionDef | 70-80 |  |
| test_insufficient_data | FunctionDef | 95-99 |  |
| test_cascade_evidence_order_duplicates_and_determinism | FunctionDef | 102-111 |  |
| test_positive_evidence_survives_truncation_and_excludes_conflicting_ids | FunctionDef | 114-118 |  |
| test_cascade_correlates_final_attempt_and_requires_unambiguous_snapshot | FunctionDef | 121-130 |  |
| test_ground_truth_and_activation_fields_have_no_effect | FunctionDef | 133-138 |  |
| test_api_through_elasticsearch_transport | FunctionDef | 150-190 |  |
| test_validation_openapi_unconfigured_and_mecolog_guard | FunctionDef | 193-203 |  |
| test_default_app_wires_existing_elasticsearch_client | FunctionDef | 206-220 |  |
| test_api_reads_multiple_pit_pages | FunctionDef | 223-244 |  |
| elastic | FunctionDef | 153-171 |  |
| transport | FunctionDef | 210-212 |  |
| elastic | FunctionDef | 228-239 |  |

## thesis-log-anomaly/tests/test_smoke_diagnostics.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_extract_validation_diagnostic_discards_unapproved_log_fields | FunctionDef | 6-16 |  |
| test_extract_validation_diagnostic_rejects_unsafe_generated_value | FunctionDef | 19-25 |  |
| test_extract_non_observation_validation_reason_without_raw_fields | FunctionDef | 28-32 |  |
| test_extract_provider_diagnostic_keeps_only_allowlisted_metadata | FunctionDef | 35-45 |  |

## thesis-log-anomaly/tests/test_stage97_preflight.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| config | FunctionDef | 20-23 |  |
| test_actual_merged_compose_has_expected_scope | FunctionDef | 26-31 |  |
| test_merged_configuration_fails_closed | FunctionDef | 37-63 |  |
| test_operator_gate_requires_a_signed_off_scoped_phase | FunctionDef | 66-80 |  |
| test_env_template_cannot_be_used_live | FunctionDef | 83-87 |  |
| test_order_request_claim_cannot_be_replayed | FunctionDef | 90-95 |  |
| test_event_join_checks_identity_and_shared_payload | FunctionDef | 98-108 |  |
| test_injected_readonly_evidence_snippets_compile | FunctionDef | 111-119 |  |
| test_synthetic_probe_creates_only_a_workflow_fixture | FunctionDef | 122-134 |  |
| test_plan_freeze_and_case_denominators | FunctionDef | 137-142 |  |
| verify | FunctionDef | 112-114 |  |

## thesis-log-anomaly/tests/test_telemetry_receipts.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| row | FunctionDef | 22-25 |  |
| reports | FunctionDef | 28-38 |  |
| test_completeness_guards_missing_and_scope | FunctionDef | 41-51 |  |
| test_delayed_missing_duplicate_and_content_mismatch | FunctionDef | 54-65 |  |
| test_integrity_and_invalid_version | FunctionDef | 68-79 |  |
| test_context_version_keeps_old_schema_and_late_detection | FunctionDef | 82-94 |  |
| test_reviewer_requires_authorization_and_bound_signature | FunctionDef | 97-114 |  |

## thesis-log-anomaly/tests/test_workflow_dispatcher.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| setup | FunctionDef | 29-38 |  |
| seed | FunctionDef | 41-49 |  |
| state | FunctionDef | 52-54 |  |
| start | FunctionDef | 57-61 |  |
| test_only_ready_enters_outbox | FunctionDef | 65-68 |  |
| test_package_changes_before_dispatch_are_blocked | FunctionDef | 72-91 |  |
| test_no_backfill_and_concurrent_claim_restart | FunctionDef | 94-111 |  |
| test_accepted_and_ambiguous_dispatch_never_replays | FunctionDef | 114-119 |  |
| test_crash_after_marking_dispatch_is_unknown | FunctionDef | 122-126 |  |
| test_backoff_only_for_definite_connection_failure | FunctionDef | 129-141 |  |
| test_client_classifies_delivery | FunctionDef | 149-163 |  |
| test_mock_api_auth_lineage_validation_and_replay | FunctionDef | 172-222 |  |
| test_supersession_during_analysis_keeps_old_result | FunctionDef | 225-236 |  |
| test_concurrent_webhook_and_late_delivery_reconcile_same_key | FunctionDef | 239-269 |  |
| test_crash_after_analysis_before_persistence_keeps_unknown | FunctionDef | 272-285 |  |
| test_external_and_shared_runtime_configuration_is_rejected | FunctionDef | 291-293 |  |
| test_disabled_never_reads_storage_and_no_auth_by_default | FunctionDef | 296-299 |  |
| exercise | AsyncFunctionDef | 152-162 |  |
| analysis | AsyncFunctionDef | 179-193 |  |
| exercise | AsyncFunctionDef | 244-266 |  |
| webhook | AsyncFunctionDef | 153-159 |  |
| analysis | AsyncFunctionDef | 248-252 |  |
| post | AsyncFunctionDef | 257-258 |  |

## thesis-log-anomaly/tests/test_workflow_integration.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| test_export_uses_known_nodes_fixed_destination_and_distinct_routes | FunctionDef | 31-49 |  |
| test_pipeline_through_mock_n8n_boundary | FunctionDef | 56-198 |  |
| disallow_live_http | FunctionDef | 202-206 |  |
| exercise | AsyncFunctionDef | 57-196 |  |
| fail | FunctionDef | 203-204 |  |
| es | FunctionDef | 82-89 |  |
| analyze | AsyncFunctionDef | 91-103 |  |
| n8n | AsyncFunctionDef | 120-133 |  |

## thesis-log-anomaly/tools/audit_benchmark_7a8.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| describe_group | FunctionDef | 33-36 |  |
| ref | FunctionDef | 39-40 |  |
| signature | FunctionDef | 43-45 |  |
| historical_signatures | FunctionDef | 48-58 |  |
| audit | FunctionDef | 61-186 |  |
| main | FunctionDef | 189-199 |  |
| prepare | FunctionDef | 202-254 |  |

## thesis-log-anomaly/tools/audit_research.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 12-13 |  |
| canonical_hash | FunctionDef | 16-17 |  |
| audit | FunctionDef | 20-47 |  |

## thesis-log-anomaly/tools/authorize_benchmark_7a8r_v4_development.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 11-31 |  |

## thesis-log-anomaly/tools/benchmark.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| audit_runs | FunctionDef | 18-101 |  |
| dump | FunctionDef | 104-106 |  |
| report | FunctionDef | 109-121 |  |
| main | FunctionDef | 124-170 |  |
| root | FunctionDef | 49-52 |  |

## thesis-log-anomaly/tools/benchmark_readiness_7a5i.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| check_reference | FunctionDef | 19-23 |  |
| reviewer_packet | FunctionDef | 26-46 |  |
| actual_review | FunctionDef | 49-64 | Verify human-supplied material; fixture labels and status strings alone do not count. |
| confirmed | FunctionDef | 67-75 |  |
| plan | FunctionDef | 78-158 |  |
| main | FunctionDef | 161-170 |  |

## thesis-log-anomaly/tools/build_monitoring_dashboard.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| request | FunctionDef | 16-21 |  |
| spec | FunctionDef | 24-33 |  |
| main | FunctionDef | 83-115 |  |

## thesis-log-anomaly/tools/check_micro_compatibility.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| check_compatibility | FunctionDef | 17-125 |  |
| main | FunctionDef | 128-141 |  |
| cached | FunctionDef | 102-106 |  |
| parser | FunctionDef | 98-100 |  |

## thesis-log-anomaly/tools/check_stage_9_1_integrity.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read_json | FunctionDef | 69-70 |  |
| verify_digests | FunctionDef | 73-80 |  |
| frozen | FunctionDef | 83-88 |  |
| verify_manifest | FunctionDef | 91-92 |  |
| bundles | FunctionDef | 95-104 |  |
| cohort | FunctionDef | 107-112 |  |
| research | FunctionDef | 115-119 |  |
| unchanged_known_llm_sources | FunctionDef | 122-127 |  |
| git_names | FunctionDef | 130-132 |  |
| main | FunctionDef | 135-171 |  |
| check | FunctionDef | 149-154 |  |

## thesis-log-anomaly/tools/cohort_review_7a6b.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| compare | FunctionDef | 15-22 |  |
| cohort | FunctionDef | 25-39 |  |
| import_review | FunctionDef | 42-58 |  |
| main | FunctionDef | 61-78 |  |

## thesis-log-anomaly/tools/collect_benchmark_7a1.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| digest | FunctionDef | 31-33 |  |
| reconcile | FunctionDef | 36-64 |  |
| executed | FunctionDef | 67-84 | Check scenario behavior only. Causal annotation requires a human. |
| groups | FunctionDef | 87-106 |  |
| validate_split | FunctionDef | 109-130 |  |
| similarity | FunctionDef | 133-148 |  |
| validate_run_manifest | FunctionDef | 151-198 |  |
| run | FunctionDef | 201-321 |  |
| main | FunctionDef | 324-357 |  |
| root | FunctionDef | 90-93 |  |
| observe | FunctionDef | 215-284 |  |

## thesis-log-anomaly/tools/collect_benchmark_7a4.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| exclusion | FunctionDef | 29-38 |  |
| preflight | FunctionDef | 41-66 |  |
| elasticsearch_ready | FunctionDef | 69-73 |  |
| rollback_settings | FunctionDef | 76-84 |  |
| rollback_readiness | FunctionDef | 87-98 |  |
| finalize | FunctionDef | 101-235 |  |
| main | FunctionDef | 238-272 |  |

## thesis-log-anomaly/tools/collect_benchmark_7a5b.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| select | FunctionDef | 13-15 |  |
| dry_run | FunctionDef | 18-25 |  |
| verify_run | FunctionDef | 28-48 |  |
| write_bundle | FunctionDef | 51-68 |  |
| collect_fixture | AsyncFunctionDef | 71-119 | Fixture adapter operations must be cancellable and perform zero hidden POSTs. |

## thesis-log-anomaly/tools/collect_benchmark_7a5c.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| remaining | FunctionDef | 23-27 |  |
| runtime | FunctionDef | 30-42 |  |
| postflight | FunctionDef | 45-61 |  |
| save_pair | FunctionDef | 64-91 |  |
| live | FunctionDef | 94-123 |  |
| main | FunctionDef | 126-149 |  |

## thesis-log-anomaly/tools/collect_benchmark_7a5e.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Deadlines | ClassDef | 22-53 |  |
| approval_matches | FunctionDef | 56-66 |  |
| dry_run | FunctionDef | 69-72 |  |
| execute | FunctionDef | 75-121 |  |
| main | FunctionDef | 124-154 |  |
| __init__ | FunctionDef | 25-29 |  |
| request_deadline | FunctionDef | 31-34 |  |
| response_received | FunctionDef | 36-38 |  |
| cleanup_deadline | FunctionDef | 40-41 |  |
| settle | FunctionDef | 43-53 |  |

## thesis-log-anomaly/tools/collect_benchmark_7a6c.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| dry_run | FunctionDef | 20-23 |  |
| execute | FunctionDef | 26-76 |  |
| main | FunctionDef | 79-102 |  |

## thesis-log-anomaly/tools/collect_benchmark_7a7.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| locked_plan | FunctionDef | 16-28 |  |
| CohortGate | ClassDef | 31-51 |  |
| expose | FunctionDef | 54-61 |  |
| export | FunctionDef | 64-100 |  |
| main | FunctionDef | 103-130 |  |
| __init__ | FunctionDef | 32-38 |  |
| scope | FunctionDef | 40-41 |  |
| output_parent | FunctionDef | 43-44 |  |
| check_binding | FunctionDef | 46-51 |  |

## thesis-log-anomaly/tools/collect_micro_dataset.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| write | FunctionDef | 20-22 |  |
| await_snapshot | FunctionDef | 25-36 |  |
| collect | FunctionDef | 39-148 |  |
| main | FunctionDef | 151-158 |  |

## thesis-log-anomaly/tools/collection_gate_7a6b.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| CollectionBlocked | ClassDef | 12-13 |  |
| PostGate | ClassDef | 25-84 |  |
| business_post | FunctionDef | 87-92 |  |
| RuntimeLease | ClassDef | 95-111 | Persist a stop marker if rollback/postflight cannot be verified. |
| __init__ | FunctionDef | 26-33 |  |
| scope | FunctionDef | 35-36 |  |
| output_parent | FunctionDef | 38-39 |  |
| check_binding | FunctionDef | 41-42 | Additional scope checks for specialized admissions. |
| check | FunctionDef | 44-72 |  |
| consume | FunctionDef | 74-84 |  |
| __init__ | FunctionDef | 97-99 |  |
| acquire | FunctionDef | 101-108 |  |
| release | FunctionDef | 110-111 |  |

## thesis-log-anomaly/tools/collection_readiness_7a6a.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| check | FunctionDef | 15-56 |  |
| main | FunctionDef | 59-73 |  |

## thesis-log-anomaly/tools/consolidate_7a4.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| verify_hashes | FunctionDef | 21-27 |  |
| pairing | FunctionDef | 30-44 |  |
| consolidate | FunctionDef | 47-148 |  |
| write_csv | FunctionDef | 151-156 |  |
| main | FunctionDef | 159-175 |  |
| pending | FunctionDef | 92-102 |  |

## thesis-log-anomaly/tools/evaluate_automatic_pipeline.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| stamp | FunctionDef | 21-22 |  |
| main | FunctionDef | 25-154 |  |
| save | FunctionDef | 54-55 |  |
| resources | FunctionDef | 57-58 |  |

## thesis-log-anomaly/tools/fault_adapters_7a6c.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Adapter | ClassDef | 9-14 |  |
| runtime_fault_db_health | FunctionDef | 26-32 |  |
| verify_timeouts | FunctionDef | 35-39 |  |
| product_completed_late | FunctionDef | 42-46 |  |
| await_timeout_trace | FunctionDef | 49-62 | Do not seal before the downstream Product server has completed. |
| verify_observed | FunctionDef | 65-87 |  |

## thesis-log-anomaly/tools/freeze_benchmark_7a8r.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| file_ref | FunctionDef | 39-40 |  |
| checked | FunctionDef | 43-53 |  |
| label_checks | FunctionDef | 56-84 |  |
| files_for | FunctionDef | 87-93 |  |
| scope_record | FunctionDef | 96-98 |  |
| freeze | FunctionDef | 101-199 |  |
| gate | FunctionDef | 202-282 |  |
| main | FunctionDef | 285-296 |  |

## thesis-log-anomaly/tools/import_review_7a3.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Decision | ClassDef | 15-21 |  |
| signature | FunctionDef | 24-28 |  |
| verify | FunctionDef | 31-54 |  |
| main | FunctionDef | 57-75 |  |

## thesis-log-anomaly/tools/init_context_env.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 10-25 |  |

## thesis-log-anomaly/tools/init_detection_env.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 11-27 |  |

## thesis-log-anomaly/tools/init_incident_dashboard.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 6-15 |  |

## thesis-log-anomaly/tools/init_n8n_env.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 7-12 |  |

## thesis-log-anomaly/tools/init_n8n_owner.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 12-51 |  |

## thesis-log-anomaly/tools/monitoring_probe.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| get | FunctionDef | 14-19 |  |

## thesis-log-anomaly/tools/pipeline_runtime.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read_env | FunctionDef | 21-23 |  |
| environment | FunctionDef | 26-31 |  |
| command | FunctionDef | 34-40 |  |
| docker | FunctionDef | 43-48 |  |
| compose | FunctionDef | 51-53 |  |
| query | FunctionDef | 56-59 |  |
| wait_query | FunctionDef | 62-71 |  |
| activate_workflow | FunctionDef | 74-97 |  |
| initialize | FunctionDef | 100-109 |  |
| start | FunctionDef | 112-131 |  |
| main | FunctionDef | 134-145 |  |

## thesis-log-anomaly/tools/prepare_benchmark_7a8r_v4_1200.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 13-36 |  |

## thesis-log-anomaly/tools/prepare_benchmark_7a8r_v4_development.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 10-30 |  |

## thesis-log-anomaly/tools/prepare_benchmark_7a8r_v4_development_timeout_retry.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 10-28 |  |

## thesis-log-anomaly/tools/prepare_benchmark_7a8r_v4_retry.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 10-35 |  |

## thesis-log-anomaly/tools/prepare_benchmark_7a8r_v4_timeout60.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 13-48 |  |

## thesis-log-anomaly/tools/raw_smoke_capture.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| copy_one_raw_response | FunctionDef | 14-47 |  |

## thesis-log-anomaly/tools/render_llm_evidence.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 27-28 |  |
| result_rows | FunctionDef | 31-32 |  |
| context_view | FunctionDef | 35-38 |  |
| smoke_view | FunctionDef | 41-50 |  |
| analysis_view | FunctionDef | 53-57 |  |
| comparison_view | FunctionDef | 60-69 |  |
| evidence_view | FunctionDef | 72-108 |  |
| Figure | ClassDef | 111-161 |  |
| render_context | FunctionDef | 164-183 |  |
| render_smoke | FunctionDef | 186-200 |  |
| render_analysis | FunctionDef | 203-212 |  |
| render_evidence | FunctionDef | 215-233 |  |
| render_comparison | FunctionDef | 236-266 |  |
| main | FunctionDef | 269-293 |  |
| __init__ | FunctionDef | 120-128 |  |
| font | FunctionDef | 132-137 |  |
| text | FunctionDef | 139-141 |  |
| table | FunctionDef | 143-155 |  |
| finish | FunctionDef | 157-161 |  |

## thesis-log-anomaly/tools/run_benchmark_7a8r_v4_retry.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| retry_reason | FunctionDef | 16-26 |  |
| read | FunctionDef | 28-29 |  |
| write_new | FunctionDef | 31-35 |  |
| inputs | FunctionDef | 37-62 |  |
| preflight | FunctionDef | 64-74 |  |
| execute | FunctionDef | 76-157 |  |
| main | FunctionDef | 159-172 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_004_single.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 28-29 |  |
| write_new | FunctionDef | 32-35 |  |
| stop_llm | FunctionDef | 38-41 |  |
| main | FunctionDef | 44-110 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_005_single.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 28-29 |  |
| write_new | FunctionDef | 32-35 |  |
| stop_llm | FunctionDef | 38-41 |  |
| main | FunctionDef | 44-110 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_006_cross.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 21-94 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_006_single.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 28-29 |  |
| write_new | FunctionDef | 32-35 |  |
| stop_llm | FunctionDef | 38-41 |  |
| main | FunctionDef | 44-110 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_007_cross.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 23-103 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_007_single.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 30-31 |  |
| write_new | FunctionDef | 34-37 |  |
| stop_llm | FunctionDef | 40-43 |  |
| main | FunctionDef | 46-119 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_008_cross.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 23-103 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_008_single.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 30-31 |  |
| write_new | FunctionDef | 34-37 |  |
| stop_llm | FunctionDef | 40-43 |  |
| main | FunctionDef | 46-119 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_009_cross.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 23-103 |  |

## thesis-log-anomaly/tools/run_gemini_smoke_7b1_009_single.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 30-31 |  |
| write_new | FunctionDef | 34-37 |  |
| stop_llm | FunctionDef | 40-43 |  |
| main | FunctionDef | 46-119 |  |

## thesis-log-anomaly/tools/run_incident_gemini_demo.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read_env | FunctionDef | 21-23 |  |
| compose | FunctionDef | 26-30 |  |
| main | FunctionDef | 33-163 |  |
| save | FunctionDef | 65-68 |  |
| activate | FunctionDef | 88-102 |  |
| attempt | FunctionDef | 104-133 |  |

## thesis-log-anomaly/tools/smoke_diagnostics.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| safe_value | FunctionDef | 23-26 |  |
| extract_validation_diagnostic | FunctionDef | 29-54 |  |
| extract_smoke_diagnostic | FunctionDef | 57-86 |  |
| capture_smoke_diagnostic | FunctionDef | 89-99 |  |

## thesis-log-anomaly/tools/smoke_producer_accounting.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| compare | FunctionDef | 30-71 |  |
| run | FunctionDef | 74-297 |  |
| budget | FunctionDef | 106-112 |  |
| compose | FunctionDef | 114-121 |  |
| record_attempt | FunctionDef | 184-186 |  |

## thesis-log-anomaly/tools/smoke_telemetry_7a3.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| now | FunctionDef | 25-26 |  |
| run | FunctionDef | 29-98 |  |
| main | FunctionDef | 101-112 |  |

## thesis-log-anomaly/tools/stage97_preflight.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| GateError | ClassDef | 51-52 |  |
| check | FunctionDef | 55-57 |  |
| digest | FunctionDef | 60-61 |  |
| plan_hash | FunctionDef | 64-72 |  |
| external | FunctionDef | 75-78 |  |
| read_env | FunctionDef | 81-104 |  |
| read_env_names | FunctionDef | 107-109 |  |
| approval | FunctionDef | 112-126 |  |
| env_base | FunctionDef | 129-133 |  |
| command | FunctionDef | 136-138 |  |
| compose | FunctionDef | 141-148 |  |
| audit_config | FunctionDef | 151-215 |  |
| local_daemon | FunctionDef | 218-221 |  |
| resources | FunctionDef | 224-246 |  |
| static | FunctionDef | 249-253 |  |

## thesis-log-anomaly/tools/stage97_runtime.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| now_iso | FunctionDef | 37-38 |  |
| local_client | FunctionDef | 41-43 |  |
| artifact | FunctionDef | 46-51 |  |
| live_integrity | FunctionDef | 54-55 |  |
| assert_owned | FunctionDef | 58-66 |  |
| resources_gate | FunctionDef | 69-73 |  |
| up | FunctionDef | 77-78 |  |
| exec_python | FunctionDef | 81-83 |  |
| provision_keys | FunctionDef | 86-102 |  |
| workflow_probe | FunctionDef | 168-192 |  |
| schema | FunctionDef | 195-204 |  |
| statuses | FunctionDef | 207-251 |  |
| bearer | FunctionDef | 254-255 |  |
| no_fault | FunctionDef | 258-262 |  |
| post_once | FunctionDef | 265-268 |  |
| wait_http | FunctionDef | 271-280 |  |
| fixture | FunctionDef | 283-288 |  |
| claim_request | FunctionDef | 291-294 |  |
| get_detection | FunctionDef | 297-302 |  |
| elastic_events | FunctionDef | 305-313 |  |
| log_events | FunctionDef | 316-336 |  |
| persistence | FunctionDef | 339-358 |  |
| incident_evidence | FunctionDef | 361-376 |  |
| collect | FunctionDef | 379-383 |  |
| verify_normal_events | FunctionDef | 386-409 |  |
| normal | FunctionDef | 412-454 |  |
| approved_fault | FunctionDef | 457-501 |  |
| main | FunctionDef | 504-575 |  |
| postgres | FunctionDef | 578-585 |  |

## thesis-log-anomaly/tools/summarize_pipeline_evaluation.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| seconds | FunctionDef | 12-13 |  |
| main | FunctionDef | 16-82 |  |

## thesis-log-anomaly/tools/validate_7a5.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 14-15 |  |
| require | FunctionDef | 18-20 |  |
| reviewer_rows | FunctionDef | 23-45 |  |
| validate | FunctionDef | 48-97 |  |

## thesis-log-anomaly/tools/validate_7a5d.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| descriptor | FunctionDef | 13-14 |  |
| packets | FunctionDef | 17-50 |  |
| validate | FunctionDef | 53-91 |  |

## thesis-log-anomaly/tools/verify_context.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| check_no_labels | FunctionDef | 16-23 |  |
| main | FunctionDef | 26-98 |  |

## thesis-log-anomaly/tools/verify_detection.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 16-57 |  |

## thesis-log-anomaly/tools/verify_elk.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| client | FunctionDef | 22-33 |  |
| wait | FunctionDef | 36-47 |  |
| create_view | FunctionDef | 50-61 |  |
| count | FunctionDef | 64-65 |  |
| trace_search | FunctionDef | 68-75 |  |
| check_trace | FunctionDef | 78-114 |  |
| main | FunctionDef | 117-155 |  |
| request | FunctionDef | 26-31 |  |

## thesis-log-anomaly/tools/verify_ground_truth_7a2.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read | FunctionDef | 17-18 |  |
| moment | FunctionDef | 21-25 |  |
| assess | FunctionDef | 28-92 | Assess a trace against an optional receipt from a separately trusted, closed capture. |
| dossier | FunctionDef | 95-149 |  |
| validate_review | FunctionDef | 152-168 |  |
| run | FunctionDef | 171-205 |  |
| main | FunctionDef | 208-222 |  |
| reaches_root | FunctionDef | 35-43 |  |

## thesis-log-anomaly/tools/verify_incident_dashboard.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 12-49 |  |

## thesis-log-anomaly/tools/verify_llm.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 14-51 |  |

## thesis-log-anomaly/tools/verify_n8n.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| main | FunctionDef | 17-59 |  |

## thesis-log-anomaly/tools/verify_real_llm.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| config_ok | FunctionDef | 19-23 |  |
| smoke | FunctionDef | 26-92 |  |
| main | FunctionDef | 95-119 |  |
| save | FunctionDef | 108-110 |  |

## tuanmartin-MeCoLog-8c446ac/config.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| get_params | FunctionDef | 1-40 |  |

## tuanmartin-MeCoLog-8c446ac/dataloader.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| DataGenerator | ClassDef | 8-65 |  |
| __init__ | FunctionDef | 9-15 | Initialization |
| __len__ | FunctionDef | 18-20 | Denotes the number of batches |
| __getitem__ | FunctionDef | 22-65 | Generate one batch of data |

## tuanmartin-MeCoLog-8c446ac/Drain.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Logcluster | ClassDef | 15-20 |  |
| Node | ClassDef | 23-29 |  |
| LogParser | ClassDef | 32-350 |  |
| __init__ | FunctionDef | 16-20 |  |
| __init__ | FunctionDef | 24-29 |  |
| __init__ | FunctionDef | 33-55 | Attributes<br>----------<br>    rex : regular expressions used in preprocessing (step1)<br>    path : the input path stores the input log file name<br>    depth : depth of all leaf nodes<br>    st : similarity threshold<br>    maxChild : max number of children of an internal node<br>    logName : the name of the input f |
| hasNumbers | FunctionDef | 57-58 |  |
| treeSearch | FunctionDef | 60-86 |  |
| addSeqToPrefixTree | FunctionDef | 88-143 |  |
| seqDist | FunctionDef | 146-160 |  |
| fastMatch | FunctionDef | 163-180 |  |
| getTemplate | FunctionDef | 182-195 |  |
| outputResult | FunctionDef | 197-229 |  |
| printTree | FunctionDef | 232-249 |  |
| parse | FunctionDef | 252-291 |  |
| load_data | FunctionDef | 293-295 |  |
| preprocess | FunctionDef | 297-300 |  |
| log_to_dataframe | FunctionDef | 302-321 | Function to transform log file to dataframe <br>         |
| generate_logformat_regex | FunctionDef | 324-339 | Function to generate regular expression to split log messages<br>         |
| get_parameter_list | FunctionDef | 341-350 |  |

## tuanmartin-MeCoLog-8c446ac/losses.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| prototypical_contrastive_loss | FunctionDef | 5-43 | Symmetric two-prototype contrastive loss (no asymmetric margin). |
| supervised_contrastive_loss | FunctionDef | 46-80 | Episodic supervised contrastive loss over support+query embeddings. |
| asymmetric_prototype_contrastive_loss | FunctionDef | 83-155 | Asymmetric Prototype Contrastive Loss (APCL), episodic form.<br><br>Labels: 0 = normal, 1 = anomaly<br><br>Episodic prototypes from support:<br>    mu_norm = mean(z_support[y_support==0])<br>    mu_anom = mean(z_support[y_support==1])<br><br>Unified query loss:<br>    delta(z_q, y_q) = 1[y_q==1] * ReLU(z_q . mu_norm)<br>    L_q  |

## tuanmartin-MeCoLog-8c446ac/meta_test.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ensure_experiment_csv_schema | FunctionDef | 88-106 | Rewrite CSV if header is missing columns so DictWriter rows align. |
| encode_batches | FunctionDef | 192-251 |  |
| balance_query_by_anomaly_ratio | FunctionDef | 253-269 | Subsample normal query indices so n_anom / n_norm >= min_abnormal_per_normal<br>(when both classes are present). Anomalies are kept; normals are capped. |
| sample_query_indices | FunctionDef | 272-280 |  |
| _load_attack_label_map | FunctionDef | 282-297 |  |
| _fine_class_colors | FunctionDef | 300-312 |  |
| plot_embeddings | FunctionDef | 315-382 |  |
| compute_prototypes | FunctionDef | 385-393 |  |
| prototype_scores | FunctionDef | 395-403 | Anomaly score = sim(z, mu_anom) - sim(z, mu_norm).<br>Positive = more similar to anomaly prototype than normal prototype.<br>Prediction: score > 0 means anomaly (argmax of two prototype sims). |
| _pad_seq_2d | FunctionDef | 196-205 |  |
| _pad_seq_3d | FunctionDef | 207-214 |  |
| scatter_group | FunctionDef | 345-362 |  |

## tuanmartin-MeCoLog-8c446ac/meta_train.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| sample_episode | FunctionDef | 28-60 |  |
| _pad_seq_2d | FunctionDef | 63-72 |  |
| _pad_seq_3d | FunctionDef | 75-82 |  |
| build_episode_embeddings | FunctionDef | 85-139 |  |
| encode_batches | FunctionDef | 142-203 | Batch encoder for visualization (same layout as meta_test.encode_batches, no global args). |
| sample_query_indices | FunctionDef | 206-214 |  |
| plot_normal_abnormal_embeddings | FunctionDef | 217-239 | PCA of CLS embeddings; one scatter: normal vs abnormal (training / source data). |
| run_embedding_viz | FunctionDef | 242-301 | PCA scatter before vs after meta-training on a training-set subsample (source system). |
| main | FunctionDef | 304-464 |  |
| _pad_seq_2d | FunctionDef | 148-157 |  |
| _pad_seq_3d | FunctionDef | 159-166 |  |

## tuanmartin-MeCoLog-8c446ac/model.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| _rotate_half | FunctionDef | 13-18 | Split last dim in half and rotate: [-x2, x1] (pairs with RoPE cos/sin layout). |
| apply_rotary_pos_emb | FunctionDef | 21-28 | q, k: (batch, n_heads, seq_len, head_dim)<br>cos, sin: (1, 1, seq_len, head_dim) broadcastable to q/k |
| RotaryEmbedding | ClassDef | 31-81 | RoPE frequencies for relative positional encoding (Su et al., RoFormer).<br>Caches cos/sin up to max_len; call update(seq_len, device, dtype) if longer. |
| ParamEncoder | ClassDef | 84-117 |  |
| ParamAwareEncoderLayer | ClassDef | 120-204 |  |
| Model | ClassDef | 207-252 |  |
| __init__ | FunctionDef | 37-50 |  |
| _build_cache | FunctionDef | 52-58 |  |
| forward | FunctionDef | 60-81 |  |
| __init__ | FunctionDef | 85-96 |  |
| forward | FunctionDef | 98-117 |  |
| __init__ | FunctionDef | 123-156 |  |
| forward | FunctionDef | 158-204 |  |
| __init__ | FunctionDef | 208-227 |  |
| encode | FunctionDef | 229-249 |  |
| forward | FunctionDef | 251-252 |  |

## tuanmartin-MeCoLog-8c446ac/preprocess/__main__.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| peak_working_set_mib | FunctionDef | 17-40 |  |
| arguments | FunctionDef | 43-52 |  |
| run | FunctionDef | 55-119 |  |
| main | FunctionDef | 122-127 |  |
| MemoryCounters | ClassDef | 23-30 |  |

## tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Line | ClassDef | 13-15 |  |
| Sequence | ClassDef | 19-22 |  |
| read_bgl | FunctionDef | 25-46 |  |
| sample_block_labels | FunctionDef | 49-79 | Stratified reservoir sampling keeps the requested number of IDs in RAM. |
| read_hdfs | FunctionDef | 82-104 |  |
| class_counts | FunctionDef | 107-108 |  |
| validate_split | FunctionDef | 111-118 |  |

## tuanmartin-MeCoLog-8c446ac/preprocess/embeddings.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| embed_templates | FunctionDef | 9-31 |  |

## tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| vocabulary_manifest | FunctionDef | 14-17 |  |
| build_arrays | FunctionDef | 20-45 |  |
| validate_arrays | FunctionDef | 48-80 |  |
| write_split | FunctionDef | 83-86 |  |

## tuanmartin-MeCoLog-8c446ac/preprocess/parameters.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Parameter | ClassDef | 21-24 |  |
| parameter_type | FunctionDef | 27-44 |  |
| normalize_number | FunctionDef | 47-51 |  |
| normalize_path | FunctionDef | 54-57 |  |
| extract_parameters | FunctionDef | 60-81 | Find explicit assignments and capture remaining Drain wildcard spans. |
| Vocabulary | ClassDef | 85-101 |  |
| character_value | FunctionDef | 104-105 |  |
| encode_parameters | FunctionDef | 108-121 |  |
| fit | FunctionDef | 90-101 |  |

## tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| Event | ClassDef | 32-36 |  |
| DrainAdapter | ClassDef | 39-99 |  |
| __init__ | FunctionDef | 40-46 |  |
| content | FunctionDef | 48-52 |  |
| tokens | FunctionDef | 54-65 |  |
| unique_lines | FunctionDef | 68-70 |  |
| fit | FunctionDef | 72-85 |  |
| transform | FunctionDef | 87-99 |  |
| mask_assignment | FunctionDef | 55-57 |  |
| mask_typed_token | FunctionDef | 59-61 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/acquire.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| acquire | FunctionDef | 86-145 |  |
| receive | FunctionDef | 105-115 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| available_ram_mib | FunctionDef | 19-31 |  |
| main | FunctionDef | 34-116 |  |
| MemoryStatus | ClassDef | 20-25 |  |
| clip | FunctionDef | 68-73 |  |
| apcl | FunctionDef | 75-80 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/controlled_diagnostics.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| pool | FunctionDef | 21-39 |  |
| encode | FunctionDef | 43-64 |  |
| difference | FunctionDef | 67-71 |  |
| embedding_delta | FunctionDef | 74-78 |  |
| changes | FunctionDef | 81-100 |  |
| aggregate | FunctionDef | 103-114 |  |
| main | FunctionDef | 117-240 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/diagnose.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| stats | FunctionDef | 27-28 |  |
| correlate | FunctionDef | 31-32 |  |
| main | FunctionDef | 35-146 |  |
| audit_features | FunctionDef | 149-208 |  |
| resize | FunctionDef | 86-89 |  |
| encode | FunctionDef | 91-101 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_evaluation.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| preflight | FunctionDef | 28-89 |  |
| read_pool | FunctionDef | 92-106 |  |
| main_metrics | FunctionDef | 109-114 |  |
| evaluate | FunctionDef | 117-240 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| python_value | FunctionDef | 22-35 |  |
| save_json | FunctionDef | 38-41 |  |
| save_csv | FunctionDef | 44-51 |  |
| fixture_test | FunctionDef | 54-98 |  |
| validate | FunctionDef | 101-150 |  |
| main | FunctionDef | 153-205 |  |
| save_with_preflight | FunctionDef | 181-188 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_development.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| read_json | FunctionDef | 41-42 |  |
| save | FunctionDef | 45-47 |  |
| digest | FunctionDef | 50-52 |  |
| require | FunctionDef | 55-57 |  |
| verified_inputs | FunctionDef | 60-71 |  |
| readonly_hashes | FunctionDef | 74-76 |  |
| source_sequences | FunctionDef | 79-131 |  |
| feature_stats | FunctionDef | 134-163 |  |
| features | FunctionDef | 166-244 |  |
| metrics | FunctionDef | 247-258 |  |
| evaluate | FunctionDef | 261-344 |  |
| sequence | FunctionDef | 125-127 |  |
| read_dev | FunctionDef | 281-300 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| sha | FunctionDef | 26-28 |  |
| main | FunctionDef | 31-107 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/meta_smoke.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| digest | FunctionDef | 29-31 |  |
| save | FunctionDef | 34-36 |  |
| entry | FunctionDef | 39-46 |  |
| main | FunctionDef | 49-171 |  |
| check_clip | FunctionDef | 90-93 |  |
| check_loss | FunctionDef | 95-100 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| seed_support | FunctionDef | 28-32 |  |
| anomaly_partition | FunctionDef | 35-38 |  |
| unit_mean | FunctionDef | 41-45 |  |
| score | FunctionDef | 48-54 |  |
| final_metadata | FunctionDef | 57-85 |  |
| matching_rows | FunctionDef | 88-91 |  |
| main | FunctionDef | 94-226 |  |
| lineage | FunctionDef | 58-65 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/prototype_experiments.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| diverse_groups | FunctionDef | 29-37 |  |
| anomaly_groups | FunctionDef | 40-53 |  |
| scores | FunctionDef | 56-62 |  |
| main | FunctionDef | 65-214 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/run.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ZipText | ClassDef | 25-37 |  |
| args_for | FunctionDef | 40-46 |  |
| preprocess | FunctionDef | 49-55 |  |
| inspect_bgl | FunctionDef | 58-69 |  |
| truth_from_archives | FunctionDef | 72-95 |  |
| validate_and_forward | FunctionDef | 98-202 |  |
| __init__ | FunctionDef | 26-31 |  |
| open | FunctionDef | 33-34 |  |
| __str__ | FunctionDef | 36-37 |  |

## tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| summary | FunctionDef | 24-31 |  |
| correlation | FunctionDef | 34-38 |  |
| score_stats | FunctionDef | 41-42 |  |
| write_csv | FunctionDef | 45-49 |  |
| encode_dev | FunctionDef | 53-74 |  |
| main | FunctionDef | 77-194 |  |

## tuanmartin-MeCoLog-8c446ac/tests/test_preprocess.py

| Symbol | Loại | Dòng | Docstring |
| --- | --- | --- | --- |
| ParameterTests | ClassDef | 27-56 |  |
| DatasetTests | ClassDef | 59-148 |  |
| SchemaAndModelTests | ClassDef | 151-235 |  |
| test_extraction | FunctionDef | 28-31 |  |
| test_types | FunctionDef | 33-38 |  |
| test_numeric_normalization | FunctionDef | 40-44 |  |
| test_path_normalization | FunctionDef | 46-47 |  |
| test_char_encoding_and_shared_vocabulary | FunctionDef | 49-56 |  |
| test_cli_exports_all_splits_with_fixture_embeddings | FunctionDef | 60-92 |  |
| test_bgl_windows_labels_and_split | FunctionDef | 94-105 |  |
| test_hdfs_grouping_ground_truth_and_cross_split_exclusion | FunctionDef | 107-126 |  |
| test_rejects_leakage | FunctionDef | 128-131 |  |
| test_drain_keeps_raw_ids_and_freezes_templates | FunctionDef | 133-148 |  |
| setUp | FunctionDef | 152-162 |  |
| test_npz_schema_and_original_loader_forward_apcl | FunctionDef | 164-197 |  |
| test_schema_rejects_bad_values | FunctionDef | 199-207 |  |
| test_original_padding_behavior | FunctionDef | 209-235 |  |
| seq | FunctionDef | 134-136 |  |
| encoded | FunctionDef | 214-217 |  |
| fixture_vectors | FunctionDef | 78-79 |  |
