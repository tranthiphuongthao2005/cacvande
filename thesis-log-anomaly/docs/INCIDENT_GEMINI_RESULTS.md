# Incident Dashboard với Gemini thật

Đợt kiểm chứng local ngày 29/11/2026 đã tạo ba scenario, gọi incident adapter qua webhook n8n cổng 5678, lấy Context và phân tích bằng Gemini, rồi lưu kết quả để xem trên dashboard cổng 8017. Model là `gemini-3.1-flash-lite`, prompt `rca-evidence-v4`. Artifact đầy đủ nằm tại [incident_gemini_demo_001.json](../experiments/incident_gemini_demo_001.json). Phạm vi đợt chạy là `LOCAL_INTEGRATION_DEMO`.

## Kết quả quan sát

Có ba trace mới từ runner lab, mỗi trace được phân tích ở phạm vi Single-service Order và Cross-service. Đợt chạy dùng tám lượt generation, gồm sáu lượt đầu và hai lượt thử lại cho Timeout Cross-service. Có năm trường hợp có báo cáo hợp lệ, một trường hợp bị validation từ chối qua cả ba lần gọi. Tất cả tám incident được lưu để tra cứu.

| Ca thử | Single-service Order | Cross-service | Đối chiếu với dữ liệu lab |
|---|---|---|---|
| Normal | `INSUFFICIENT_EVIDENCE`, nguyên nhân null | `INSUFFICIENT_EVIDENCE`, nguyên nhân null | Snapshot có User 200, Product 200, Order 201. Model mô tả các thao tác thành công và thiếu dấu hiệu sự cố. |
| Cascade | `INSUFFICIENT_EVIDENCE`, có giả thuyết lỗi dependency và yêu cầu thêm log Product | `COMPLETED`, service nghi ngờ `product` | Model trích dẫn Product 503 và các event Order báo `dependency_unavailable`; Order kết thúc với 502. |
| Timeout | `INSUFFICIENT_EVIDENCE`, có giả thuyết timeout khi chờ Product | `VALIDATION_FAILED` ở cả ba lần gọi | Snapshot có Order 504 và `dependency_timeout`, Product hoàn tất với 200. Đầu ra Cross bị trả mã `INVALID_MODEL_OUTPUT`. |

Năm báo cáo hợp lệ đều được replay bằng cùng request key. Phản hồi giữ nguyên incident ID, thêm `replayed=true`, và trạng thái ngân sách của LLM service giữ nguyên trước/sau replay. Sau recreate adapter, trình duyệt vẫn đọc được báo cáo, snapshot và replay count bằng một. Trang danh sách lọc provider Gemini hiển thị tám bản ghi của đợt chạy. Console ở lượt kiểm tra giao diện cuối không ghi lỗi JavaScript.

## Đối chiếu nhận định với bằng chứng

### Cascade

Incident Cross `0ca7b7cf6dde46289d901c27f98e4cb6` có nhận định Product gặp lỗi 503 dẫn đến lỗi dependency ở Order. Các event được trích dẫn gồm `e8887cd583cb48899edd8c942382c1e3` của Product và `b09fcc5c2ce4470889bcf91c4b2ccecc`, `5e19a10955494fbaa47ccd856793cd3a` của Order. Những sự kiện này khớp với cơ chế cascade được runner thiết lập. Timeline còn có User 200 và Order `request_completed` 502.

Model có giả thuyết bổ sung Product quá tải hoặc ngừng đáp ứng. Các snapshot hiện có chưa xác minh giả thuyết này. Báo cáo cũng liệt kê log nội bộ Product và số liệu tài nguyên là thông tin còn thiếu. Trạng thái kiểm chứng là `FACTS_CHECKED_HYPOTHESES_UNVERIFIED`, kèm yêu cầu review.

Incident Single `e5c7ee257fd649c9b9ae60bd1a3e2090` chỉ có ba event Order. Model giữ nguyên nhân null và đề nghị lấy log Product để xác minh. Cặp kết quả này minh họa ảnh hưởng của phạm vi context đối với một ca lab cụ thể.

### Normal

Hai báo cáo Normal giữ nguyên nhân null và không tạo giả thuyết sự cố. `INSUFFICIENT_EVIDENCE` ở ca này đi cùng lời giải thích dữ liệu chỉ có giao dịch thành công. Khi trình bày, cần đọc trạng thái này cùng `missing_information` và `limitations` để diễn giải việc thiếu bằng chứng về sự cố trong trace.

### Timeout

Single-service ghi nhận Order timeout khi chờ Product, nhưng thiếu quan sát trực tiếp phía Product để kết luận nguyên nhân. Cả ba đầu ra Cross bị chặn ở bước validation. Log chẩn đoán đã quan sát ở lượt thử lại có mã `SUSPECTED_SERVICE_UNGROUNDED`, nghĩa là service bị nghi ngờ thiếu event thuộc chính service đó trong các trích dẫn của claim nguyên nhân. Artifact lưu mã lỗi chung `INVALID_MODEL_OUTPUT` cho cả ba lần.

