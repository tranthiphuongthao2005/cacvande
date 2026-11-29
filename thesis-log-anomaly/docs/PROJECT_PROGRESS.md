# Tiến độ sau merge và kế hoạch tiếp theo

Cập nhật ngày 29/11/2026. Checkout hiện tại ở nhánh `main`, commit `124b18c`. Các thay đổi tích hợp Gemini, luồng tự động, tài liệu và ảnh mới đang nằm trong working tree.

Lịch sử nền gồm baseline `khanh` (`a327273`), kế thừa `main`/`nga` (`bf283db`) và mã Stage 9.1–9.7 từ `feature/microservices-detection` (`4dcc80f`). Các phép thử unit/offline sau gộp từng đạt 325 passed / 4 skipped trên 22 bộ test lõi và Stage 9.1–9.6. Sáu bộ audit benchmark cũ đạt 29 passed và `tools/audit_research.py` đạt 63 file. Phép thử freeze của Stage 9.7 đã ghi nhận lệch baseline cũ. Cần kiểm tra lại freeze theo baseline tích hợp khi tiếp tục chiến dịch đó.

## Kết quả tích hợp mới nhất

Luồng đã chạy live gồm **Log → Monitoring Worker → Hybrid AUTO / Rule-based → Context Package → n8n → Gemini → Incident API → Dashboard**. Giao diện dashboard hiện có đọc thêm sự cố tự động qua read projection.

| Nội dung kiểm chứng | Kết quả |
|---|---|
| Năm ca nghiệp vụ | Normal, Processing, Database, Timeout, Cascade |
| Quyết định Detection | Khớp kỳ vọng 5/5 trace, AUTO và Rule-based khớp tập bằng chứng |
| Normal | 0 incident, 0 lượt Gemini |
| Bốn ca lỗi | 4 incident, 4 báo cáo Gemini hợp lệ, 4 workflow COMPLETED |
| Trạng thái RCA | 3 ANALYZED, 1 INSUFFICIENT_EVIDENCE |
| Đối chiếu service nghi ngờ | Trùng nhãn scenario ở 2/4 ca lỗi. Timeout chọn Order, scenario gây chậm ở Product |
| Replay và restart | Giữ nguyên báo cáo và tổng 4 lượt generation |
| Kiểm thử hồi quy liên quan | 247 ca đạt, một cảnh báo deprecation Starlette/AnyIO |
| Thời gian từ log Order hoàn tất đến báo cáo lưu | Khoảng 28,9–45,5 giây trong bốn ca lỗi, gồm ingestion, polling và generation |
| Hash plan và các tệp runtime được đối chiếu | Khớp khi tổng hợp kết quả |

Số liệu và phạm vi đo được trình bày trong [đánh giá luồng tự động](AUTOMATIC_PIPELINE_EVALUATION.md) và [summary.json](../experiments/pipeline_evaluation_001/summary.json). Đây là đợt đánh giá local ban đầu. Chất lượng RCA cần tiếp tục review độc lập. Hybrid AUTO đang thực thi Rule-based với lý do fallback `DOMAIN_NOT_VALIDATED`, nhánh MeCoLog chờ xác minh domain.

## Trạng thái các hạng mục

