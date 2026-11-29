# Monitoring Dashboard 10.1

Dashboard Kibana theo dõi ba service User, Product, Order trên index `thesis-logs-*`. File [monitoring-dashboard.ndjson](../logging/monitoring-dashboard.ndjson) chứa dashboard và bốn biểu đồ để import lại.

## Phần 1 — Khởi động và kiểm tra dữ liệu

Chạy trong thư mục `thesis-log-anomaly`:

```powershell
docker compose --env-file .env.elk -f compose.yaml -f compose.logging.yaml up -d filebeat kibana
docker compose --env-file .env.elk -f compose.yaml -f compose.logging.yaml ps
.\.venv\Scripts\python.exe -B tools\monitoring_probe.py
```

Kibana ở `http://127.0.0.1:5601`. Đăng nhập bằng tài khoản `elastic` và mật khẩu `ELASTIC_PASSWORD` trong `.env.elk`. Probe in trạng thái Kibana, số log, số request, lỗi 5xx và p95 theo service. Dashboard mặc định hiển thị **Last 7 days** để dữ liệu lab còn hiện khi mở lại. Khi theo dõi hoạt động hiện tại, chọn **Last 1 hour**. Nếu khoảng đó trống, kiểm tra thời điểm request gần nhất hoặc chạy lại scenario theo [ELK_SETUP.md](ELK_SETUP.md).

## Phần 2 — Tạo hoặc import dashboard

Để tạo dashboard từ mã và xuất lại file import:

```powershell
.\.venv\Scripts\python.exe -B tools\build_monitoring_dashboard.py
```

Để import file trên một Kibana khác, mở **Stack Management → Saved Objects → Import**, chọn `logging/monitoring-dashboard.ndjson`, rồi mở **Dashboards → Monitoring Dashboard — Microservices**. Khi cần kiểm tra một trace, nhập `trace_id: "<trace-id>"` vào thanh KQL và chọn **Refresh**. Dùng **Discover** với cùng Data View và trace ID để xem từng sự kiện theo `@timestamp`.

Các biểu đồ dùng chung bộ lọc thời gian và KQL của Kibana. Lưu lượng, tỷ lệ 5xx và độ trễ chỉ tính sự kiện `request_completed`, bỏ `/health` và `/ready`. Tình trạng log đếm mọi sự kiện và hiện thời điểm log mới nhất trong tooltip. Một service không có cột nghĩa là không có log trong khoảng thời gian đang chọn.

## Phần 3 — Nghiệm thu và ảnh báo cáo

Chạy `monitoring_probe.py` và đối chiếu số request, lỗi 5xx, p95 với dashboard ở **Last 1 hour**. Ngày 29/11/2026, hai ca `normal`, một ca `cascade` và một ca `timeout` đã tạo log mới. Lúc 08:40, phạm vi một giờ có 90 log, 8 request Product, 8 User và 4 Order; Product có 1 lỗi 5xx, Order có 2 lỗi 5xx. p95 của Product và Order lần lượt khoảng 1.486 ms và 1.734 ms. Trace cascade là `4431b3c2dd2dec8896bf90a96425f0db`; trace timeout là `732cd470d05ff188c15ef9c802030d31`. Khi chụp kết quả mới, ghi rõ ngày giờ, phạm vi lọc, số request theo service và tên scenario trong chú thích. Các con số thay đổi khi có log mới hoặc index hết hạn.

Biểu đồ từ ngày 26/11 phản ánh các lượt thử cũ. Các tệp NDJSON từng dừng ghi sau các lượt thử đó; sau khi gửi request mới ngày 29/11, Filebeat đã chuyển tiếp log mới vào Elasticsearch. `/ready` và `/health` vẫn tạo log, nhưng được loại khỏi ba biểu đồ request, lỗi và độ trễ. Để có minh chứng nghiệp vụ, chạy scenario `normal` hoặc `cascade` thay vì chỉ gọi endpoint kiểm tra sức khỏe.

Nếu dùng đợt log lịch sử ngày 26/11 làm hình minh họa, đặt **Absolute 26/11/2026 03:09:00–03:13:00** theo giờ máy. Dữ liệu thực tế bắt đầu lúc 03:09:58 và kết thúc lúc 03:12:18, gồm 168 log. Nên chọn biểu đồ lưu lượng, tỷ lệ lỗi 5xx và độ trễ p50/p95. Biểu đồ số log theo service có thể giữ trong ảnh toàn cảnh, nhưng không cần hình riêng vì số lượng log không cho biết mức độ lỗi hay hiệu năng. Ghi rõ đây là đợt thử nghiệm ngắn khoảng 2 phút 20 giây; các tỷ lệ lỗi và p95 chỉ mô tả đợt thử này.

Chụp ba ảnh sau để đưa vào báo cáo. Với đợt demo ngày 29/11/2026, đặt khoảng **Absolute 29/11/2026 08:30:00–08:42:00** theo giờ máy (Asia/Saigon) để ảnh giữ nguyên số liệu khi xem lại. Nhấn **Refresh**. Đặt cửa sổ Kibana đủ rộng, giữ tiêu đề và bộ lọc thời gian trong ảnh. Dùng **Win+Shift+S** và lưu ảnh PNG bằng Snipping Tool.

1. `monitoring-01-overview.png` — toàn bộ dashboard ở khoảng thời gian cố định trên, gồm bốn biểu đồ và phạm vi thời gian. Chú thích: “Dashboard giám sát ba microservice với dữ liệu demo ngày 29/11/2026.”
2. `monitoring-02-errors-latency.png` — hai biểu đồ lỗi và độ trễ sau khi chạy `cascade` và `timeout`. Chú thích: “Lỗi 5xx và p95 theo service trong các ca cascade và timeout.”
3. `monitoring-03-trace-discover.png` — Trong Discover, dùng khoảng **Absolute 29/11/2026 08:00–09:00** hoặc khoảng ngắn hơn bao phủ 08:33:56. Nhập KQL `trace_id: "4431b3c2dd2dec8896bf90a96425f0db" and message: "request_completed"`, rồi nhấn Enter hoặc **Refresh**. Giữ các cột `trace_id`, `@timestamp`, `service_name`, `message`, `status_code`, `duration_ms`. Ảnh đạt yêu cầu khi hiện đúng ba dòng cùng một trace ID với trạng thái User 200, Product 503, Order 502. Nếu muốn bảng đi theo thứ tự thời gian này, bấm tiêu đề `@timestamp` để sắp xếp tăng dần. Chú thích: “Các sự kiện User, Product và Order được nối theo cùng trace ID.”

Ca `cascade` kỳ vọng User 200, Product 503 và Order 502. Xem [ELK_SETUP.md](ELK_SETUP.md) để chạy scenario và [LOG_SCHEMA.md](LOG_SCHEMA.md) để giải thích từng trường. Các ảnh hiện có nằm trong `../pictures/` tính từ thư mục `thesis-log-anomaly`; tham chiếu bằng đường dẫn tương đối từ báo cáo.
