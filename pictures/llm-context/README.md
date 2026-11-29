# Ảnh minh chứng LLM và Context Retrieval

| Hạng mục | Ảnh | Nội dung cần nhìn thấy |
|---|---|---|
| Truy xuất Single-Service | [01 · Single-Service](01-context-single.png) | Case-09, trace `6317b3cfd046f6a225b6bb599b74a608`, 3 sự kiện của `order`, completeness `UNKNOWN`. |
| Truy xuất Cross-Service | [02 · Cross-Service](02-context-cross.png) | Cùng trace, 5 sự kiện từ 3 service, thêm `user` 200 và `product` 503, completeness `PARTIAL`. |
| Gọi LLM thật | [03 · Gemini smoke](03-gemini-smoke.png) | Smoke 009 gọi Gemini cho cả hai chế độ, đều HTTP 200 và `PASS`. |
| JSON phân tích nguyên nhân | [04 · JSON](04-json-phan-tich.png) | Trích `parsed_output` của case-09 Cross-Service với service nghi ngờ, hai event ID và giới hạn của ngữ cảnh. |
| Kiểm tra Evidence | [05 · Evidence](05-kiem-tra-evidence.png) | Kiểm tra lại 20/20 đầu ra qua validator của project. 19/20 đầu ra có nhận định cần người đọc đối chiếu. |
| Benchmark 20 lượt | [06 · Ảnh terminal gốc](../success/ch%E1%BA%A1y%20v%C3%A0%20k%E1%BA%BFt%20qu%E1%BA%A3.png) | `valid_outputs: 20`, `failed_slots: 0`, `api_attempts: 25`, `retries_used: 5`. |
| So sánh Single/Cross | [07 · Biểu đồ](07-so-sanh-single-cross.png) | Tỷ lệ `ANALYZED` là 2/10 ở Single và 6/10 ở Cross. Độ chính xác RCA còn chờ chấm độc lập. |

Ảnh 06 là ảnh chụp lúc chạy. Sáu ảnh còn lại được tạo từ các tệp JSON đã lưu. Hai ảnh truy xuất, ảnh JSON RCA và ảnh Evidence cùng dùng case-09 để đối chiếu được event ID giữa các ảnh. Smoke 009 là lần xác nhận kết nối Gemini riêng.

## Chụp kết quả trực tiếp từ terminal

Mở PowerShell ở thư mục `thesis-log-anomaly`. Chạy từng nhóm lệnh và dùng `Win+Shift+S` chọn vùng có cả lệnh và kết quả. Các lệnh đọc lại artifact đã lưu. Kiểm tra Evidence chạy bằng validator trong project với 0 lượt gọi API.

Chạy lần lượt với `single` và `cross` để chụp hai bảng có cùng trace.

```powershell
$python = '.\.venv\Scripts\python.exe'
$mode = 'single' # Đổi thành 'cross' cho ảnh tiếp theo
$context = & $python -B -m tools.render_llm_evidence --show $mode | ConvertFrom-Json
$context | Format-List trace_id, mode, selected_service, services, event_count, completeness_status
$context.timeline | Format-Table timestamp, service_name, status_code, observation -AutoSize
```

Chạy và chụp từng kết quả còn lại theo thứ tự trong bảng.

```powershell
& $python -B -m tools.render_llm_evidence --show gemini
& $python -B -m tools.render_llm_evidence --show analysis
& $python -B -m tools.render_llm_evidence --show evidence
& $python -B -m tools.render_llm_evidence --show benchmark
& $python -B -m tools.render_llm_evidence --show comparison
```

## Tạo lại sáu ảnh PNG

Dùng Python có Pillow để vẽ ảnh. Nếu Pillow đã có trong `.venv`, chạy lệnh sau từ `thesis-log-anomaly`.

```powershell
.\.venv\Scripts\python.exe -B -m tools.render_llm_evidence --render
```

Nếu Pillow nằm ở một bản Python riêng, chạy lệnh `--render` bằng bản đó và thêm `--project-python '.\.venv\Scripts\python.exe'` để phần kiểm tra Evidence dùng đúng thư viện của project. Ảnh được lưu vào `pictures/llm-context/`.

Sau khi có bảng review độc lập, tính chỉ số RCA theo protocol trước khi vẽ biểu đồ độ chính xác. [Protocol chấm điểm](../../thesis-log-anomaly/docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md)