| Công việc | Trạng thái cập nhật | Bằng chứng / giới hạn |
|---|---|---|
| 9.1–9.6 – Rule-based, Hybrid Router & Pipeline tự động | Đã gộp và chạy live nhánh AUTO Rule-based đến Gemini | Detection API cổng 8014 có capabilities Rule-based/AUTO sẵn sàng. Monitoring → Context Package → Dispatcher → n8n → Gemini Package Adapter → Incident API cổng 18017 → dashboard cổng 8017 đã chạy trên 5 ca nghiệp vụ. AUTO thực thi RULE_BASED, fallback DOMAIN_NOT_VALIDATED. MeCoLog chờ domain validation. Xem `docs/AUTOMATIC_PIPELINE_EVALUATION.md`. |
| 9.7 – Kiểm thử E2E thực tế | Đã có đợt live local 5 ca, cùng replay và restart | Chiến dịch `pipeline_evaluation_001` khóa plan/hash trước khi chạy Normal, Processing, Database, Timeout, Cascade. Detection khớp kỳ vọng trên 5/5 trace, 4/4 ca lỗi có incident và báo cáo Gemini hợp lệ. Replay/restart giữ 4 generation. Bộ hồi quy liên quan đạt 247 ca. Campaign Stage 9.7 với plan cũ còn phạm vi sự cố hạ tầng và freeze riêng. Xem `docs/AUTOMATIC_PIPELINE_EVALUATION.md`, `experiments/pipeline_evaluation_001/`. |
| 10.1 – Monitoring Dashboard | Đã triển khai và có minh chứng local | Dashboard Kibana bốn biểu đồ và file import `logging/monitoring-dashboard.ndjson` đã kiểm tra trên dữ liệu Elasticsearch. Ngày 29/11/2026 chạy các ca `normal`, `cascade`, `timeout`; đối chiếu `tools/monitoring_probe.py` ghi 90 log trong một giờ lúc 08:40, gồm Product 8 request/1 lỗi 5xx, User 8/0, Order 4/2. Ảnh đã lưu ở `../pictures/monitoring dashboard.png`, `../pictures/error.png`, `../pictures/latency.png`, `../pictures/monitoring-03-trace-discover.png` (đường dẫn tính từ thư mục `thesis-log-anomaly`). Ảnh Discover lọc đúng trace cascade và ba dòng User 200, Product 503, Order 502, hiện xếp thời gian giảm dần. Các ảnh đã được theo dõi trên `bf283db`. Xem `docs/MONITORING_DASHBOARD.md`. |
| 10.2 – Incident Dashboard | Đã nối dữ liệu sự cố tự động vào giao diện hiện có | Incident Management ghi read projection nguyên tử vào cùng SQLite với dashboard scenario. Đợt tự động có 4 incident mới, 3 nhận định RCA và 1 báo cáo thiếu bằng chứng. Ảnh ở `../pictures/automatic-pipeline/`. Các đợt mock và Gemini scenario cũ tiếp tục tra cứu được. Xem `docs/AUTOMATIC_PIPELINE_EVALUATION.md`. |
| Thực nghiệm LLM Single/Cross-service | Run phát triển v4 hoàn tất 10 cặp/20 đầu ra hợp lệ; chưa chấm độc lập | `experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`: 20/20 slot, 25 API attempts, 5 retries. Cross `ANALYZED` 6/10, Single 2/10; chưa được gọi là accuracy. Nhãn tham chiếu còn `DERIVED_UNVERIFIED`, formal split còn `BLOCKED_PROTOCOL_MISMATCH`. Xem `BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`. |
| 11.1 – Tích hợp LLM thật | Đã kiểm chứng cả scenario và Detection-triggered workflow | n8n cổng 5678 có webhook scenario và webhook `detection-gemini-incident`. Nhánh tự động dùng Context Package đã cố định hash, binding theo provider, kiểm tra bằng chứng và ngân sách generation bền qua restart. Đợt live dùng 4 lượt Gemini cho 4 ca lỗi. Xem `app/gemini_package_api.py`, `app/workflow_gemini.py`, `docs/AUTOMATIC_PIPELINE_EVALUATION.md`. |
| 11.2 – Đánh giá toàn hệ thống | Đã đánh giá local ban đầu | 5 trace nghiệp vụ, 4 báo cáo hợp lệ, 3 ANALYZED và 1 INSUFFICIENT_EVIDENCE. Service nghi ngờ trùng nhãn scenario ở 2/4 ca lỗi. Timeout chọn Order trong khi lỗi gây chậm đặt ở Product. Có đo latency, mẫu tài nguyên, replay/restart và kiểm tra hash. Đây là đối chiếu kỹ thuật mẫu nhỏ, cần đánh giá RCA độc lập. Xem `experiments/pipeline_evaluation_001/summary.json`. |
| Báo cáo, slide, video demo | Đã có thêm số liệu và ảnh E2E, cần tổng hợp | Đã có sơ đồ luồng, bảng 5 ca, latency, mẫu tài nguyên, đối chiếu RCA và chú thích ảnh trong `docs/AUTOMATIC_PIPELINE_EVALUATION.md`. Ảnh n8n và incident tự động ở `../pictures/automatic-pipeline/`, cùng ảnh Monitoring và Gemini scenario. Cần đưa vào chương kết quả, slide và kịch bản video demo. |

## Thứ tự thực hiện

1. **Chốt baseline tích hợp trên `main`.** Rà soát thay đổi trong working tree và artifact mới. Kiểm tra lại plan/hash Stage 9.7 theo baseline tích hợp trước khi mở rộng chiến dịch đó.
2. **Review chất lượng RCA.** Đối chiếu từng claim với event ID, đặc biệt ca timeout và các giả thuyết về database hoặc tài nguyên. Hoàn tất review độc lập cho 10 cặp Single/Cross v4 và ghi nhận các trường hợp model từ chối kết luận.
3. **Mở rộng đánh giá E2E.** Bổ sung các ca live Context thiếu hoặc không sẵn sàng, lỗi provider, dữ liệu sai và sự cố hạ tầng theo plan đã khóa. Các ca normal, bốn lỗi nghiệp vụ, replay và restart đã có minh chứng trong đợt local mới.
4. **Hoàn thiện báo cáo và slide.** Đưa sơ đồ, bảng kết quả, latency và giới hạn RCA từ `docs/AUTOMATIC_PIPELINE_EVALUATION.md` vào báo cáo. Chọn ảnh Monitoring, workflow n8n và incident tự động, ghi ngày và bộ lọc thời gian trong chú thích.
5. **Chuẩn bị video demo và bảo vệ.** Dùng kịch bản Normal → lỗi nghiệp vụ → phát hiện tự động → n8n → báo cáo → bằng chứng. Chuẩn bị các báo cáo đã lưu cho phần trình bày khi ngân sách hoặc thời hạn gọi Gemini đã hết.
6. **Theo dõi domain compatibility của MeCoLog.** Ghi trạng thái readiness và kết quả fallback AUTO đúng với runtime. Nhánh chấm điểm MeCoLog cần được xác minh domain trước khi đưa vào đánh giá Microservices.

Mốc đã kiểm chứng hiện tại là nhánh tự động AUTO fallback Rule-based đến Gemini và dashboard trên năm ca lab, cùng replay và restart. Các kết luận về độ chính xác RCA, khả năng tổng quát và chấm điểm MeCoLog cần minh chứng đánh giá tương ứng.