Các bản ghi thất bại giữ snapshot và trạng thái `FAILED` cho evidence validation. Nội dung model chưa qua validation không được lưu thành báo cáo đã kiểm chứng. Dữ liệu quan sát chỉ ra Order timeout và Product hoàn tất sau đó. Cần thêm số liệu thời gian xử lý hoặc quan sát nội bộ để xác minh đầy đủ cơ chế gây chậm.

## Thời gian và cấu hình

| Ca / phạm vi | Thời gian adapter (ms) | Kết quả |
|---|---:|---|
| Normal Single | 2642.410 | Báo cáo hợp lệ |
| Normal Cross | 2089.480 | Báo cáo hợp lệ |
| Cascade Single | 3133.049 | Báo cáo hợp lệ |
| Cascade Cross | 3323.244 | Báo cáo hợp lệ |
| Timeout Single | 2774.569 | Báo cáo hợp lệ |
| Timeout Cross, lần đầu | 3930.835 | Validation từ chối |
| Timeout Cross, thử lại 1 | 3825.593 | Validation từ chối |
| Timeout Cross, thử lại 2 | 34695.491 | Validation từ chối |

Thời gian trên đo trong adapter, bao gồm lấy context và gọi LLM. Khoảng chờ giữa lượt, thời gian tái cấu hình container và phần overhead ngoài adapter được ghi trong timestamps của artifact. Cấu hình demo dùng input budget 16000 byte, max output 2400 token, timeout SDK 40 giây, timeout HTTP adapter đến LLM 50 giây, SDK một attempt và validation retry nội bộ bằng zero. Mỗi lần kích hoạt chỉ cho một trace và tối đa hai lượt trong một process LLM, hết hạn sau 30 phút. Runner lưu số attempt trên đĩa trước khi POST và giữ tổng giới hạn tám lượt qua resume.

Các con số mô tả đợt tích hợp nhỏ này. Độ chính xác RCA và khả năng tổng quát cần được chấm với nhãn, tập dữ liệu và protocol đánh giá độc lập. Prompt/model metadata và token usage được lưu cho các báo cáo hợp lệ. Phần chi phí cho các lượt validation thất bại chưa có receipt token đầy đủ.

## Các phần đã triển khai

- Adapter chọn provider bằng `WORKFLOW_REQUIRED_PROVIDER`, mặc định `mock`. Gemini yêu cầu `WORKFLOW_LLM_MODEL` rõ ràng. Phản hồi phải khớp provider, model cấu hình, trace, phạm vi context và bằng chứng.
- Scope idempotency của Gemini gồm cả provider và model. Request key trùng với scope khác trả conflict. Replay cùng key/scope tái sử dụng báo cáo đã lưu.
- Báo cáo lưu đầy đủ `hypotheses`, `missing_information`, `affected_services`, `suspected_root_cause_service`, `evidence` và `suggested_remediations`, cùng prompt version và token usage.
- Dashboard có bộ lọc provider, liên kết từ claim/giả thuyết đến event, phần thông tin còn thiếu và mã lỗi phân tích. Truy cập cổng 8017 ở đường dẫn `/` chuyển đến `/dashboard`.
- Runner tiếp tục từ artifact bằng `--resume` với nguyên giới hạn attempt. Sau khi chạy xong, cấu hình gọi ngoài được đóng, báo cáo trên dashboard tiếp tục đọc được.

## Hướng dẫn thực hiện từng phần

### Phần 1 — Mở kết quả đã chạy

Mở http://127.0.0.1:8017/dashboard và đăng nhập bằng `DASHBOARD_PASSWORD` trong tệp local `.env.n8n`. Chọn provider Gemini rồi bấm **Lọc sự cố**. Có tám incident từ đợt demo, gồm các lượt thất bại đã được giữ lại.

Nhập trace cascade `10c553b62c4f72c46aa33c09e4f17810` để xem cặp Single/Cross. Mở Cross để xem nhận định về Product, rồi bấm event Product 503 để đối chiếu timeline. Mở Single để xem giả thuyết và thông tin còn thiếu.

### Phần 2 — Thu trace mới khi cần tái lập

Chạy từ thư mục `thesis-log-anomaly` với Docker Desktop và stack ELK/Context/n8n đang chạy.

```powershell
.\.venv\Scripts\python.exe -B -m experiments.run_scenario normal --elk
.\.venv\Scripts\python.exe -B -m experiments.run_scenario cascade --elk
.\.venv\Scripts\python.exe -B -m experiments.run_scenario timeout --elk
Get-ChildItem experiments/runs/*.json | Sort-Object LastWriteTime -Descending | Select-Object -First 3 Name
```

Runner in tên run file của mỗi ca. Ghi lại ba tên này để truyền vào bước tiếp theo. Context cần truy xuất được event của trace mới trước khi gọi Gemini.

