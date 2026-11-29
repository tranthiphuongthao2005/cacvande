# Incident Dashboard 10.2

[Luồng tự động Rule-based/Hybrid → n8n → Gemini → Incident và đánh giá 5 ca lab](AUTOMATIC_PIPELINE_EVALUATION.md) đã được kiểm chứng live. Dashboard hiện có đọc thêm incident tự động qua read projection.

[Kết quả Gemini thật, hướng dẫn tái lập và bộ ảnh báo cáo mới](INCIDENT_GEMINI_RESULTS.md) cập nhật đợt tích hợp ngày 29/11/2026. Các bước và ảnh mock bên dưới ghi lại đợt kiểm chứng dashboard ban đầu.

Dashboard chạy trong incident adapter tại http://127.0.0.1:8017/dashboard. Bản local đã được triển khai ngày 29/11/2026. Giao diện đọc kết quả SQLite qua API, gồm danh sách, bộ lọc, phân trang, báo cáo phân tích, cảnh báo, replay và timeline bằng chứng.

## Phần 1 — Khởi động

Mở PowerShell ở thư mục `thesis-log-anomaly`. Các tệp `.env.elk`, `.env.context`, `.env.n8n` cần có từ các bước thiết lập ELK, Context và n8n trước đó.

```powershell
.\.venv\Scripts\python.exe -B tools/init_incident_dashboard.py
docker compose --env-file .env.elk --env-file .env.context --env-file .env.n8n -f compose.yaml -f compose.logging.yaml -f compose.context.yaml -f compose.llm.yaml -f compose.n8n.yaml -f compose.incident-dashboard.yaml up -d --build --no-deps llm-service incident-adapter
Invoke-RestMethod http://127.0.0.1:8017/health
Invoke-RestMethod http://127.0.0.1:8016/ready
```

Lệnh trên dành cho stack nền đang chạy. Nếu vừa khởi động Docker, bỏ `--no-deps` để Compose khởi động các dependency cần thiết và thêm `n8n` vào danh sách service. Overlay `compose.incident-dashboard.yaml` chọn LLM mock phục vụ demo. Kết quả readiness cần hiện provider `mock`.

Mở địa chỉ dashboard bằng trình duyệt. Mở tệp local `.env.n8n`, lấy giá trị `DASHBOARD_PASSWORD` và nhập vào ô mật khẩu. Script khởi tạo giữ mật khẩu đã cấu hình khi chạy lại. Tệp này được Git bỏ qua. Phiên đọc hết hạn sau 8 giờ hoặc khi adapter khởi động lại.

## Phần 2 — Danh sách và bộ lọc

Danh sách hiển thị incident đã có kết quả trong 7 ngày gần nhất. Mỗi dòng có thời điểm, trace ID, incident ID, service có quan sát, chế độ phân tích, trạng thái và completeness. Incident đang xử lý chưa có kết quả sẽ xuất hiện sau khi workflow kết thúc.

Nhập trace ID hoặc chọn trạng thái, chế độ, service và khoảng thời gian rồi bấm **Lọc sự cố**. Khoảng thời gian được nhập theo giờ máy, chuyển sang thời gian có múi giờ khi gửi API. Thời điểm hiển thị dùng Asia/Saigon. Bấm **Xóa bộ lọc** để trở lại toàn bộ danh sách. Mỗi trang hiển thị 10 incident.

Ví dụ với bộ dữ liệu demo đã chạy, nhập trace `4431b3c2dd2dec8896bf90a96425f0db`, chọn Cross-service, rồi bấm lọc. Kết quả là incident `d78436dd75ca42b8bfb7ae6a3deace1d`.

## Phần 3 — Xem báo cáo và bằng chứng

Bấm **Chi tiết** để mở incident. Kiểm tra lần lượt trạng thái phân tích, completeness, provider/model, thời gian xử lý, replay, trạng thái thông báo và yêu cầu review. Tiếp theo đọc giả thuyết nguyên nhân, giới hạn, đề xuất kiểm tra và validation warnings.

Trong **Sự kiện bằng chứng**, bấm một event ID. Trang cuộn đến dòng tương ứng trong timeline và tô vàng dòng đó. Liên kết chứa cả incident ID và event ID, có thể mở lại hoặc tải lại trang. Timeline xếp tăng dần theo timestamp, cùng timestamp thì theo event ID.

Snapshot được lưu từ context đã kiểm tra và chuẩn hóa tại lần lấy context trước khi gọi LLM. Bộ snapshot này có thể bao gồm thêm sự kiện so với tập đầu vào cuối cùng do giới hạn ngân sách của LLM service. Các liên kết bằng chứng lấy từ báo cáo đã lưu. Incident tạo trước bản dashboard chỉ có các quan sát trong báo cáo và được gắn thông báo chưa có snapshot.

Với trace cascade, timeline có User `request_completed` 200, Product `request_completed` 503, hai sự kiện lỗi dependency của Order và Order `request_completed` 502. Thời điểm log là 08:33:56 ngày 29/11/2026. Thời điểm tạo báo cáo phân tích là khoảng 10:44 cùng ngày.

## Phần 4 — Kiểm chứng và tạo dữ liệu demo

Hai trace dưới đây đã có trong Elasticsearch local khi triển khai. Nếu index đã hết hạn, chạy lại scenario bằng runner theo tài liệu ELK và thay trace ID bằng giá trị mới. Mỗi lần chạy verifier tạo bốn incident mới qua webhook n8n, rồi replay từng yêu cầu cùng key. Chọn tên output mới cho mỗi đợt.

