# Hướng dẫn chụp màn hình phục vụ báo cáo

Các lệnh bên dưới dành cho người dùng thao tác sau khi tự cho phép. Nhiệm vụ tạo tài nguyên **không chạy các lệnh start, collection, fault hay API**. Ưu tiên mở artifact đã lưu; URL chỉ dùng khi stack đang chạy và người dùng quyết định truy cập. Không bấm Execute workflow, Send POST nghiệp vụ, Activate fault, start Docker hoặc nút gọi Gemini để chụp lại.

Thư mục chạy lệnh PowerShell là workspace root. Đường dẫn tuyệt đối dùng trong phần mở file để tránh nhầm project. Các command artifact là chỉ đọc. Ảnh chụp không có trong workspace phải chụp thật; không dùng sơ đồ dựng thay screenshot.

## Ảnh đã lưu có thể dùng ngay

| Mã | Tên hình | File trong bộ tài nguyên | Nguồn gốc |
| --- | --- | --- | --- |
| S09 | Monitoring Dashboard ELK | screenshots/S09_monitoring_dashboard.png | pictures/monitoring dashboard.png |
| S10 | Trace cascade trên Kibana | screenshots/S10_monitoring-03-trace-discover.png | pictures/monitoring-03-trace-discover.png |
| S13 | Workflow Detection Gemini Published | screenshots/S13_01-n8n-detection-gemini.jpg | pictures/automatic-pipeline/01-n8n-detection-gemini.jpg |
| S14 | Bốn incident tự động | screenshots/S14_02-automatic-incidents.jpg | pictures/automatic-pipeline/02-automatic-incidents.jpg |
| S15 | Gemini phân tích database fault | screenshots/S15_03-database-analysis.jpg | pictures/automatic-pipeline/03-database-analysis.jpg |
| S16 | Evidence database fault | screenshots/S16_04-database-evidence.jpg | pictures/automatic-pipeline/04-database-evidence.jpg |
| S17 | Timeout cần review | screenshots/S17_05-timeout-review-required.jpg | pictures/automatic-pipeline/05-timeout-review-required.jpg |
| S18 | Single/Cross scenario Gemini | screenshots/S18_02-cascade-single-cross.jpg | pictures/incident-gemini/02-cascade-single-cross.jpg |
| S19 | Nhận định cascade scenario | screenshots/S19_03-cascade-gemini-analysis.jpg | pictures/incident-gemini/03-cascade-gemini-analysis.jpg |
| S20 | Evidence cascade scenario | screenshots/S20_04-cascade-evidence.jpg | pictures/incident-gemini/04-cascade-evidence.jpg |
| S21 | Single-service insufficient evidence | screenshots/S21_05-single-missing-evidence.jpg | pictures/incident-gemini/05-single-missing-evidence.jpg |
| S22 | Normal không gán root cause | screenshots/S22_06-normal-no-cause.jpg | pictures/incident-gemini/06-normal-no-cause.jpg |
| S23 | Output không qua validation | screenshots/S23_07-timeout-validation-failed.jpg | pictures/incident-gemini/07-timeout-validation-failed.jpg |

## S01. Cấu trúc hai project

- **Mục đích:** Cấu trúc mã nguồn hệ thống MeCoLog kế thừa và Microservices mở rộng.
- **Chương/mục:** Chương 3,3.1.
- **Công cụ:** VS Code.
- **File/URL:** `D:\Year 4\CVĐHĐ-CNTT\cacvande`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
code --reuse-window "D:\Year 4\CVĐHĐ-CNTT\cacvande"
```

**Các bước:** Mở Explorer; mở hai thư mục dự án; thu gọn data/weights để thấy module.

**Nội dung cần xuất hiện:** MeCoLog gốc, preprocess, real_smoke_cpu, app, services, docs, experiments.

**Caption:** Cấu trúc mã nguồn hệ thống MeCoLog kế thừa và Microservices mở rộng.

**Tên ảnh:** `S01_workspace_structure.png`.

**Điều kiện:** VS Code có sẵn; không mở .env.

**Cần che:** Che tên người dùng/path cá nhân nếu cần; không mở secret.

## S02. Encoder GKI/Ro PE

- **Mục đích:** Cài đặt GKI và Ro PE trong Encoder MeCoLog kế thừa.
- **Chương/mục:** Chương 3,3.3.
- **Công cụ:** VS Code.
- **File/URL:** `tuanmartin-MeCoLog-8c446ac/model.py`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
code --reuse-window --goto "D:\Year 4\CVĐHĐ-CNTT\cacvande\tuanmartin-MeCoLog-8c446acmodel.py:177"
```