### Phần 3 — Chạy Gemini có giới hạn

Khóa Gemini hiện có trong `.env.gemini.local`, là tệp local được Git bỏ qua. Runner đọc khóa vào environment của process Compose và giữ giá trị khóa khỏi dòng lệnh, artifact và nội dung ảnh. Việc truyền context ra Gemini dùng các trường đã chuẩn hóa và kiểm tra qua allowlist.

Ví dụ đợt đầu đã dùng các run file dưới đây. Khi chạy lại, thay bằng ba tên file vừa tạo và chọn tên output mới. Trace lịch sử chịu thời hạn lưu của Elasticsearch.

```powershell
.\.venv\Scripts\python.exe -B -m tools.run_incident_gemini_demo --run-file experiments/runs/0c42ba4a1d4a4322b004f39daca275df.json --run-file experiments/runs/d9bf6673124c457cab9ec3c5fb579065.json --run-file experiments/runs/1ef194835d76444b8527b8386090b203.json --output experiments/incident_gemini_demo_002.json --max-attempts 8
```

Nếu process gián đoạn, dùng lại đúng lệnh và thêm `--resume`. Runner giữ các lượt đã ghi nhận và giới hạn ban đầu. Artifact của đợt 001 đã đủ tám lượt. Báo cáo đã lưu luôn có thể xem khi LLM service đóng quyền gọi ngoài. Để tạo đợt mới, chạy runner với output mới và các trace cần phân tích. Cấu hình kích hoạt Gemini có thời hạn được runner tạo từ lệnh chạy.

### Phần 4 — Kiểm thử offline

```powershell
.\.venv\Scripts\python.exe -B -m pytest -q tests/test_incident_workflow.py tests/test_incident_dashboard.py tests/test_gemini_provider.py tests/test_llm.py
```

Bộ kiểm thử dùng transport giả lập để kiểm tra contract và các nhánh lỗi. Lượt chạy cuối có **53 ca đạt**, gồm kiểm tra chuyển hướng trang chủ, provider filter, provider/model guard, snapshot/replay và quyền Gemini có thời hạn. Pytest ghi một cảnh báo deprecation từ Starlette/AnyIO.

## Ảnh dùng trong báo cáo

Ảnh chụp trực tiếp ở `../../pictures/incident-gemini/` tính từ tài liệu này.

| Tệp | Chú thích đề xuất |
|---|---|
| `01-gemini-overview.jpg` | Kết quả tích hợp Gemini thật trên ba trace lab, gồm các lượt phân tích hợp lệ và các đầu ra bị validation từ chối. |
| `02-cascade-single-cross.jpg` | Cặp kết quả Single-service và Cross-service trên cùng trace cascade. |
| `03-cascade-gemini-analysis.jpg` | Báo cáo Gemini Cross-service xác định Product là service nghi ngờ, đồng thời hiển thị cảnh báo review và giới hạn context. |
| `04-cascade-evidence.jpg` | Event Product 503 được chọn từ trích dẫn trong báo cáo, đối chiếu cùng User 200 và Order 502. |
| `05-single-missing-evidence.jpg` | Phạm vi Single-service Order nêu giả thuyết lỗi dependency và yêu cầu thêm log Product để xác minh. |
| `06-normal-no-cause.jpg` | Ca normal giữ nguyên nhân null, giải thích input gồm các request hoàn tất thành công. |
| `07-timeout-validation-failed.jpg` | Đầu ra Timeout Cross-service bị từ chối với mã INVALID_MODEL_OUTPUT, snapshot context vẫn được giữ để điều tra. |

Có thể dùng ảnh 02, 03 và 04 trong phần minh họa chức năng chính, ảnh 05 và 07 trong phần đánh giá giới hạn. Ảnh 01 giữ toàn bộ các lượt trong đợt chạy, giúp đối chiếu số lượng và trạng thái.

Đoạn mô tả kết quả có thể đưa vào báo cáo như sau.

> Hệ thống đã tích hợp Gemini vào luồng điều phối n8n và lưu báo cáo phân tích theo incident. Đợt kiểm chứng trên ba trace normal, cascade và timeout gồm sáu trường hợp Single/Cross-service, sử dụng tám lượt gọi kể cả hai lần thử lại. Có năm trường hợp nhận báo cáo hợp lệ. Ở ca cascade, Cross-service xác định Product là service nghi ngờ với trích dẫn Product 503 và các lỗi dependency của Order, trong khi Single-service giữ nguyên nhân null và yêu cầu thêm quan sát phía Product. Các kết quả normal giữ nguyên nhân null. Đầu ra Timeout Cross-service bị validation từ chối qua ba lần gọi và được lưu trạng thái thất bại cùng snapshot để điều tra. Kết quả này minh họa khả năng tích hợp, truy vết bằng chứng và xử lý đầu ra chưa đạt contract. Việc chấm độ chính xác RCA cần tiếp tục trên tập đánh giá có nhãn và protocol độc lập.
