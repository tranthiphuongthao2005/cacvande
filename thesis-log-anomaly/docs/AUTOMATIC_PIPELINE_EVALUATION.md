# Luồng tự động và đánh giá local ngày 29/11/2026

Luồng đã được triển khai và chạy với log mới của lab, từ phát hiện bất thường đến incident trên dashboard. Giao diện dashboard giữ bố cục hiện có. Các incident tự động được cập nhật vào màn hình qua một read projection trong cùng giao dịch lưu Incident.

Nguồn số liệu gồm [plan.json](../experiments/pipeline_evaluation_001/plan.json), [results.json](../experiments/pipeline_evaluation_001/results.json), [summary.json](../experiments/pipeline_evaluation_001/summary.json) và [runtime receipt](../experiments/pipeline_runtime_001.json). Plan và hash được lưu trước khi chạy các ca nghiệp vụ. Hash của plan và các tệp runtime được chọn để đối chiếu đều khớp khi tổng hợp kết quả.

## Kiến trúc đã chạy

```mermaid
flowchart TD
    A[User / Product / Order] --> B[Filebeat và Elasticsearch]
    B --> C[Monitoring Worker]
    C --> D[Hybrid Router AUTO]
    D --> E[Rule-based R01–R08]
    E --> F[Detection Event đã lưu]
    F --> G[Context Integration]
    G --> H[Context Package cố định và SHA-256]
    H --> I[Workflow Dispatcher]
    I --> J[n8n Detection Webhook]
    J --> K[Gemini Package Adapter]
    K --> L[Gemini API]
    L --> M[Kiểm tra kết quả và lưu Workflow Result]
    F --> N[Incident Handoff]
    M --> N
    N --> O[Incident Management API]
    O --> P[Read projection và Incident Dashboard]
```

Hybrid Router đang hỗ trợ `AUTO`, `RULE_BASED`, `MECOLOG_ONLY`. Capabilities live cho biết Rule-based và AUTO sẵn sàng. Các quyết định của AUTO trong đợt này có `executed_mode=RULE_BASED`, `fallback_reason=DOMAIN_NOT_VALIDATED`. Nhánh MeCoLog đang chờ xác minh tương thích domain. Gemini thực hiện phân tích sau bước Detection.

Webhook chạy trên n8n đang có tại cổng 5678, đường dẫn `/webhook/detection-gemini-incident`. Workflow có tên **Thesis Detection Incident - Gemini**, ID `qjstbaEH3LJxNU1d`. Node HTTP gọi `/analyze/package` của `gemini-analysis`. Workflow scenario ban đầu vẫn có địa chỉ riêng để tra cứu dữ liệu của các đợt trước.

Gemini nhận dữ liệu từ Context Package đã được đối chiếu bằng chứng và cố định hash. Adapter xác minh lại binding gồm job ID, package ID, trace ID, trace version và context hash trước khi phân tích. Báo cáo được kiểm tra bằng các quy tắc `validate_model` hiện có. Workflow Result giữ nguyên binding và được Incident Handoff kiểm tra lại khi cập nhật sự cố.

## Thiết kế đợt đánh giá

Phạm vi là `LOCAL_AUTOMATIC_PIPELINE_EVALUATION`, gồm một ca normal và bốn cơ chế lỗi. Mẫu số nghiệp vụ là năm trace Order. Các POST tạo dữ liệu User/Product, request sức khỏe, replay và restart được ghi nhận ngoài mẫu số này.

Mỗi ca dùng runner lab để tạo request thật và tự khôi phục service sau fault. Monitoring Worker theo dõi log mới từ thời điểm khởi động, tự phát hiện trace và gọi Hybrid AUTO. Các trace nghiệp vụ được đối chiếu thêm bằng API Rule-based và AUTO sau khi quan sát kết quả. Model sử dụng `gemini-3.1-flash-lite`, prompt `rca-evidence-v4`, đầu ra tối đa 2400 token. Ngân sách đợt này tối đa sáu lượt, được lưu trên SQLite và tồn tại qua restart.

## Kết quả từng ca

| Ca thử | HTTP | Rule khớp | Detection | Workflow | Nhận định Gemini |
|---|---:|---|---|---|---|
| Normal | 201 | — | NO_ANOMALY_DETECTED | Không có job | Không gọi model |
| Processing | 500 | R01, R04 | ANOMALY | COMPLETED | INSUFFICIENT_EVIDENCE, nguyên nhân null |
| Database | 503 | R01, R03 | ANOMALY | COMPLETED | ANALYZED, service nghi ngờ Order |
| Timeout | 504 | R01, R02, R06 | ANOMALY | COMPLETED | ANALYZED, service nghi ngờ Order |
| Cascade | 502 | R01, R05, R06, R07 | ANOMALY | COMPLETED | ANALYZED, service nghi ngờ Product |