**Các bước:** Mở ParamAwareEncoderLayer.forward và Model.encode; dùng line numbers.

**Nội dung cần xuất hiện:** GKI trước Ro PE; attention; CLS; không có padding mask được truyền.

**Caption:** Cài đặt GKI và Ro PE trong Encoder MeCoLog kế thừa.

**Tên ảnh:** `S02_encoder_code.png`.

**Điều kiện:** Không sửa file; chọn đoạn theo source_symbols.json.

**Cần che:** Không hiện terminal env.

## S03. Thuật toán LA-MP

- **Mục đích:** Cài đặt phân nhóm Anomaly support và chấm điểm LA-MP.
- **Chương/mục:** Chương 4,4.2.
- **Công cụ:** VS Code.
- **File/URL:** `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
code --reuse-window --goto "D:\Year 4\CVĐHĐ-CNTT\cacvande\tuanmartin-MeCoLog-8c446ac\real_smoke_cpupre_final_audit.py:32"
```

**Các bước:** Mở anomaly_partition/unit_mean/score; giữ source read-only.

**Nội dung cần xuất hiện:** BOUNDARY 4, MIN_CLUSTER 2, maxcosine; query không route theo length.

**Caption:** Cài đặt phân nhóm Anomaly support và chấm điểm LA-MP.

**Tên ảnh:** `S03_lamp_code.png`.

**Điều kiện:** Không chạy runner hoặc mở lại final evaluation.

**Cần che:** Không cần hiện IDs/hash đầy đủ.

## S04. Kết quả HDFS đã lưu

- **Mục đích:** Kết quả so sánh Single-Prototype và LA-MP từ artifact final recovery đã lưu.
- **Chương/mục:** Chương 8,8.1.
- **Công cụ:** Terminal.
- **File/URL:** `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Import-Csv -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\tuanmartin-MeCoLog-8c446ac\real_smoke_cpufinal_recovery_seed123/final_runs.csv" | Select-Object seed,method,binary_f1,roc_auc,fpr | Format-Table -AutoSize
```

**Các bước:** Chỉ đọc CSV; có thể thêmGet-Contentthesis_results/RESULTS_TABLES.md.

**Nội dung cần xuất hiện:** Tên file, recovery,20 seed, hai phương pháp vàFPR.

**Caption:** Kết quả so sánh Single-Prototype và LA-MP từ artifact final recovery đã lưu.

**Tên ảnh:** `S04_saved_final_metrics.png`.

**Điều kiện:** Có artifact; không rerun final.

**Cần che:** Che thông tin cá nhân trong prompt terminal.

## S05. Container và trạng thái dịch vụ