```powershell
.\.venv\Scripts\python.exe -B tools/verify_incident_dashboard.py --trace-id 4431b3c2dd2dec8896bf90a96425f0db --trace-id 732cd470d05ff188c15ef9c802030d31 --output experiments/incident_dashboard_verification_002.json
.\.venv\Scripts\python.exe -B -m pytest -q tests/test_incident_workflow.py tests/test_incident_dashboard.py
```

Artifact đợt đầu nằm tại `experiments/incident_dashboard_verification.json`. Đợt này có bốn incident mới, gồm cascade và timeout, mỗi trace có single-service Order và cross-service. Cả bốn có `INSUFFICIENT_EVIDENCE`, cross-service có `PARTIAL`, single-service có `UNKNOWN`. Mỗi incident ghi một replay, snapshot bao phủ các event ID của báo cáo, và kết quả replay dùng lại incident ID cùng báo cáo. Các ca unit/API kiểm tra truy cập trái quyền, lọc, phân trang, thời hạn lưu, dữ liệu cũ và snapshot/replay qua lần mở lại ứng dụng. Sau khi recreate adapter, kiểm tra trình duyệt xác nhận vẫn có năm incident gồm một bản ghi cũ và bốn bản ghi mới. Liên kết event Product 503 mở lại đúng snapshot và replay count vẫn bằng một. Console ở lần kiểm tra cuối không ghi lỗi JavaScript.

`COMPLETED` biểu thị phân tích đã kết thúc theo contract. `INSUFFICIENT_EVIDENCE` biểu thị báo cáo thiếu bằng chứng để kết luận. `FACTS_CHECKED_HYPOTHESES_UNVERIFIED` cần được đọc cùng cảnh báo yêu cầu con người review giả thuyết. Số lượt replay chỉ phản ánh các lượt được ghi nhận từ khi triển khai dashboard. Lịch sử replay trước đó chưa được lưu.

## Phần 5 — Ảnh và chú thích báo cáo

Các ảnh ở `../../pictures/incident-dashboard/` tính từ tài liệu này. Chụp trực tiếp giao diện local, dùng các báo cáo mock mới và dữ liệu log thật của lab ngày 29/11/2026.

| Tệp | Nội dung | Chú thích có thể dùng |
|---|---|---|
| `01-overview.jpg` | Danh sách và các bộ lọc | Giao diện quản lý kết quả phân tích sự cố của ba microservice, gồm chế độ phân tích, trạng thái và độ đầy đủ dữ liệu. |
| `02-filter-cascade.jpg` | Lọc đúng trace cascade và chế độ cross-service | Tra cứu báo cáo theo trace ID và phạm vi phân tích cross-service. |
| `03-cascade-detail.jpg` | Chi tiết, cảnh báo, snapshot và replay | Báo cáo mock cho trace cascade có trạng thái thiếu bằng chứng, completeness PARTIAL và một lượt replay dùng lại incident. |
| `04-evidence-timeline.jpg` | Event Product 503 được chọn trong timeline | Đối chiếu bằng chứng theo event ID trong chuỗi User 200, Product 503 và Order 502 trên cùng trace. |

Đoạn mô tả cho báo cáo khóa luận có thể viết như sau.

> Incident Dashboard cung cấp giao diện tra cứu kết quả phân tích sự cố đã lưu trong SQLite. Người dùng lọc theo trace ID, thời gian, service, trạng thái và chế độ phân tích, sau đó xem báo cáo cùng các cảnh báo kiểm chứng. Các incident mới lưu snapshot context để truy vết từ event ID trong báo cáo đến sự kiện cụ thể trong timeline. Trong đợt kiểm chứng ngày 29/11/2026, bốn báo cáo được tạo qua n8n với provider mock từ hai trace cascade và timeout. Mỗi yêu cầu được replay một lần và tái sử dụng cùng incident ID. Trace cascade thể hiện User trả 200, Product trả 503 và Order trả 502. Các báo cáo được gắn trạng thái thiếu bằng chứng và yêu cầu con người review.

Số liệu đợt demo phục vụ kiểm chứng giao diện, lưu trữ và liên kết bằng chứng. Đánh giá chất lượng RCA của Gemini cần dựa trên tập thực nghiệm và protocol riêng.

## Phần 6 — API và phạm vi vận hành

`GET /incidents` nhận `trace_id`, `status`, `mode`, `service`, `since`, `until`, `page`, `page_size`. Thời gian API cần có múi giờ. `GET /dashboard/incidents/{identity}` trả báo cáo, snapshot và metadata replay. Hai endpoint đọc chấp nhận phiên dashboard hoặc Bearer token workflow. Endpoint `GET /incidents/{identity}` hiện có tiếp tục dùng Bearer token. Quyền đăng nhập dashboard chỉ dùng cho đọc dữ liệu. `/trigger` tiếp tục yêu cầu Bearer token workflow.

Dashboard được bind vào loopback 127.0.0.1 cổng 8017. Cookie có HttpOnly và SameSite Strict, hết hạn sau 8 giờ. Mật khẩu đọc được cấu hình riêng qua biến môi trường. Phạm vi hiện tại là lab local, một instance adapter, thời hạn dữ liệu 7 ngày. Snapshot và replay metadata được dọn cùng ledger khi có claim mới. Pending claim sau lần xử lý gián đoạn vẫn theo cơ chế hiện có của workflow.