- Năm trace có quyết định Detection phù hợp kỳ vọng scenario. Rule-based và AUTO khớp cả quyết định và tập event bằng chứng trên năm trace.
- Bốn ca lỗi tạo đúng bốn incident. Ca normal không tạo incident và không gọi Gemini.
- Bốn Context Package có `evidence_reconciliation_status=MATCHED`. Bốn báo cáo Gemini qua kiểm tra và được lưu, dùng tổng cộng bốn lượt generation.
- Bốn workflow lưu được execution ID của n8n. Bốn incident được tạo trước thời điểm bắt đầu phân tích. Dashboard trả đúng analysis ID đã lưu trong Workflow Result.
- Replay qua webhook trả cùng báo cáo, số generation trước/sau đều bằng bốn. Sau restart Monitoring, Context Integration, Dispatcher, Gemini Adapter và Incident API, số generation vẫn bằng bốn và bốn job giữ trạng thái COMPLETED.
- Webhook từ chối yêu cầu thiếu token với HTTP 401. Bộ hồi quy chọn theo các thành phần của luồng có **247 ca đạt**, cùng một cảnh báo deprecation Starlette/AnyIO.

`COMPLETED` của workflow biểu thị kết quả đã được kiểm tra và lưu. `ANALYZED` và `INSUFFICIENT_EVIDENCE` thuộc kết quả phân tích RCA. Dashboard phản ánh ba nhận định và một ca thiếu bằng chứng trong bốn incident tự động.

## Đối chiếu chất lượng RCA

| Ca | Nhãn service từ runner lab | Model nêu | Đối chiếu kỹ thuật |
|---|---|---|---|
| Processing | Order | Nguyên nhân null | Model có giả thuyết lỗi xử lý nội bộ Order, yêu cầu stack trace hoặc log chi tiết để kết luận. |
| Database | Order | Order | Nhận định lỗi kết nối cơ sở dữ liệu khớp event `database_connection_failed` và Order 503. |
| Timeout | Product gây chậm | Order | Model mô tả đúng triệu chứng Order timeout khi chờ Product. Service được chọn trong trường nguyên nhân khác service gây lỗi của scenario. |
| Cascade | Product | Product | Nhận định Product 503 dẫn đến lỗi dependency ở Order được dẫn chứng bằng event Product và Order. |

Có ba ca được model gắn ANALYZED, trong đó hai ca có service nghi ngờ trùng nhãn scenario. Processing là một ca model từ chối kết luận. Đây là đối chiếu kỹ thuật trên bốn ca lỗi do lab tạo, với một lần gọi cho mỗi ca. Chấm RCA độc lập và đánh giá khả năng tổng quát cần tập ca, nhãn và protocol riêng.

Các giả thuyết về database ngừng hoạt động, quá tải hoặc Product thiếu tài nguyên vẫn cần kiểm tra thêm. Ca Database của runner thay DSN kết nối ở Order, trong khi database thật tiếp tục hoạt động. Vì vậy nhận định lỗi kết nối có căn cứ, còn giả thuyết database ngừng hoạt động chưa được xác minh. Cả bốn báo cáo có cảnh báo `CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW` và giới hạn completeness.

## Thời gian quan sát

| Ca lỗi | Order hoàn tất → Detection được lưu (s) | Order hoàn tất → Incident được tạo (s) | Order hoàn tất → Workflow Result (s) | Xử lý Gemini và validation (s) |
|---|---:|---:|---:|---:|
| Processing | 29.243 | 29.331 | 33.215 | 2.927 |
| Database | 31.425 | 32.311 | 36.651 | 4.070 |
| Timeout | 23.514 | 23.789 | 28.875 | 4.058 |
| Cascade | 18.077 | 18.807 | 45.492 | 26.367 |

Ba cột thời gian đầu dùng timestamp log Order và timestamp lưu tại worker/API. Các clock này chưa có phép hiệu chuẩn độ lệch riêng. Thời gian bao gồm ingestion, polling, chờ trace ổn định và hàng đợi. Monitoring được cấu hình poll 2 giây, quiet period 8 giây và concurrency một trace. Những request sức khỏe và request tạo dữ liệu cũng đi qua monitoring, có thể đóng góp độ trễ hàng đợi.

Cột xử lý Gemini dùng bộ đếm monotonic bên trong adapter. Ca Cascade có thời gian generation dài hơn các ca còn lại. Mỗi cơ chế có một mẫu, nên bảng chỉ mô tả đợt chạy và giữ riêng các chặng đo. Artifact còn lưu thời gian quan sát bằng clock monotonic ở phía runner, bao gồm cả thao tác chuẩn bị và khôi phục service.

## Tài nguyên lấy mẫu

Đợt chạy lưu sáu mẫu `docker stats`, gồm trước các ca nghiệp vụ và sau mỗi ca. Các giá trị dưới đây là lớn nhất trong các mẫu đã lưu.

| Container | RAM lấy mẫu lớn nhất (MiB) |
|---|---:|
| Elasticsearch | 1077.25 |
| n8n | 520.30 |
| Gemini Package Adapter | 66.21 |
| Detection API | 47.41 |
| Incident Management API | 39.97 |
| Monitoring Worker | 31.09 |
| Workflow Dispatcher | 30.52 |
| Context Integration | 30.30 |