- **Mục đích:** Các container của môi trường lab tại thời điểm quan sát.
- **Chương/mục:** Chương 6,6.1.
- **Công cụ:** Docker Desktop.
- **File/URL:** `Containers hiện có`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
docker ps --format "table {{.Names}}	{{.Status}}	{{.Ports}}"
```

**Các bước:** Chỉ khiDocker đã chạy: mởContainers; không bấm Start; nếu đã dừng thì dùng ảnh/tài liệu lịch sử nếu có.

**Nội dung cần xuất hiện:** Service/DB/ELK/n 8 n vàstatus tại thời điểm chụp.

**Caption:** Các container của môi trường lab tại thời điểm quan sát.

**Tên ảnh:** `S05_docker_containers.png`.

**Điều kiện:** Docker daemon đang hoạt động do người dùng; không khởi động trong nhiệm vụ này.

**Cần che:** Không mở Environment/Inspect cópassword/token.

## S06. API nghiệp vụ ở Postman

- **Mục đích:** Minh chứng API Order và trace ID của một request đã lưu.
- **Chương/mục:** Chương 6,6.2.
- **Công cụ:** Postman.
- **File/URL:** `http://127.0.0.1:8013/docs`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Get-Content -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\thesis-log-anomalydocs/VERIFICATION.md" -Encoding utf8
```

**Các bước:** Mở collection/request đã có; ưu tiên history response đã lưu; không Send POST mới.

**Nội dung cần xuất hiện:** HTTP 201 Order, x-trace-id, requestschema vàresponse đã thực thi.

**Caption:** Minh chứng API Order và trace ID của một request đã lưu.

**Tên ảnh:** `S06_postman_order_history.png`.

**Điều kiện:** Có Postman history hoặc session sẵn; chưa có export Postman trong workspace thì ghi thiếu.

**Cần che:** CheAuthorization, cookie, email/UUIDcá nhân; chỉ hiện dữ liệu lab.

## S07. Hybrid fallback

- **Mục đích:** Các quyết định Hybrid AUTO fallback Rule-based trong đợt live local đã lưu.
- **Chương/mục:** Chương 6,6.3.
- **Công cụ:** Terminal.
- **File/URL:** `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
$r = Get-Content -Raw -Encoding utf8 -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\thesis-log-anomaly\experimentspipeline_evaluation_001/summary.json" | ConvertFrom-Json
$r.cases | Select-Object scenario,executed_mode,fallback_reason,detection_matches | Format-Table
```

**Các bước:** Đọc artifact summary; không gọi API detect để tạo ảnh mới.

**Nội dung cần xuất hiện:** AUTO/RULE_BASED, DOMAIN_NOT_VALIDATED,5 case.

**Caption:** Các quyết định Hybrid AUTO fallback Rule-based trong đợt live local đã lưu.

**Tên ảnh:** `S07_hybrid_fallback.png`.

**Điều kiện:** Có summary.json.

**Cần che:** Che path cá nhân.

## S08. Elasticsearch mapping và số log

- **Mục đích:** Kết quả kiểm chứng Elasticsearch trên snapshot log đã lưu.
- **Chương/mục:** Chương 6,6.4.
- **Công cụ:** Terminal / Elasticsearch.
- **File/URL:** `thesis-log-anomaly/experiments/elk_verification.json`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Get-Content -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\thesis-log-anomaly\experimentselk_verification.json" -Encoding utf8
```

**Các bước:** Đọc artifact service_counts vàstatus; nếu dùngKibanaDevTools thì chỉGETđã cho phép và không hiện credentials.

**Nội dung cần xuất hiện:** service_counts 178/49/43 trong snapshot đã lưu, không dùng làm số live mới.

**Caption:** Kết quả kiểm chứng Elasticsearch trên snapshot log đã lưu.

**Tên ảnh:** `S08_elasticsearch_saved_verification.png`.

**Điều kiện:** Artifact có sẵn; không cần daemon.

**Cần che:** Không hiện API key, password, Authorization.

## S09. Monitoring Dashboard ELK

- **Mục đích:** Dashboard monitoring đã lưu; lưu ý cửa sổ thời gian trong ảnh.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/monitoring dashboard.png; http://127.0.0.1:5601`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S09_monitoring_dashboard.png"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Dashboard monitoring đã lưu; lưu ý cửa sổ thời gian trong ảnh.

**Tên ảnh:** `S09_monitoring_dashboard.png`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S10. Trace cascade trên Kibana

- **Mục đích:** Log cùng trace: User 200, Product 503, Order 502; thứ tự hiển thị giảm dần theo thời gian.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/monitoring-03-trace-discover.png; http://127.0.0.1:5601/app/discover`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S10_monitoring-03-trace-discover.png"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Log cùng trace: User 200, Product 503, Order 502; thứ tự hiển thị giảm dần theo thời gian.

