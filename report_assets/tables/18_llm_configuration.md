# T18. Cấu hình LLM theo từng nhánh

Chương 6; label `tab:llm-configuration`.

| Hạng mục | Cấu hình | Nguồn |
| --- | --- | --- |
| Provider adapters | mock / openai / gemini | thesis-log-anomaly/app/llm_provider.py |
| Gemini model | gemini-3.1-flash-lite | thesis-log-anomaly/app/llm_provider.py |
| Prompt/config hiện tại | rca-evidence-v4 / rca-v1 | thesis-log-anomaly/app/llm_analysis.py |
| Output schema | ModelAnalysis strict; unknown fields forbidden | thesis-log-anomaly/app/llm_analysis.py |
| Single/Cross development | 1200 output tokens; timeout60; 20 slots/25 attempts/5 retries | thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md |
| Package adapter pipeline | 2400 output tokens; timeout 40000 ms; input budget 16000 bytes | thesis-log-anomaly/app/gemini_package_api.py; thesis-log-anomaly/app/workflow_gemini.py |
| Generation config | candidate_count=1; thinking MINIMAL; auto function calling disabled | thesis-log-anomaly/app/llm_provider.py |
| Temperature | NOT_EXPLICITLY_SET trong provider code | thesis-log-anomaly/app/llm_provider.py |
| Estimated cost | None; NOT_AVAILABLE | thesis-log-anomaly/app/llm_analysis.py |
| OpenAI live | NOT_TESTED_LIVE; SDK fixture có tài liệu | thesis-log-anomaly/docs/LLM_VERIFICATION.md |



Nguồn: thesis-log-anomaly/app/llm_provider.py; thesis-log-anomaly/app/gemini_package_api.py; thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md