Các mẫu được lấy rời rạc và có thể bỏ lỡ mức RAM/CPU cao nhất trong lúc generation. Kibana được tạm dừng trong giai đoạn đo để dành tài nguyên cho pipeline. Sau khi đo xong, Kibana đã được khởi động lại và trở về healthy.

## Cách xem và chạy lại

Từ thư mục `thesis-log-anomaly`, dùng các lệnh sau để xem trạng thái và đối chiếu capability.

```powershell
.\.venv\Scripts\python.exe -B -m tools.pipeline_runtime status
Invoke-RestMethod http://127.0.0.1:8014/detect/capabilities
Invoke-RestMethod http://127.0.0.1:18017/ready
```

Mở http://127.0.0.1:8017/dashboard, chọn Provider Gemini và thời gian từ **29/11/2026 18:00** theo giờ máy Asia/Saigon để xem bốn incident tự động của đợt này. Khi đã mở dashboard từ trước, bấm **Lọc sự cố** hoặc tải lại trang để đọc kết quả mới.

Mở http://127.0.0.1:5678/workflow/qjstbaEH3LJxNU1d để xem workflow đã Published. Execution ID của bốn lượt nghiệp vụ là 25, 26, 27 và 28, được lưu trong artifact và Incident revisions. Dữ liệu execution đầy đủ trên n8n vẫn tuân theo cấu hình lưu trữ của workflow.

Lệnh sau khởi động lại pipeline với cấu hình hiện có.

```powershell
.\.venv\Scripts\python.exe -B -m tools.pipeline_runtime start
```

Script đọc các tệp local `.env.elk`, `.env.detection`, `.env.context`, `.env.n8n`, `.env.gemini.local` và `.env.pipeline`. `.env.pipeline` lưu các token nội bộ riêng và cấu hình ngân sách. Khởi động lại giữ nguyên ngân sách đã dùng. Đợt `pipeline-live-001` có giới hạn sáu lượt, đã dùng bốn, hết hạn vào khoảng **20:10 ngày 29/11/2026, Asia/Saigon**. Sau thời điểm đó adapter từ chối generation bằng mã lỗi có lưu trạng thái. Dashboard tiếp tục đọc các báo cáo đã lưu.

Khi chủ động lập một đợt mới, đặt run ID, ngân sách và thời điểm hết hạn mới trong `.env.pipeline` rồi khởi động lại. Dữ liệu monitoring và lịch sử incident được giữ trong volume. Giữ namespace khi dùng lại volume hiện tại. Để thực hiện đánh giá mới và lưu artifact riêng, dùng.

```powershell
.\.venv\Scripts\python.exe -B -m tools.evaluate_automatic_pipeline --output experiments/pipeline_evaluation_002
.\.venv\Scripts\python.exe -B -m tools.summarize_pipeline_evaluation experiments/pipeline_evaluation_002
```

Để dừng riêng lượt gọi Gemini khi cần, dùng `python -m tools.pipeline_runtime close-generation`. Các queue, incident và báo cáo tiếp tục nằm trong volume.

Read projection vào bảng scenario phục vụ màn hình hiện tại. Bảng `managed_incidents` và revisions là nguồn của Incident API. Bộ đếm replay trên màn dashboard scenario ghi nhận các replay đi qua adapter scenario. Phép thử replay của nhánh tự động được đối chiếu bằng `workflow_attempts` và bảng generation trong artifact.

## Ảnh cho báo cáo

Ảnh nằm tại `../../pictures/automatic-pipeline/` tính từ tài liệu này.

| Tệp | Chú thích đề xuất |
|---|---|
| `01-n8n-detection-gemini.jpg` | Workflow n8n đã Published, nhận Context Package từ Detection và gọi Gemini Package Adapter, có nhánh trả kết quả và nhánh lỗi transport. |
| `02-automatic-incidents.jpg` | Bốn incident được tạo tự động từ các ca lỗi sau 18:00 ngày 29/11/2026, gồm ba nhận định RCA và một báo cáo thiếu bằng chứng. |
| `03-database-analysis.jpg` | Báo cáo Gemini từ incident tự động của ca lỗi kết nối cơ sở dữ liệu tại Order, kèm cảnh báo review và thông tin còn thiếu. |
| `04-database-evidence.jpg` | Event database_connection_failed được chọn từ trích dẫn của báo cáo, cùng request Order trả 503 trong timeline. |
| `05-timeout-review-required.jpg` | Ví dụ cần review ngữ nghĩa, model nêu Order trong khi kịch bản đặt lỗi gây chậm tại Product. |

## Phạm vi kết luận

Đợt này cung cấp minh chứng live cho nhánh Hybrid AUTO fallback Rule-based → Context Package → n8n → Gemini → Incident → dashboard, trên năm ca nghiệp vụ, cùng replay và restart. Các nhánh lỗi dữ liệu, transport và validation còn được kiểm tra bằng bộ offline. Chiến dịch Stage 9.7 với plan cũ có phạm vi và các ca sự cố hạ tầng riêng. Nhánh MeCoLog chờ domain validation, còn đánh giá RCA độc lập cần tiếp tục theo protocol nghiên cứu.