**Tên ảnh:** `S10_monitoring-03-trace-discover.png`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S11. Monitoring/Context package integrity

- **Mục đích:** Đối chiếu Context Package và trạng thái workflow của bốn sự cố.
- **Chương/mục:** Chương 6,6.5.
- **Công cụ:** Terminal.
- **File/URL:** `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
$r = Get-Content -Raw -Encoding utf8 -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\thesis-log-anomaly\experimentspipeline_evaluation_001/summary.json" | ConvertFrom-Json
$r.cases | Select-Object scenario,context_reconciliation,workflow_state,analysis_status | Format-Table
```

**Các bước:** Chỉ đọc package summary; đối chiếu report và source mapping nếu cần.

**Nội dung cần xuất hiện:** MATCHED, COMPLETED, ANALYZED/INSUFFICIENT.

**Caption:** Đối chiếu Context Package và trạng thái workflow của bốn sự cố.

**Tên ảnh:** `S11_context_reconciliation.png`.

**Điều kiện:** Có snapshot; không dump whole results cónội bộ.

**Cần che:** Che namespace/token nếu xuất hiệnởviewkhác.

## S12. 20 slot LLM development

- **Mục đích:** Kết quả thực thi 20 slot development Single-service/Cross-service đã lưu.
- **Chương/mục:** Chương 8,8.3.
- **Công cụ:** Terminal.
- **File/URL:** `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Get-Content -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\thesis-log-anomaly\experimentsbenchmark_7a8r_v4_development_timeout_retry_run_001/summary.json" -Encoding utf8
```

**Các bước:** Đọcsummary; kèmT 24/C19; không nhấn chạy lạiGemini.

**Nội dung cần xuất hiện:** 20/20 valid,25 attempts,5 retries, DEVELOPMENT_NOT_BLINDscope.

**Caption:** Kết quả thực thi 20 slot development Single-service/Cross-service đã lưu.

**Tên ảnh:** `S12_llm_20_slots.png`.

**Điều kiện:** Có artifact; không cần API key.

**Cần che:** Không mởauthorizationapprovedvà.env.

## S13. Workflow Detection Gemini Published

- **Mục đích:** Workflow tự động đã Published trong artifact ảnh; file export source vẫn active=false.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/automatic-pipeline/01-n8n-detection-gemini.jpg; http://127.0.0.1:5678/workflow/qjstbaEH3LJxNU1d`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S13_01-n8n-detection-gemini.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Workflow tự động đã Published trong artifact ảnh; file export source vẫn active=false.

**Tên ảnh:** `S13_01-n8n-detection-gemini.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S14. Bốn incident tự động

- **Mục đích:** Dashboard Gemini có bốn incident tự động; đây là campaign local pipeline.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/automatic-pipeline/02-automatic-incidents.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S14_02-automatic-incidents.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Dashboard Gemini có bốn incident tự động; đây là campaign local pipeline.

**Tên ảnh:** `S14_02-automatic-incidents.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S15. Gemini phân tích database fault

- **Mục đích:** Báo cáo database có cause dự kiến Order, warnings và giới hạn completeness.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/automatic-pipeline/03-database-analysis.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S15_03-database-analysis.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Báo cáo database có cause dự kiến Order, warnings và giới hạn completeness.

**Tên ảnh:** `S15_03-database-analysis.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S16. Evidence database fault

- **Mục đích:** Timeline có database_connection_failed và Order 503; không chứng minh DB thật dừng.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/automatic-pipeline/04-database-evidence.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S16_04-database-evidence.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Timeline có database_connection_failed và Order 503; không chứng minh DB thật dừng.

**Tên ảnh:** `S16_04-database-evidence.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S17. Timeout cần review

- **Mục đích:** Ca timeout model chọn Order trong khi fault gây chậm ở Product; cần review root service.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/automatic-pipeline/05-timeout-review-required.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S17_05-timeout-review-required.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Ca timeout model chọn Order trong khi fault gây chậm ở Product; cần review root service.

**Tên ảnh:** `S17_05-timeout-review-required.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S18. Single/Cross scenario Gemini

- **Mục đích:** Ảnh scenario Gemini khác campaign automatic pipeline; Single thiếu evidence, Cross có phân tích.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/incident-gemini/02-cascade-single-cross.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S18_02-cascade-single-cross.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Ảnh scenario Gemini khác campaign automatic pipeline; Single thiếu evidence, Cross có phân tích.

**Tên ảnh:** `S18_02-cascade-single-cross.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S19. Nhận định cascade scenario

- **Mục đích:** Nhận định Product liên quan Order; không dùng status để khẳng định causal accuracy.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/incident-gemini/03-cascade-gemini-analysis.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S19_03-cascade-gemini-analysis.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Nhận định Product liên quan Order; không dùng status để khẳng định causal accuracy.

**Tên ảnh:** `S19_03-cascade-gemini-analysis.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S20. Evidence cascade scenario

- **Mục đích:** Product 503 và Orderdependency 502 cùng trace trong ảnh đã lưu.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/incident-gemini/04-cascade-evidence.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S20_04-cascade-evidence.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Product 503 và Orderdependency 502 cùng trace trong ảnh đã lưu.

**Tên ảnh:** `S20_04-cascade-evidence.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S21. Single-service insufficient evidence

- **Mục đích:** Ảnh cho thấy model từ chối kết luận khi scope hạn chế.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/incident-gemini/05-single-missing-evidence.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S21_05-single-missing-evidence.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Ảnh cho thấy model từ chối kết luận khi scope hạn chế.

**Tên ảnh:** `S21_05-single-missing-evidence.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S22. Normal không gán root cause

- **Mục đích:** Scenario Normal có suspectedcause null trong ảnh lịch sử.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/incident-gemini/06-normal-no-cause.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S22_06-normal-no-cause.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Scenario Normal có suspectedcause null trong ảnh lịch sử.

**Tên ảnh:** `S22_06-normal-no-cause.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S23. Output không qua validation

- **Mục đích:** Giữ VALIDATION_FAILED như bằng chứng lỗi, không che giấu để chọn kết quả thuận lợi.
- **Chương/mục:** Chương 6 hoặc 8 (theo caption).
- **Công cụ:** Image viewer / Browser.
- **File/URL:** `pictures/incident-gemini/07-timeout-validation-failed.jpg; http://127.0.0.1:8017/dashboard`.
- **Trạng thái:** `SAVED_AVAILABLE`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Invoke-Item -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets\screenshots\S23_07-timeout-validation-failed.jpg"
```

**Các bước:** Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProvider Gemini; đợt automatic dùng 29/11/2026 từ 18:00 Asia/Saigon. Không triggeranalyze/workflow.

**Nội dung cần xuất hiện:** Nội dung đúng case/provider/timeframe; evidence IDs/status/warnings đọc được.

**Caption:** Giữ VALIDATION_FAILED như bằng chứng lỗi, không che giấu để chọn kết quả thuận lợi.

**Tên ảnh:** `S23_07-timeout-validation-failed.jpg`.

**Điều kiện:** Ảnh sẵn có; chỉ cầnchụp lại khi muốn bố cục khác; URLlivecầnstackđang chạy.

**Cần che:** Không mởcredentials/auth/loginsettings; che API keys/token/password nếu có.

## S24. RCA review và nhãn

- **Mục đích:** Trạng thái chưa đủ điều kiện khóa formal benchmark LLM.
- **Chương/mục:** Chương 7,7.3.
- **Công cụ:** VS Code / Terminal.
- **File/URL:** `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Get-Content -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\thesis-log-anomaly\experimentsbenchmark_7a8/benchmark_lock_readiness.json" -Encoding utf8
```

**Các bước:** Hiển thịformal_split_statusvàcounts; không sửareference labels/protocol.

**Nội dung cần xuất hiện:** BLOCKED_PROTOCOL_MISMATCH, verified_ground_truth 0.

**Caption:** Trạng thái chưa đủ điều kiện khóa formal benchmark LLM.

**Tên ảnh:** `S24_benchmark_readiness.png`.

**Điều kiện:** Có artifact.

**Cần che:** Không hiệnapprovalid/token.

## S25. Kiểm tra toàn vẹn tài nguyên

- **Mục đích:** Kết quả kiểm tra tài nguyên và các sai lệch checksum lịch sử được giữ nguyên.
- **Chương/mục:** Chương 7,7.5/phụlục.
- **Công cụ:** Terminal.
- **File/URL:** `report_assets/evidence/asset_verification.json`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
Get-Content -LiteralPath "D:\Year 4\CVĐHĐ-CNTT\cacvande\report_assets/evidence/asset_verification.json" -Encoding utf8
```

**Các bước:** Sau khi tạo xong, chỉ đọcverification; táchasset PASSkhỏihistorical FAIL.

**Nội dung cần xuất hiện:** Asset manifest, source unchanged, metric mismatch 0, integrity 16 mismatchrefs.

**Caption:** Kết quả kiểm tra tài nguyên và các sai lệch checksum lịch sử được giữ nguyên.

**Tên ảnh:** `S25_integrity.png`.

**Điều kiện:** Đã chạy verify_assets.py của bộtài nguyên.

**Cần che:** Không mở.env.

## S26. GitHub và lịch sử đóng góp

- **Mục đích:** Lịch sử phát triển và quản lý phiên bản của dự án.
- **Chương/mục:** Chương 6,6.8/phụlục.
- **Công cụ:** GitHub / VS Code SCM.
- **File/URL:** `URL remote chưa được xác minh để công bố`.
- **Trạng thái:** `MANUAL_REQUIRED`.

**Lệnh PowerShell chính xác (người dùng tự thao tác):**

```powershell
git --no-optional-locks log -5 --oneline
```

**Các bước:** Mở repository GitHub đúng remote chỉ khi userđã đăng nhập; dùng history commits; không commit/push; không tự đưa URL đoán.

**Nội dung cần xuất hiện:** Repository, branch/commit, date, files liên quan; táchworkingtreechưacommit.

**Caption:** Lịch sử phát triển và quản lý phiên bản của dự án.

**Tên ảnh:** `S26_github_history.png`.

**Điều kiện:** Cần quyềnreadrepositoryvàURLđúng.

**Cần che:** Chepersonalaccount, privateorganization, tokenin URL.

## Ảnh cần chụp thủ công

- S01 — Cấu trúc hai project: `S01_workspace_structure.png`.
- S02 — Encoder GKI/Ro PE: `S02_encoder_code.png`.
- S03 — Thuật toán LA-MP: `S03_lamp_code.png`.
- S04 — Kết quả HDFS đã lưu: `S04_saved_final_metrics.png`.
- S05 — Container và trạng thái dịch vụ: `S05_docker_containers.png`.
- S06 — API nghiệp vụ ở Postman: `S06_postman_order_history.png`.
- S07 — Hybrid fallback: `S07_hybrid_fallback.png`.
- S08 — Elasticsearch mapping và số log: `S08_elasticsearch_saved_verification.png`.
- S11 — Monitoring/Context package integrity: `S11_context_reconciliation.png`.
- S12 — 20 slot LLM development: `S12_llm_20_slots.png`.
- S24 — RCA review và nhãn: `S24_benchmark_readiness.png`.
- S25 — Kiểm tra toàn vẹn tài nguyên: `S25_integrity.png`.
- S26 — GitHub và lịch sử đóng góp: `S26_github_history.png`.

Không có ảnh bắt buộc chứng minh Open AI live, formal RCA accuracy hoặc full Stage 9.7 live vì các bằng chứng đó chưa có. Chụp giao diện không được dùng thay phép đánh giá.
