"""Assemble Vietnamese report resources and Overleaf integration, from local evidence only."""
from common import *
from build_tables import LIMITATIONS, STATUS
from collections import Counter
import ast, shutil, zipfile

CHAPTERS={
1:('Tổng quan đề tài',[
('Bối cảnh và vấn đề nghiên cứu',f'Hệ thống nghiên cứu kế thừa nằm trong `{M[:-1]}`; phần dịch vụ mở rộng nằm trong `{T[:-1]}`. MeCoLog biểu diễn template và tham số, meta-train encoder trên nguồn rồi dựng prototype từ support của miền đích. Đề tài khảo sát cơ chế kế thừa, cải tiến bước đại diện Anomaly và mở rộng thành luồng giám sát log Microservices. Nguồn: `{T}docs/MECOLOG_HANDOFF.md`, `{M}model.py`.'),
('Mục tiêu và đóng góp',f'Đóng góp phương pháp là LA-MP: chia Anomaly support theo độ dài rồi dùng maximum cosine, giữ nguyên encoder/checkpoint/threshold. Đóng góp hệ thống gồm User/Product/Order, ELK, rules, Hybrid routing, Monitoring, Context Retrieval, LLM có kiểm bằng chứng, n8n và Incident Management. GKI, RoPE, APCL và Single-Prototype thuộc baseline kế thừa; không trình bày là thuật toán mới của nhóm. Xem T28, `CONTRIBUTION_MATRIX.md`, `{R}pre_final_audit.py`.'),
('Phạm vi thực hiện',f'Nhóm A dùng kết quả offline đã khóa trên BGL→HDFS; nhóm B có 10 cặp LLM development chưa chấm độc lập; nhóm C có năm trace live local. Tách ba phạm vi giúp tránh dùng chất lượng offline để khẳng định hiệu quả Microservices online, hoặc dùng VALID_OUTPUT làm RCA accuracy. Nguồn: `{R}pre_final_audit_seed123/frozen_protocol.json`, `{E}benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`, `{E}pipeline_evaluation_001/plan.json`.'),
('Câu hỏi nghiên cứu có thể trả lời', 'LA-MP thay đổi F1, ranking và FPR thế nào khi cùng encoder/support/query? Cross-service bổ sung những event nào so với Single-service, và model có đưa ra phân tích hay abstain? Luồng tự động có bảo toàn binding, evidence, idempotency và kết quả qua restart trong lab không? Câu hỏi RCA đúng và khả năng tổng quát chưa được trả lời đầy đủ nếu thiếu independent review hoặc thêm cohort độc lập.')]),
2:('Cơ sở lý thuyết và nghiên cứu liên quan',[
('Biểu diễn log',f'Drain nhận Content theo regex dataset, mask biến động và tìm template qua prefix tree. Semantic embedding dùng local DistilBERT SBERT mean pooling 768 chiều. Tham số được phân loại NUM/IP/HEX/PATH/STR, có key/type embeddings và numeric/CharCNN branches. Đây là mô tả hiện thực tại `{M}Drain.py`, `{M}preprocess/parsing.py`, `{M}preprocess/embeddings.py`, `{M}model.py`, không phải bản khảo sát mọi biến thể Drain/SBERT.'),
('Encoder và học theo episode',f'GKI cộng parameter projection có sigmoid gate vào K; RoPE xoay Q/K; Transformer attention và FFN tạo CLS embedding. Episodic training xây prototype từ support và dùng query labels trong loss. Mã hiện tại tối ưu một encoder chung bằng Adam, không có inner-loop MAML. APCL tăng normal logit ở denominator cho query Anomaly; công thức phải theo `losses.py`, không thay bằng một contrastive loss tổng quát. Xem A05–A08 và `{M}meta_train.py`.'),
('Prototype và phát hiện bất thường',f'Single dùng một normalized mean mỗi lớp. LA-MP giữ Normal centroid, chia Anomaly support thành ≤4 và >4 event nếu mỗi nhóm có ít nhất hai mẫu, rồi lấy max cosine. Query length không dùng để chọn prototype; embedding vẫn có thể chứa tín hiệu padding/length. Nguồn: `{R}pre_final_audit.py`; công thức `eq:prototype-score` và `eq:lamp-score`.'),
('Context, LLM và bằng chứng',f'Cross-service gom các quan sát cùng trace; log của caller về dependency vẫn là quan sát caller. Timestamp và HTTP 502 không tự chứng minh quan hệ cha–con hay root cause. Validator xác minh ID và fact cấu trúc; semantic claim support và causality cần reviewer. Source `{T}app/incident_context.py`, `{T}app/llm_analysis.py`.'),
('Tài liệu tham khảo', 'references.bib chỉ đưa tài liệu cục bộ có tiêu đề và đường dẫn xác minh được. Workspace có liên kết bài báo MeCoLog/OTel/Elastic nhưng chưa lưu đầy đủ metadata tác giả/năm/DOI để kiểm thư mục học thuật. Không tạo DOI hoặc authors suy đoán; danh mục nghiên cứu liên quan của bản báo cáo cuối cần bổ sung nguồn chính thức khi được phép truy cập.')]),
3:('Nghiên cứu hệ thống MeCoLog có sẵn',[
('Cấu trúc và ranh giới baseline',f'Chín file gốc được audit bảo vệ là Drain.py, config.py, dataloader.py, losses.py, meta_test.py, meta_train.py, model.py, parse_log.py và parse_thunderbird.py. `preprocess/` bổ sung pipeline tái lập; `real_smoke_cpu/` chứa archive/local SBERT, training audit, diagnostics, locked feature, protocol và results. T03 giải thích từng file; atlas đầy đủ trong `evidence/SOURCE_ATLAS.md`. Nguồn `{T}tools/audit_research.py` và recovery_preflight.json.'),
('Tiền xử lý thực tế',f'BGL window/stride 20 và nhãn Anomaly nếu có alert line. HDFS gom BlockId, reservoir sampling theo nhãn, loại session có raw line trùng split. Drain fit trên training riêng, transform bằng cây freeze; vocabulary chỉ fit BGL train. NPZ gồm x/y/p_key/p_type/p_val/p_num và metadata. Một số script README như preprocess_hdfs.py và baseline/ không có trong checkout, nên không thể dùng README làm bằng chứng các file đó đã triển khai. Nguồn `{M}preprocess/datasets.py`, `{M}preprocess/__main__.py`, `{M}README.md`.'),
('Thiết lập chạy đã lưu',f'BGL training subset 104 Normal/100 Anomaly; BGL testing 38/14. HDFS subset cũ training 102/102, testing26/26. Checkpoint100episode dùng k_norm2,k_anom2,m_query1, temperature0.07, lr1e-5, seed123, một layer/tám heads/768D. Đây là cấu hình audit thực chạy, khác config.py mặc định 2.000episode và temperature0.2. Nguồn `{R}preprocessed_data/manifest.json`, `{R}baseline100_seed123/training_audit.json`; T04/T06.'),
('Hạn chế ở baseline',f'Model.encode không truyền padding mask dù encoder layer có hỗ trợ; PAD key/type không bảo đảm vector zero và type0 cũng là NUM. Script meta_test.py có I/O top-level, không phù hợp import trực tiếp vào API. Source baseline được bảo vệ bằng fingerprint trong workspace; chưa có đối chiếu authorship upstream đầy đủ. Nguồn `{M}model.py`, `{M}meta_test.py`, `{T}docs/MECOLOG_HANDOFF.md`.')]),
4:('Cải tiến Length-Aware Multi-Prototype',[
('Động cơ và phạm vi thay đổi',f'LA-MP mở rộng một đại diện Anomaly thành tối đa hai đại diện theo độ dài support; vẫn dùng checkpoint baseline100 và centroid Normal như Single. Phân nhóm nhằm giữ hai dạng biểu diễn Anomaly trong thực nghiệm development. Không khẳng định độ dài là nguyên nhân lỗi hoặc LA-MP giải quyết mọi domain. Nguồn `{R}prototype_experiments_seed123/experiment_runs.csv`, `{R}pre_final_audit.py`.'),
('Thuật toán và fallback',f'L2 normalize từng embedding; tính normalized mean theo nhóm. Short có length≤4, long có length>4. Nếu một nhóm dưới hai mẫu thì dùng toàn Anomaly như Single. Query score=max cosine Anomaly−cosine Normal, anomaly nếu>0; không clustering và không route theo query length/label. Boundary4 chọn trên development, đã khóa trước mở final. Source `{R}pre_final_audit_seed123/frozen_protocol.json`; A10, D07/D09.'),
('Protocol so sánh công bằng',f'Mỗi seed1000–1019 dùng PCG64 hoán vị Normal rồi Anomaly, lấy10mẫu/lớp; hai phương pháp cùng support IDs. Query200session cố định và disjoint support. Mean±SD dùng ddof1. Các seed chia sẻ query/checkpoint, nên chỉ đo support sensitivity, không phải retraining hay20datasetđộc lập. Nguồn protocol và final_runs.csv.'),
('Chi phí và triển khai',f'Số cosine/query từ2 lên tối đa3. Với768D float32, sốbyte centroid là2×768×4=6144 và3×768×4=9216; đây là tính từ shape, không đo RAM toàn model. app/prototypes.py đóng gói pure scorer và overlap checks cho tích hợp tương lai; readiness domain Microservices vẫn chặn scoring. Source `{T}app/prototypes.py`, `{T}app/hybrid_detection.py`.'),
('Giới hạn kết luận',f'F1/ROC-AUC tăng trên final nhưng FPR tăng mạnh ở ngưỡng0. Không tuning threshold bằng final, không chọn seed tốt nhất, không suy generalization trên trace Microservices. Báo cả MacroF1 và Precision để tránh chọn metric thuận lợi. Source `{R}final_recovery_seed123/final_summary.json`, `THREATS_TO_VALIDITY.md`.')]),
5:('Phân tích và thiết kế hệ thống mở rộng',[
('Yêu cầu và kiến trúc thực tế',f'Ba app User/Product/Order có PostgreSQL riêng; FastAPI factory dùng chung app/api.py và PostgresRepository. Order GET kiểm User/Product rồi ghi records; không có FK hay transaction xuyên service. Request có W3C trace context, response x-trace-id. Log JSONL đi Filebeat/Elasticsearch/Kibana. Nguồn compose.yaml, app/api.py, app/storage.py, app/telemetry.py; D11–D15/T12–T14.'),
('Luồng phát hiện và phân tích',f'Monitoring poll log, dedup/version/claim bền qua SQLite, gọi Hybrid AUTO. Domain gate chưa đạt nên live dùng RULE_BASED, không MeCoLog score. Context Integration đối chiếu Detection evidence, tạo package canonical/hash. Dispatcher→n8n→Gemini package adapter→validation→Workflow Result→Incident Handoff. Đây là kiến trúc có mã và artifact live; không vẽ Jaeger/Tempo/Kafka hay module đề xuất chưa có. Source `{T}compose.pipeline-gemini.yaml`, `{T}app/hybrid_detection.py`, `{E}pipeline_evaluation_001/results.json`.'),
('Dữ liệu và consistency',f'Ba PostgreSQL dùng bảng records(id uuid,payload jsonb,created_at timestamptz); users thêm unique email case-insensitive. Monitoring SQLite có traces/observed/results; Context và Workflow tables dùng triggers, state/lease và unique keys. Destination Incident SQLite lưu revisions/timeline/status history/receipts cùng transaction; ACK source sau commit nên replay được chặn bằng receipt, không phải transaction phân tán. D13/D30–D33, T14, `{T}app/incident_store.py`.'),
('Trạng thái và ranh giới trách nhiệm', 'Lifecycle OPEN/INVESTIGATING/RESOLVED/CLOSED độc lập analysis status. COMPLETED là workflow đã lưu kết quả; ANALYZED là LLM đưa ra nhận định; VALID_OUTPUT là qua schema/fact checks. Các trạng thái này không chứng minh root cause đúng hoặc sự cố đã khắc phục. Chưa có auto-remediation hoặc human verification operation. Nguồn app/incident_models.py, app/workflow_models.py và app/llm_analysis.py.')]),
6:('Triển khai hệ thống',[
('API và công nghệ',f'T01 tổng hợp version pins và image tags, T12 liệt kê app/worker/hạ tầng, T13 khai triển CRUD factory cho users/products/orders và các API Detection/Context/LLM/Incident/n8n. Khai báo version pin không đồng nghĩa binary đang chạy; chỉ runtime audit có thể xác nhận execution environment. Các endpoint có gate503 vẫn là implemented endpoint, chưa phải scoring đã hoạt động. Nguồn requirements, Dockerfiles, decorator AST và `{T}app/detection_api.py`.'),
('Monitoring và Context',f'Worker lưu cursor, overlap polling, event dedup, trace_version và lease. Cấu hình pipeline đã lưu là poll2s, quiet8s, concurrency1. Context dùng PIT/search_after, giới hạn512rawdocuments; COMPLETE yêu cầu trusted proof và watermark, không suy từ Order completion đơn lẻ. Context package reconcile Detection IDs và giữ hash/namespace/version. Source `{T}app/monitoring_worker.py`, `{T}app/context_store.py`, `{T}app/context_integration_models.py`.'),
('LLM và workflow',f'Prompt hiện tại rca-evidence-v4; provider Gemini dùng JSON schema, thinking MINIMAL và tắt automatic function calling. Development Single/Cross max1200token; package pipeline max2400token và durable generation budget. Export workflow JSON có active=false; bằng chứng Published live nằm ở receipt/ảnh, không trong file export. Source `{T}app/llm_provider.py`, `{T}app/gemini_package_api.py`, `{T}workflows/detection-gemini-incident.json`, `{E}pipeline_runtime_001.json`.'),
('Evidence Validation và vận hành Incident',f'Preflight kiểm scope/trace/IDs/timestamps, project allowlist. Postflight so exact message/status/dependency fields, service của suspected cause và grounded references. Nhận định vẫn mang CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW. Incident dựa eligible anomalies, tạo trước analysis trong live campaign, giữ revisions và dashboard projection. Không nêu secret thực tế trong báo cáo, không đưa .env, token, raw Authorization vào Overleaf.'),
('Minh chứng giao diện và terminal', 'Dùng SCREENSHOT_GUIDE.md và các ảnh đã lưu được sao chép byte-identical. Không gọi API hay start Docker để tạo hình mới trong nhiệm vụ này. Ảnh dài nên người viết chọn vùng cần đọc khi dàn trang; không gắn ảnh scenario Gemini cũ thành ảnh pipeline tự động mới.')]),
7:('Xây dựng Benchmark và phương pháp đánh giá',[
('A — Benchmark phương pháp',f'BGL source checkpoint100episode; HDFS development/final support pools40và query200mỗi split, disjoint theo BlockId/rawline. Protocol khóa seed1000–1019, shots10/lớp, boundary4,min_cluster2,threshold0. Kết quả final lấy recovery do lần đầu lỗi NumPy int32 serialization; bảo toàn incident trail và không tuning sau final. Nguồn `{R}pre_final_audit_seed123/frozen_protocol.json`, `{R}final_evaluation_locked_seed123/incident.json`, `{R}final_recovery_seed123/recovery_manifest.json`.'),
('B — Benchmark LLM',f'Coho rt development có5cấu hình×2repetitions=10case,2Normal/8fault,20Single/Crossslots. Snapshot pairing SAME_TRACE_ORDER_PROJECTION, SingleUNKNOWN/CrossPARTIAL. Freeze giữ byte của snapshot/reference/scoring protocol nhưng reference labels đều DERIVED_UNVERIFIED; independently_verified0 và formal split BLOCKED_PROTOCOL_MISMATCH. Run hiện có được ghi DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK. Nguồn `{E}benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json`, `{E}benchmark_7a8/benchmark_lock_readiness.json`.'),
('Scoring LLM và mẫu số',f'Primary là mean paired Cross−Single exact RCA trên fault pair hai output valid ANALYZED và reference resolved; exact cần mechanism/root service/evidence đúng. Sensitivity báo exact/8faultplanned, các outcome ngoài correct tính0; primary null nếu không có scorable pair. Evidence support và unsupported claim rate cần claim-level review. Abstention, provider failure, invalid, missing và Normal false attribution báo riêng. Không tạo quality score từ validator hay trạng thái ANALYZED. Nguồn `{E}benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json`.'),
('C — Benchmark hệ thống',f'Local campaign pipeline_evaluation_001 có1Normal+4fault Processing/Database/Timeout/Cascade, riêng mẫu số5business trace. Phép đo gồm detection match, package reconciliation, incident/report counts, timestamp latency, replay/restart generation counts và6resource snapshots. Scenario Unavailable/Retry có collection evidence khác nhưng không tự đưa vào campaign5ca. Full isolated Stage9.7 cũ còn PREPARATION_ONLY và planhash lệch; không dùng local campaign thay toàn bộ acceptance plan cũ. Nguồn `{E}pipeline_evaluation_001/plan.json`, `{E}system_e2e_9_7/limitations.json`.'),
('Khả năng tái lập và integrity', 'Phải phân biệt hash khóa byte với canonical lock hash, code hiện tại với code tại lúc chạy và kết quả descriptive với formal comparability. evidence/historical_integrity_checks.csv giữ cả mismatch; không sửa source/protocol để làm PASS. Không rerun HDFS final hoặc live LLM để lấp bằng chứng trong quá trình tạo tài nguyên.')]),
8:('Kết quả thực nghiệm và thảo luận',[
('Kết quả HDFS',f'Từ8.000predictions/40run đã lưu, tính lại confusion counts, Precision/Recall/F1/MacroF1/AUC/AP/FPR khớp toàn bộ. Single→LA-MP: BinaryF1 0,6473→0,7897; ROC-AUC0,6104→0,9116; AP0,7479→0,9363; Recall0,4900→0,8675. Precision giảm0,9603→0,7347 và FPR tăng2,65%→34,15%. Mean±SD chi tiết T08/C03–C06, source `{R}final_recovery_seed123/final_predictions.csv`.'),
('Theo seed và độ dài',f'F1/AUC cải thiện20/20cặpseed; MacroF1 giảm9/20seed dù mean tăng0,7152→0,7566. LA-MP F1SD0,0891 lớn hơn Single0,0256; không mô tả là ổn định hơn trên mọi metric. Recall tăng rõ ở Anomaly20–29events; đây là hậu kiểm, không điều chỉnh boundary. C07–C14, T09–T11. Querylengthkhôngrouteprototype; source pre_final_audit.py.'),
('Domain shift',f'Pilot14trace/62event có638/700paddingvịtrí, HDFSreplay62/62fallback và58/58keyOOV. Catalogpositional giảmkeyOOV0/58 nhưng không chứng minh ý nghĩa tham số tương đương BGL. Bản split development/evaluation thiếu Normal, support không đủ Anomaly dài, toàn14snapshotpartial. Vì vậy MeCoLog NOT_READY_FOR_SCORING là điều kiện đúng với bằng chứng. Source `{E}micro_compatibility_seed123.json`, C15/C16.'),
('LLM Single/Cross development',f'20/20slot có output hợp lệ,25APIattempts/5retries. SingleANALYZED2/10 vàCross6/10; insufficient8/10 và4/10. Medianlatencyattemptcuối3212,57ms/3681,42ms; Singleinput/output7656/7270token, Cross10152/9256token. Các số này mô tả output và tài nguyên của run, không phải RCA Accuracy. 19/20cówarningreview. Chưa có ESR/UCR/qualityscoređộc lập hoặc billingcost. Source `{T}docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`, C18/C19/C21/C22.'),
('Hệ thống tổng thể local live',f'Detection match5/5; Normal0incident/0generation;4fault4incident/4reporthợp lệ/4workflowCOMPLETED. RCA3ANALYZED/1INSUFFICIENT, suspectedservicekhớpnhãnscenario2/4fault. Timeout chọnOrder trong khiProductgâychậm: model nhận diện caller symptom, chưa đúng root service của scenario. Report latency28,875–45,492s tính từ Ordercompletion, clocks chưa hiệu chuẩn. Replay/restart giữ4generation. Source `{E}pipeline_evaluation_001/summary.json`; C23–C25/T26.'),
('Giới hạn suy luận', 'Chỉ một mẫu mỗi scenario trong local E2E, bốn fault RCA chưa được chấm độc lập. Resource samples rời rạc và Kibana tạm dừng khi đo. Không gọi service-match2/4 là exact RCA accuracy. Không cộng test counts giữa suite chồng lấn. Hash source LLM theo plan cũ và một số run không khớp checkout hiện tại, do đó không tuyên bố reproducibility formal đầy đủ; xem VERIFICATION_REPORT.md.')]),
9:('Kết luận và hướng phát triển',[
('Kết quả đạt được', 'Bộ tài nguyên xác lập ba đóng góp có ranh giới: khảo sát baseline MeCoLog, cải tiến LA-MP ở inference và hệ thống tự động Microservices với rules/LLM/Incident. LA-MP cải thiện ranking và Recall trên HDFS subset đã khóa, kèm chi phí FPR. Luồng AUTO fallback Rule-based đã có artifact live từ log tới dashboard, giữ evidence binding và idempotency trong phạm vi lab.'),
('Các mục chưa hoàn thành', 'MeCoLog Microservices scoring chưa được domain validation/approved support protocol; model-ready routing mới được test double. LLM formal benchmark chưa có independent ground-truth/claim scoring; Stage9.7 isolated campaign chưa có full live acceptance và plan hash còn lệch. OpenAI real provider chưa có live evidence. Human verification và automatic remediation chưa được triển khai. Xem T27/T29 và SYSTEM_STATUS_MATRIX.md.'),
('Hướng phát triển có căn cứ', 'Trước hết xác minh độc lập nhãn/reference/grouping và claim support, giữ run development khỏi blind benchmark. Xây cohort support/development/evaluation Microservices có đủ lớp và cơ chế độc lập, đánh giá biểu diễn/padding/domain trước mở scoring. Thử calibration threshold trên development mới để nghiên cứu trade-off FPR, không chỉnh HDFS final. Mở rộng E2E độc lập cho lỗi context/provider/infrastructure, đo clock offset và resource liên tục. Mọi kiến trúc mới nếu đưa vào tương lai phải ghi Proposed Architecture, không ghép vào sơ đồ actual.'),
('Tính minh bạch', 'Giữ sự cố final serialization/recovery và mismatch integrity trong phần tái lập; báo đúng NOT_AVAILABLE/NOT_TESTED_LIVE. Các tài nguyên được tạo từ dữ liệu lưu sẵn; không thay source, checkpoint, dataset, labels hay protocol và không thực thi hệ thống hoặc API ngoài. Nguồn ràng buộc: SOURCE_BASELINE.sha256, ASSET_MANIFEST.sha256, VERIFICATION_REPORT.md.')])}

def chapters(figures,tables):
    equations={2:['eq:parameter-number','eq:gki','eq:rope','eq:apcl','eq:prototype-score'],3:['eq:apcl','eq:prototype-score'],4:['eq:centroid','eq:lamp-partition','eq:lamp-score'],5:['eq:context-hash'],6:['eq:context-hash'],7:['eq:precision','eq:recall','eq:f1','eq:fpr'],8:['eq:f1','eq:fpr']}
    algs=read('report_assets/evidence/algorithms_catalog.json')
    alg_map={2:list(range(2,10)),3:[1,2,3,4,5,6,7,8,9],4:[9,10],5:[11,12,13,14,15,16,17,18],6:list(range(11,19)),7:[10,14,15,16],8:[10,15,16]}
    for n,(title,sections) in CHAPTERS.items():
        text=f'# Chương {n}. {title}\n\nTài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.\n'
        for heading,body in sections:text+='\n## '+heading+'\n\n'+body+'\n'
        f=[r for r in figures if r['chapter']==n]
        if n==1:f+=[r for r in figures if r['id'] in {'D10','D27'}]
        if n==9:f+=[r for r in figures if r['id'] in {'D08','D11'}]
        text+='\n## Danh sách hình\n\n'+mdtable([{'Mã':r['id'],'Hình':r['title'],'File vector':r['kind']+'/'+r['stem']+'.pdf','Label':r['label']} for r in f])
        tt=[r for r in tables if r['chapter']==n]
        if n in {1,4,9}:tt+=[r for r in tables if r['id'] in {1:{'T27'},4:{'T08','T10','T11'},9:{'T28'}}[n]]
        text+='\n## Danh sách bảng\n\n'+mdtable([{'Mã':r['id'],'Bảng':r['title'],'LaTeX':'tables/'+r['stem']+'.tex','Label':r['label']} for r in tt])
        text+='\n## Công thức và thuật toán\n\n'+('Các nhãn công thức: '+', '.join('`'+x+'`' for x in equations.get(n,[]))+'.\n' if equations.get(n) else 'Chương này không cần thêm công thức ngoài phần dẫn chiếu.\n')
        for k in alg_map.get(n,[]):
            a=algs[k-1];text+=f'- `{a["id"]}`: [{a["title"]}](../algorithms/{a["stem"]}.md).\n'
        sources=sorted(set(s for a in f+tt for s in a['sources']))
        text+='\n## Nguồn bằng chứng và phạm vi xác minh\n\n'+''.join(f'- `{s}`\n' for s in sources)+'\nCác đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.\n'
        # Repair a few report-facing typography artifacts in prose only.
        text=text.replace('Coho rt','Cohort').replace('20datasetđộc lập','20 dataset độc lập').replace('Querylengthkhôngrouteprototype','Độ dài query không được dùng để route prototype')
        put(f'chapters/chapter{n:02d}.md',text)
    put('REPORT_CONTENT.md','# Bộ nội dung phục vụ báo cáo\n\n'+''.join(f'- [Chương {n}: {t}](chapters/chapter{n:02d}.md)\n' for n,(t,_) in CHAPTERS.items())+'\n'+''.join((OUT/f'chapters/chapter{n:02d}.md').read_text(encoding='utf-8')+'\n\n---\n\n' for n in CHAPTERS))

def latex_files(figures,tables):
    eq=r'''% Các công thức đối chiếu trực tiếp mã; compile XeLaTeX.
% model.py / preprocess/parameters.py
\begin{equation}\label{eq:parameter-number}
g(v)=\operatorname{sign}(v)\log(1+|v|).
\end{equation}
\begin{equation}\label{eq:gki}
K=W_Kx+b_K+\sigma(W_gp+b_g)\odot\operatorname{LN}(W_pp+b_p).
\end{equation}
\begin{equation}\label{eq:rope}
R_t(q)=q\odot\cos\phi_t+\operatorname{rotateHalf}(q)\odot\sin\phi_t,
\quad \phi_{t,j}=t\,10000^{-2j/d_h}.
\end{equation}
% losses.py:asymmetric_prototype_contrastive_loss
\begin{equation}\label{eq:apcl}
\begin{aligned}
a_q&=z_q^\top c_N,\quad b_q=z_q^\top c_A,\\
\delta_q&=\lambda\mathbf1_{\{y_q=1\}}\max(0,a_q),\\
\mathcal L&=-\frac1{|Q|}\sum_{q\in Q}\Bigg[
\frac{\mathbf1_{\{y_q=0\}}a_q+\mathbf1_{\{y_q=1\}}b_q}{\tau}\\
&\hspace{28mm}-\log\!\left(e^{(a_q+\delta_q)/\tau}+e^{b_q/\tau}\right)\Bigg].
\end{aligned}
\end{equation}
% real_smoke_cpu/pre_final_audit.py:unit_mean / anomaly_partition / score
\begin{equation}\label{eq:centroid}
z_i=\frac{f_\theta(x_i,p_i)}{\|f_\theta(x_i,p_i)\|_2},\qquad
c(S)=\frac{|S|^{-1}\sum_{i\in S}z_i}{\left\||S|^{-1}\sum_{i\in S}z_i\right\|_2}.
\end{equation}
\begin{equation}\label{eq:prototype-score}
s_{\mathrm{single}}(z)=z^\top c(A)-z^\top c(N),\quad\widehat y=\mathbf1_{\{s>0\}}.
\end{equation}
\begin{equation}\label{eq:lamp-partition}
\begin{aligned}
A_s&=\{i\in A:\ell_i\le4\},\quad A_l=\{i\in A:\ell_i>4\},\\
\mathcal G&=\begin{cases}\{A_s,A_l\},&\min(|A_s|,|A_l|)\ge2,\\\{A\},&\text{ngược lại.}\end{cases}
\end{aligned}
\end{equation}
\begin{equation}\label{eq:lamp-score}
s_{\mathrm{LA\text{-}MP}}(z)=\max_{G\in\mathcal G}z^\top c(G)-z^\top c(N).
\end{equation}
% Context integration models: canonical/digest
\begin{equation}\label{eq:context-hash}
h=\operatorname{SHA256}\bigl(\operatorname{CanonicalJSON}(\text{context payload})\bigr).
\end{equation}
% Saved binary metrics, positive class=Anomaly. Zero division follows source convention.
\begin{equation}\label{eq:precision}P=\frac{TP}{TP+FP}.\end{equation}
\begin{equation}\label{eq:recall}R=\frac{TP}{TP+FN}.\end{equation}
\begin{equation}\label{eq:f1}F_1=\frac{2TP}{2TP+FP+FN}.\end{equation}
\begin{equation}\label{eq:fpr}\operatorname{FPR}=\frac{FP}{FP+TN}.\end{equation}
'''
    put('latex/equations.tex',eq)
    ft='% Place at project root: input latex/figures.tex. Files use report_assets root paths.\n'
    for f in figures:
        tex='\\begin{figure}[p]\n\\centering\n\\includegraphics[width=\\linewidth,height=0.82\\textheight,keepaspectratio]{'+f['kind']+'/'+f['stem']+'.pdf}\n\\caption{'+latex(f['caption'])+r'}\label{'+f['label']+'}\n\\end{figure}\n'
        put('latex/figure_'+f['id'].lower()+'.tex',tex);ft+='\\input{latex/figure_'+f['id'].lower()+'.tex}\n'
    put('latex/figures.tex',ft)
    put('latex/tables.tex','% Longtables are not inside table floats.\n'+''.join('\\input{tables/'+t['stem']+'.tex}\n' for t in tables))
    put('latex/references.bib',r'''% Verified LOCAL project document titles; no invented scholarly authors/DOI.
% These entries are internal technical sources, not substitutes for peer-reviewed literature.
@misc{mecolog_local,
  title = {MecoLog},
  howpublished = {README của mã nguồn kế thừa},
  note = {Workspace: tuanmartin-MeCoLog-8c446ac/README.md; xác minh nội dung cục bộ ngày 29-11-2026}
}
@misc{mecolog_handoff,
  title = {Khảo sát MeCoLog và ranh giới tích hợp},
  howpublished = {Tài liệu kỹ thuật dự án},
  note = {thesis-log-anomaly/docs/MECOLOG\_HANDOFF.md}
}
@misc{locked_hdfs_protocol,
  title = {Đặc tả khóa trước final},
  howpublished = {Protocol thực nghiệm cục bộ},
  note = {real\_smoke\_cpu/pre\_final\_audit\_seed123/PROTOCOL.md; JSON lock SHA-256 trong evidence}
}
@misc{llm_scoring_protocol,
  title = {Scoring trước output 7A.8R},
  howpublished = {Tài liệu protocol dự án},
  note = {thesis-log-anomaly/docs/BENCHMARK\_7A8R\_SCORING\_PROTOCOL.md}
}
@misc{automatic_pipeline_local,
  title = {Luồng tự động và đánh giá local ngày 29/11/2026},
  howpublished = {Báo cáo kiểm chứng kỹ thuật dự án},
  note = {thesis-log-anomaly/docs/AUTOMATIC\_PIPELINE\_EVALUATION.md}
}
''')
    put('latex/preamble.tex',r'''\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}
\usepackage[english,vietnamese]{babel}
\usepackage[a4paper,margin=20mm]{geometry}
\usepackage{graphicx,amsmath,amssymb,booktabs,longtable,tabularx,array,ragged2e}
\usepackage{algorithm,algpseudocode}
\usepackage{xurl}
\usepackage[unicode,hidelinks]{hyperref}
\usepackage{microtype}
\setlength{\emergencystretch}{3em}
\urlstyle{same}
\newcommand{\NA}{\texttt{NOT\_AVAILABLE}}
''')
    put('latex/example_main.tex',r'''% Upload contents of report_assets as Overleaf project root. Compiler: XeLaTeX.
\documentclass[12pt,a4paper]{article}
\input{latex/preamble.tex}
\title{Tài nguyên báo cáo MeCoLog và hệ thống mở rộng}
\author{}
\date{}
\begin{document}
\maketitle
\tableofcontents
\section{Ví dụ tham chiếu}
Kiến trúc kế thừa ở Hình~\ref{fig:mecolog-architecture},
kiến trúc mở rộng ở Hình~\ref{fig:extended-architecture},
benchmark ở Hình~\ref{fig:benchmark-pipeline}.
Kết quả ở Bảng~\ref{tab:experiment-results}; API ở Bảng~\ref{tab:api-endpoints}.
Score baseline ở công thức~\eqref{eq:prototype-score}.
Nguồn nội bộ: \cite{mecolog_local,mecolog_handoff,locked_hdfs_protocol,llm_scoring_protocol,automatic_pipeline_local}.
\section{Công thức}
\input{latex/equations.tex}
\clearpage
\section{Hình minh họa}
\input{latex/figures.tex}
\clearpage
\section{Bảng biểu}
\input{latex/tables.tex}
\clearpage
\section{Pseudocode}
\input{latex/algorithms.tex}
\clearpage
\bibliographystyle{plain}
\bibliography{latex/references}
\end{document}
''')
    put('latex/README.md','# Sử dụng trên Overleaf\n\n1. Upload nội dung report_assets hoặc OVERLEAF_PACKAGE.zip để diagrams/, charts/, tables/, algorithms/, latex/ nằm ở project root.\n2. Chọn compiler **XeLaTeX**, main document **latex/example_main.tex**; root path vẫn là project root, không phải thư mục latex.\n3. Nếu ghép vào mẫu trường, chỉ lấy những package chưa có từ preamble.tex; không khai geometry/font lại khi mẫu trường đã quy định.\n4. Chèn từng `\\input{latex/figure_d01.tex}` hoặc `\\input{tables/08_experiment_results.tex}` tại chương tương ứng. `figures.tex` và `tables.tex` là catalog tổng hợp, không cần đưa tất cả vào nội dung chính.\n5. Ưu tiên PDF vector; PNG300DPI là fallback. Dùng width=\\linewidth và keepaspectratio.\n6. Bảng dài dùng longtable, độ rộng cột đã chia theo linewidth; không đặt longtable trong table/resizebox. API/schema có thể đưa phụ lục và cần kiểm dàn trang bằng mẫu trường.\n7. Không dùng cùng một label hoặc input cùng công thức ở nhiều chương. references.bib chỉ có nguồn nội bộ có metadata xác minh cục bộ; cần bổ sung bài báo chính thức trước bản báo cáo học thuật cuối.\n8. Không có TeX compiler trong runtime hiện tại: đã kiểm cấu trúc và paths, chưa compile XeLaTeX; Overleaf compile là bước kiểm tra còn lại.\n')

def source_atlas():
    inventory=read('report_assets/evidence/workspace_inventory.json');symbols=read('report_assets/evidence/source_symbols.json')
    grouped={}
    for s in symbols:grouped.setdefault(s['path'],[]).append(s)
    atlas='# Atlas mã nguồn đã đọc\n\nMọi file văn bản công khai trong inventory được đọc hết bởi audit_workspace.py; atlas AST không thay cho kiểm thử thực thi. Không import app, không nạp checkpoint.\n'
    for p,group in grouped.items():
        atlas+='\n## '+p+'\n\n'+mdtable([{'Symbol':s['symbol'],'Loại':s['type'],'Dòng':f"{s['start']}-{s['end']}",'Docstring':s['doc'][:300]} for s in group])
    put('evidence/SOURCE_ATLAS.md',atlas)
    roots=['tuanmartin-MeCoLog-8c446ac','thesis-log-anomaly','pictures'];lines=['# Cấu trúc thư mục workspace','', 'Cây tổng hợp từ inventory, không bao gồm .git/.venv/node_modules/__pycache__.','']
    for root in roots:
        counts=Counter('/'.join(r['path'].split('/')[:3]) if len(r['path'].split('/'))>2 else r['path'] for r in inventory if r['path'].startswith(root+'/'))
        lines+=['## '+root,'','```text']+[f'{k}  ({v} file)' for k,v in sorted(counts.items())]+['```','']
    put('evidence/DIRECTORY_TREE.md','\n'.join(lines))
    survey='# Khảo sát hệ thống thực tế\n\n'+''.join(f'- **{a}**: {c}; offline/mock: {d}; live: {e}. Nguồn `{f}`.\n' for a,b,c,d,e,f in STATUS)
    survey+='\n## Nguồn trích xuất chi tiết\n\n- DIRECTORY_TREE.md: cây thư mục.\n- SOURCE_ATLAS.md / source_symbols.json: tất cả Python module, hàm và phạm vi dòng.\n- api_routes.json và T13: endpoints (bao gồm factory CRUD và inherited Gemini package routes).\n- sql_schema.json / schema_complete.sql / T14: database schema.\n- data_inventory.json: JSON/CSV/NPZ schemas/counts, archive members.\n- document_index.json: tài liệu và cảnh báo theo thời điểm.\n- T01/T02: công nghệ/version/environment.\n- algorithms/: input/output/quy trình/công thức/pseudocode/ví dụ/hạn chế.\n\n## Phạm vi đọc\n\nĐã đọc toàn bộ văn bản công khai trong inventory và parse AST/JSON/CSV/JSONL/NPZ. ZIP chỉ lập member index; checkpoint, weights và ảnh không được diễn giải như source, chỉ băm byte hoặc QA ảnh chọn lọc. Không nạp checkpoint/deserialization pickle; không giải nén/quét lại toàn raw archive HDFS/BGL vì báo cáo dựa dữ liệu subset/results đã lưu. .env thực và môi trường phụ thuộc được loại khỏi nội dung công bố. Đây là giới hạn khảo sát được công bố, không khẳng định từng byte nhị phân đã được hiểu ngữ nghĩa.\n'
    put('evidence/SYSTEM_SURVEY.md',survey)

def benchmark_summary():
    put('BENCHMARK_SUMMARY.md',f'''# Tổng hợp Benchmark A / B / C

| Nhóm | Artifact chính | Kết quả có thật | Phạm vi / trạng thái |
|---|---|---|---|
| A — Phát hiện | `{R}final_recovery_seed123/` | 40 run, 8.000 predictions; F1 0,6473→0,7897; AUC 0,6104→0,9116; FPR 2,65%→34,15% | OFFLINE_LOCKED_FINAL_RECOVERY; query200 chung; train checkpoint1 |
| B — LLM | `{E}benchmark_7a8r_v4_development_timeout_retry_run_001/` | 10 cặp/20 valid output; 25 attempts/5 retries; ANALYZED Single2/Cross6 | DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK; labels DERIVED_UNVERIFIED; accuracy/ESR/UCR NOT_AVAILABLE |
| C — Hệ thống | `{E}pipeline_evaluation_001/` | 5/5 detection match; 4 incident/4 report; replay/restart giữ4generation | LOCAL_AUTOMATIC_PIPELINE_EVALUATION; real Gemini; RCA independent review chưa có |

## A. Protocol phát hiện

Checkpoint meta-train BGL100episode seed123; HDFS có support40 và query200 cho mỗi split development/final. Lấy10Normal+10Anomaly theo20seed1000–1019, PCG64 Normal permutation trước Anomaly. Hai phương pháp cùng IDs/checkpoint/query/threshold0; boundary4/mincluster2 chọn trước final. Query labels chỉ phục vụ scoring metric. Mean±SD dùng ddof1. Không rerun final trong nhiệm vụ này.

Lần final đầu lỗi serialize NumPy int32 khi lưu artifact; không có metrics được xác minh từ run đó. Recovery giữ protocol/model/scorer/data, chỉ wrapper serialization và output directory, cung cấp dữ liệu báo cáo hiện có. Nguồn: frozen_protocol.json, FINAL_REPORT.md, recovery_manifest.json và final_predictions.csv. Bộ tài nguyên tính lại metrics từ predictions, không model inference.

## B. LLM paired evaluation

5 cấu hình ×2repetitions=10case;2Normal/8fault;20Single/Cross slots. Pairing cùng trace/cutoff; Single là Order projection. Reference có mechanism/service/handling/group và evidence từ lab fault/runtime, trạng thái DERIVED_UNVERIFIED, independently_verified0. Exploratory freeze chỉ bảo toàn byte. Formal lock còn BLOCKED_PROTOCOL_MISMATCH và blind_eligible/verified_ground_truth/verified_groups đều0. 8fault executions không phải8cấu hình độc lập.

Primary: mean paired Cross−Single exact RCA trên fault pair hai output valid ANALYZED và reference resolved. Exact cần mechanism/service/evidence; partial tính0. Sensitivity: exact/8plannedfaults, abstention/providerfailure/invalid/missing/unresolved tính không thành công. Khi scorable denominator0 thì metric null, không gán0 cho primary.

Thực chạy development dùng Gemini gemini-3.1-flash-lite,promptv4,maxoutput1200. 20/20VALID_OUTPUT; SingleANALYZED2/10,Cross6/10. Median final-valid-attempt latency3212,5725ms/3681,421ms; input7656/10152,output7270/9256. Token/latency này chỉ output cuối; không phải tổng billing hoặc E2E. 19/20có cảnh báo human review. Quality accuracy/ESR/UCR chưa có independent review; cost NOT_AVAILABLE. Các mock artifacts ở llm_mock_verification.json phải tách khỏi Gemini thật.

## C. End-to-End

Năm trace nghiệp vụ: Normal201,Processing500,Database503,Timeout504,Cascade502. AUTO tất cả fallbackRULE_BASED với DOMAIN_NOT_VALIDATED. Detection khớp5/5; Normal0incident/0generation;4fault có4ContextPackageMATCHED,4workflowCOMPLETED,4incident và4Gemini report hợp lệ. RCA3ANALYZED/1abstain; suspectedservice trùng nhãn lab2/4, chưa phải exactRCAaccuracy độc lập.

Report lưu sau28,875–45,492s từ Ordercompletion; có ingestion/poll/queue và clockuncalibrated. Replay vàrestart giữ4generation. Resource có6snapshot, khôngcontinuouspeak. Scenario Unavailable/Retry có artifacts riêng từ collection/scenario, không thuộc5businesscases trong campaign này. Full Stage9.7isolatedcampaign làPREPARATION_ONLY và planhash lệch. Không quy đồng hai campaign.

## Integrity và điều kiện dùng số liệu

Xem `evidence/historical_integrity_summary.json`: giữ nguyên mismatch code LLM theo freeze cũ/development, plan Stage9.7 và raw smoke capture. Những phạm vi đó không được trình bày như formal reproducibility đã đạt. Số liệu HDFS được băm đối chiếu và metrics tính lại riêng; live pipeline có plan/source hash của campaign riêng. Bộ asset có checksum riêng không thay thế kiểm tra nguồn cũ.
''')

def screenshot_guide():
    (OUT/'screenshots').mkdir(parents=True,exist_ok=True)
    selected=[('S09','pictures/monitoring dashboard.png','Monitoring Dashboard ELK','Dashboard monitoring đã lưu; lưu ý cửa sổ thời gian trong ảnh.'),('S10','pictures/monitoring-03-trace-discover.png','Trace cascade trên Kibana','Log cùng trace: User200,Product503,Order502; thứ tự hiển thị giảm dần theo thời gian.'),('S13','pictures/automatic-pipeline/01-n8n-detection-gemini.jpg','Workflow Detection Gemini Published','Workflow tự động đã Published trong artifact ảnh; file export source vẫn active=false.'),('S14','pictures/automatic-pipeline/02-automatic-incidents.jpg','Bốn incident tự động','Dashboard Gemini có bốn incident tự động; đây là campaign local pipeline.'),('S15','pictures/automatic-pipeline/03-database-analysis.jpg','Gemini phân tích database fault','Báo cáo database có cause dự kiến Order, warnings và giới hạn completeness.'),('S16','pictures/automatic-pipeline/04-database-evidence.jpg','Evidence database fault','Timeline có database_connection_failed và Order503; không chứng minh DB thật dừng.'),('S17','pictures/automatic-pipeline/05-timeout-review-required.jpg','Timeout cần review','Ca timeout model chọn Order trong khi fault gây chậm ở Product; cần review root service.'),('S18','pictures/incident-gemini/02-cascade-single-cross.jpg','Single/Cross scenario Gemini','Ảnh scenario Gemini khác campaign automatic pipeline; Single thiếu evidence, Cross có phân tích.'),('S19','pictures/incident-gemini/03-cascade-gemini-analysis.jpg','Nhận định cascade scenario','Nhận định Product liên quan Order; không dùng status để khẳng định causal accuracy.'),('S20','pictures/incident-gemini/04-cascade-evidence.jpg','Evidence cascade scenario','Product503 và Orderdependency502 cùng trace trong ảnh đã lưu.'),('S21','pictures/incident-gemini/05-single-missing-evidence.jpg','Single-service insufficient evidence','Ảnh cho thấy model từ chối kết luận khi scope hạn chế.'),('S22','pictures/incident-gemini/06-normal-no-cause.jpg','Normal không gán root cause','Scenario Normal có suspectedcause null trong ảnh lịch sử.'),('S23','pictures/incident-gemini/07-timeout-validation-failed.jpg','Output không qua validation','Giữ VALIDATION_FAILED như bằng chứng lỗi, không che giấu để chọn kết quả thuận lợi.')]
    copied=[]
    for sid,path,title,caption in selected:
        src=ROOT/path;dest=OUT/'screenshots'/f'{sid}_{src.name.replace(" ","_")}'
        shutil.copyfile(src,dest)
        h=hashlib.sha256(src.read_bytes()).hexdigest()
        copied.append({'id':sid,'title':title,'file':dest.relative_to(OUT).as_posix(),'source':path,'sha256':h,'caption':caption,'status':'SAVED_ORIGINAL_BYTE_IDENTICAL; VISUAL_REVIEWED; NO_NEW_CAPTURE'})
    dump('evidence/screenshots_catalog.json',copied)
    guide='''# Hướng dẫn chụp màn hình phục vụ báo cáo

Các lệnh bên dưới dành cho người dùng thao tác sau khi tự cho phép. Nhiệm vụ tạo tài nguyên **không chạy các lệnh start, collection, fault hay API**. Ưu tiên mở artifact đã lưu; URL chỉ dùng khi stack đang chạy và người dùng quyết định truy cập. Không bấm Execute workflow, Send POST nghiệp vụ, Activate fault, start Docker hoặc nút gọi Gemini để chụp lại.

Thư mục chạy lệnh PowerShell là workspace root. Đường dẫn tuyệt đối dùng trong phần mở file để tránh nhầm project. Các command artifact là chỉ đọc. Ảnh chụp không có trong workspace phải chụp thật; không dùng sơ đồ dựng thay screenshot.

## Ảnh đã lưu có thể dùng ngay

'''+mdtable([{'Mã':r['id'],'Tên hình':r['title'],'File trong bộ tài nguyên':r['file'],'Nguồn gốc':r['source']} for r in copied])
    tasks=[
      ('S01','Cấu trúc hai project','Chương3,3.1','VS Code',str(ROOT),f'code --reuse-window "{ROOT}"','Mở Explorer; mở hai thư mục dự án; thu gọn data/weights để thấy module.','MeCoLog gốc,preprocess,real_smoke_cpu,app,services,docs,experiments.','Cấu trúc mã nguồn hệ thống MeCoLog kế thừa và Microservices mở rộng.','S01_workspace_structure.png','VS Code có sẵn; không mở .env.','Che tên người dùng/path cá nhân nếu cần; không mở secret.','MANUAL_REQUIRED'),
      ('S02','Encoder GKI/RoPE','Chương3,3.3','VS Code',M+'model.py',f'code --reuse-window --goto "{ROOT/M}model.py:177"','MởParamAwareEncoderLayer.forward vàModel.encode; dùng line numbers.','GKI trướcRoPE; attention; CLS; không có padding mask được truyền.','Cài đặt GKI và RoPE trong Encoder MeCoLog kế thừa.','S02_encoder_code.png','Không sửa file; chọn đoạn theo source_symbols.json.','Không hiện terminal env.','MANUAL_REQUIRED'),
      ('S03','Thuật toán LA-MP','Chương4,4.2','VS Code',R+'pre_final_audit.py',f'code --reuse-window --goto "{ROOT/R}pre_final_audit.py:32"','Mở anomaly_partition/unit_mean/score; giữ source readonly.','BOUNDARY4,MIN_CLUSTER2,maxcosine; query không route theo length.','Cài đặt phân nhóm Anomaly support và chấm điểm LA-MP.','S03_lamp_code.png','Không chạy runner hoặc mở lại final evaluation.','Không cần hiện IDs/hash đầy đủ.','MANUAL_REQUIRED'),
      ('S04','Kết quả HDFS đã lưu','Chương8,8.1','Terminal',R+'final_recovery_seed123/final_runs.csv',f'Import-Csv -LiteralPath "{ROOT/R}final_recovery_seed123/final_runs.csv" | Select-Object seed,method,binary_f1,roc_auc,fpr | Format-Table -AutoSize','Chỉ đọcCSV; có thể thêmGet-Contentthesis_results/RESULTS_TABLES.md.','Tên file,recovery,20seed,hai phương pháp vàFPR.','Kết quả so sánh Single-Prototype và LA-MP từ artifact final recovery đã lưu.','S04_saved_final_metrics.png','Có artifact; không rerun final.','Che thông tin cá nhân trong prompt terminal.','MANUAL_REQUIRED'),
      ('S05','Container và trạng thái dịch vụ','Chương6,6.1','Docker Desktop','Containers hiện có','docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"','Chỉ khiDockerđãchạy: mởContainers; không bấmStart; nếu đãdừng thì dùngdocsảnhlịch sử nếu có.','Service/DB/ELK/n8n vàstatus tại thời điểm chụp.','Các container của môi trường lab tại thời điểm quan sát.','S05_docker_containers.png','Docker daemon đang hoạt động do người dùng; không khởi động trong nhiệm vụ này.','Không mở Environment/Inspect cópassword/token.','MANUAL_REQUIRED'),
      ('S06','API nghiệp vụ ở Postman','Chương6,6.2','Postman','http://127.0.0.1:8013/docs',f'Get-Content -LiteralPath "{ROOT/T}docs/VERIFICATION.md" -Encoding utf8','Mở collection/request đã có; ưu tiên history response đã lưu; không Send POST mới.','HTTP201Order,x-trace-id,requestschema vàresponse đã thực thi.','Minh chứng API Order và trace ID của một request đã lưu.','S06_postman_order_history.png','Có Postman history hoặc session sẵn; chưa có export Postman trong workspace thì ghi thiếu.','CheAuthorization,cookie,email/UUIDcá nhân; chỉ hiện dữ liệu lab.','MANUAL_REQUIRED'),
      ('S07','Hybrid fallback','Chương6,6.3','Terminal',E+'pipeline_evaluation_001/summary.json',f'$r = Get-Content -Raw -Encoding utf8 -LiteralPath "{ROOT/E}pipeline_evaluation_001/summary.json" | ConvertFrom-Json\n$r.cases | Select-Object scenario,executed_mode,fallback_reason,detection_matches | Format-Table','Đọc artifact summary; không gọi API detect để tạo ảnh mới.','AUTO/RULE_BASED,DOMAIN_NOT_VALIDATED,5case.','Các quyết định Hybrid AUTO fallback Rule-based trong đợt live local đã lưu.','S07_hybrid_fallback.png','Có summary.json.','Che path cá nhân.','MANUAL_REQUIRED'),
      ('S08','Elasticsearch mapping và số log','Chương6,6.4','Terminal / Elasticsearch',E+'elk_verification.json',f'Get-Content -LiteralPath "{ROOT/E}elk_verification.json" -Encoding utf8','Đọc artifact service_counts vàstatus; nếu dùngKibanaDevTools thì chỉGETđã cho phép và không hiện credentials.','service_counts178/49/43 trong snapshot đã lưu, không dùng làm số live mới.','Kết quả kiểm chứng Elasticsearch trên snapshot log đã lưu.','S08_elasticsearch_saved_verification.png','Artifact có sẵn; không cần daemon.','Không hiện API key,password,Authorization.','MANUAL_REQUIRED'),
      ('S11','Monitoring/Context package integrity','Chương6,6.5','Terminal',E+'pipeline_evaluation_001/summary.json',f'$r = Get-Content -Raw -Encoding utf8 -LiteralPath "{ROOT/E}pipeline_evaluation_001/summary.json" | ConvertFrom-Json\n$r.cases | Select-Object scenario,context_reconciliation,workflow_state,analysis_status | Format-Table','Chỉ đọc package summary; đối chiếu report vàsource mapping nếu cần.','MATCHED,COMPLETED,ANALYZED/INSUFFICIENT.','Đối chiếu Context Package và trạng thái workflow của bốn sự cố.','S11_context_reconciliation.png','Có snapshot; không dump whole results cónội bộ.','Che namespace/token nếu xuất hiệnởviewkhác.','MANUAL_REQUIRED'),
      ('S12','20 slot LLM development','Chương8,8.3','Terminal',E+'benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json',f'Get-Content -LiteralPath "{ROOT/E}benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json" -Encoding utf8','Đọcsummary; kèmT24/C19; không nhấn chạy lạiGemini.','20/20valid,25attempts,5retries,DEVELOPMENT_NOT_BLINDscope.','Kết quả thực thi 20 slot development Single-service/Cross-service đã lưu.','S12_llm_20_slots.png','Có artifact; không cầnAPIkey.','Không mởauthorizationapprovedvà.env.','MANUAL_REQUIRED'),
      ('S24','RCA review và nhãn','Chương7,7.3','VS Code / Terminal',E+'benchmark_7a8/benchmark_lock_readiness.json',f'Get-Content -LiteralPath "{ROOT/E}benchmark_7a8/benchmark_lock_readiness.json" -Encoding utf8','Hiển thịformal_split_statusvàcounts; không sửareference labels/protocol.','BLOCKED_PROTOCOL_MISMATCH,verified_ground_truth0.','Trạng thái chưa đủ điều kiện khóa formal benchmark LLM.','S24_benchmark_readiness.png','Có artifact.','Không hiệnapprovalid/token.','MANUAL_REQUIRED'),
      ('S25','Kiểm tra toàn vẹn tài nguyên','Chương7,7.5/phụlục','Terminal','report_assets/evidence/asset_verification.json',f'Get-Content -LiteralPath "{OUT}/evidence/asset_verification.json" -Encoding utf8','Sau khi tạo xong, chỉ đọcverification; táchassetPASSkhỏihistoricalFAIL.','Asset manifest,source unchanged,metric mismatch0,integrity16mismatchrefs.','Kết quả kiểm tra tài nguyên và các sai lệch checksum lịch sử được giữ nguyên.','S25_integrity.png','Đã chạy verify_assets.py của bộtài nguyên.','Không mở.env.','MANUAL_REQUIRED'),
      ('S26','GitHub và lịch sử đóng góp','Chương6,6.8/phụlục','GitHub / VS Code SCM','URL remote chưa được xác minh để công bố','git --no-optional-locks log -5 --oneline','Mở repositoryGitHubđúngremote chỉkhiuserđãđăngnhập; dùnghistorycommits; khôngcommit/push; không tựđưaURLđoán.','Repository,branch/commit,date,files liên quan; táchworkingtreechưacommit.','Lịch sử phát triển và quản lý phiên bản của dự án.','S26_github_history.png','Cần quyềnreadrepositoryvàURLđúng.','Chepersonalaccount,privateorganization,tokeninURL.','MANUAL_REQUIRED')]
    # Common exact file-open command for existing screenshots, plus live URL hint.
    urls={'S09':'http://127.0.0.1:5601','S10':'http://127.0.0.1:5601/app/discover','S13':'http://127.0.0.1:5678/workflow/qjstbaEH3LJxNU1d'}
    for r in copied:
        sid=r['id'];p=OUT/r['file'];url=urls.get(sid,'http://127.0.0.1:8017/dashboard')
        tasks.append((sid,r['title'],'Chương6 hoặc8 (theo caption)','Image viewer / Browser',r['source']+'; '+url,f'Invoke-Item -LiteralPath "{p}"','Mở ảnh đã lưu; đối chiếu caption vàcase. Nếu chụp lại dashboard, lọcProviderGemini; đợtautomatic dùng29/11/2026từ18:00Asia/Saigon. Khôngtriggeranalyze/workflow.','Nội dung đúng case/provider/timeframe; evidenceIDs/status/warnings đọc được.',r['caption'],Path(r['file']).name,'Ảnh sẵn có; chỉ cầnchụplạikhi muốn bố cục khác; URLlivecầnstackđangchạy.','Không mởcredentials/auth/loginsettings; cheAPIkeys/token/password nếu có.','SAVED_AVAILABLE'))
    tasks.sort()
    for sid,title,where,tool,path,cmd,steps,visible,caption,file,pre,hide,status in tasks:
        guide+=f'\n## {sid}. {title}\n\n- **Mục đích:** {caption}\n- **Chương/mục:** {where}.\n- **Công cụ:** {tool}.\n- **File/URL:** `{path}`.\n- **Trạng thái:** `{status}`.\n\n**Lệnh PowerShell chính xác (người dùng tự thao tác):**\n\n```powershell\n{cmd}\n```\n\n**Các bước:** {steps}\n\n**Nội dung cần xuất hiện:** {visible}\n\n**Caption:** {caption}\n\n**Tên ảnh:** `{file}`.\n\n**Điều kiện:** {pre}\n\n**Cần che:** {hide}\n'
    guide+='\n## Ảnh cần chụp thủ công\n\n'+''.join(f'- {r[0]} — {r[1]}: `{r[9]}`.\n' for r in tasks if r[-1]=='MANUAL_REQUIRED')+'\nKhông có ảnh bắt buộc chứng minh OpenAI live, formal RCA accuracy hoặc full Stage9.7live vì các bằng chứng đó chưa có. Chụp giao diện không được dùng thay phép đánh giá.\n'
    put('SCREENSHOT_GUIDE.md',guide)
    dump('evidence/manual_screenshots.json',[{'id':r[0],'title':r[1],'filename':r[9],'status':r[-1]} for r in tasks if r[-1]=='MANUAL_REQUIRED'])
    put('screenshots/README.md','# Ảnh chụp có sẵn\n\n13 ảnh được sao chép byte-identical từ pictures/ sau kiểm tra trực quan; không phải ảnh chụp mới. Nguồn và SHA-256 ở evidence/screenshots_catalog.json. Bản thân ảnh screenshot không thể chuyển thành vector thực. Không nội suy DPI để giả độ phân giải; dùng kích thước gốc và kiểm độ đọc trên trang A4.\n')

def indices(figures,tables):
    put('FIGURE_INDEX.md','# Danh mục hình\n\n33 sơ đồ (29 yêu cầu +4ERDbổsung),25biểu đồ và13ảnhsẵn có. Tất cả sơ đồ/biểu đồ có PNG300DPI,PDFvector,SVG; diagram sources .json/.mmd và renderer Python; chart CSV +script riêng.\n\n'+mdtable([{'Mã':f['id'],'Tên hình':f['title'],'Chương':f['chapter'],'Label':f['label'],'File':f['kind']+'/'+f['stem']+'.pdf'} for f in figures])+'\nXem mỗi file .md cạnh hình để lấy caption, nhận xét và nguồn; các mục chất lượng LLM chưa đủ dữ liệu ở charts/NOT_AVAILABLE.md.\n')
    put('TABLE_INDEX.md','# Danh mục bảng\n\n'+mdtable([{'Mã':t['id'],'Bảng':t['title'],'Số dòng dữ liệu':t['rows'],'Chương':t['chapter'],'Label':t['label'],'Stem':'tables/'+t['stem']} for t in tables]))
    mapping=[]
    for f in figures:
        for s in f['sources']:mapping.append({'Asset':f['id'],'Output':f['kind']+'/'+f['stem'],'Nguồn':s,'Phương pháp':'Python vector/raster từ sơ đồ source' if f['kind']=='diagrams' else 'CSV/JSON đã lưu → thống kê theo script; không inference','Xác minh':f['status']})
    for t in tables:
        for s in t['sources']:mapping.append({'Asset':t['id'],'Output':'tables/'+t['stem'],'Nguồn':s,'Phương pháp':'Trích AST/SQL/config hoặc dữ liệu đã lưu; xem từng hàng source','Xác minh':'SOURCE_VERIFIED; execution theo cột trạng thái'})
    csvout('evidence/data_source_mapping.csv',mapping)
    put('DATA_SOURCE_MAPPING.md','# Ánh xạ nguồn bằng chứng\n\nĐường dẫn từ workspace root; `:start-end` là phạm vi dòng hiện tại, không phải commit permalink. Các wildcard results/*.json được khai triển thành từng file trong evidence/llm_development_results.csv và source inventory. Giá trị mean/SD được tính từ saved predictions với ddof1; count theo session duy nhất không nhân lặp seed.\n\n'+mdtable(mapping)+'\n## Chuỗi kiểm toán\n\n1. workspace_inventory.json / SOURCE_BASELINE.sha256: SHA-256 toàn tệp input đã kiểm kê (không ghi secret content).\n2. source_symbols.json: tên hàm/lớp, dòng đầu/cuối; api_routes.json và sql_schema.json trích từ AST.\n3. historical_integrity_checks.csv: đối chiếu từng tham chiếu hash, giữ mismatch, không cập nhật baseline.\n4. recomputed_final_metrics.csv / final_mean_sd.csv / final_length_metrics.csv: số liệu tính lại từ CSV đã lưu.\n5. llm_development_results.csv / context_pair_stats.json: tách final outputs và snapshot; không đánh giá semantic claim khi thiếu reviewer.\n6. ASSET_MANIFEST.sha256: toàn vẹn bộ đầu ra riêng, không thay validation nguồn.\n')
    put('MISSING_EVIDENCE.md','# Bằng chứng còn thiếu và chưa đủ\n\n'+mdtable([{'Mã':a,'Phạm vi':b,'Hạn chế/bằng chứng thiếu':c,'Nguồn':d} for a,b,c,d in LIMITATIONS])+'\n## Công cụ/khảo sát chưa thực hiện\n\n- Không có TeX compiler để build document LaTeX cục bộ; Overleaf XeLaTeX cần kiểm bố cục lần cuối.\n- Không có matplotlib/Graphviz binary trong runtimes sẵn có; dùng Python/Pillow/ReportLab để vẫn có PNG300DPI và vectorPDF/SVG.\n- Không truy cập API ngoài hoặc web để xác minh thư mục bài báo; references.bib có nguồn nội bộ, chưa thay được related-work bibliography học thuật.\n- ZIP chỉ lập member index, không đọc lại toàn raw archive HDFS/BGL; weights chỉ hash, không deserialize.\n- Chưa có ảnh Postman/GitHub/Docker Desktop/VSCode đầy đủ: xem 13 mục MANUAL_REQUIRED trong SCREENSHOT_GUIDE.md.\n- Nhiều campaign chỉ có tổng PASS/SKIP trong Markdown; không có JUnit/report theo từng test case. Không suy pass từ test function có tồn tại.\n')

def run():
    figures=read('report_assets/evidence/diagrams_catalog.json')+read('report_assets/evidence/charts_catalog.json');tables=read('report_assets/evidence/tables_catalog.json')
    chapters(figures,tables);latex_files(figures,tables);source_atlas();benchmark_summary();screenshot_guide();indices(figures,tables)
    put('README.md',f'''# Tài nguyên báo cáo MeCoLog và hệ thống mở rộng

Đề tài: **NGHIÊN CỨU VÀ MỞ RỘNG HỆ THỐNG MECOLOG TRONG PHÁT HIỆN VÀ PHÂN TÍCH BẤT THƯỜNG LOG MICROSERVICES KẾT HỢP MÔ HÌNH NGÔN NGỮ LỚN**.

Tạo từ workspace ngày29/11/2026, múi giờAsia/Saigon. Bộ đầu ra gồm **33 sơ đồ,25 biểu đồ,29 bảng,18 tài liệu thành phần,9 chương,13 ảnh có sẵn**. Có thêm13mụcảnhchụpthủcônghướngdẫn. Số lượng sơ đồ gồm29yêucầu và4ERDbổsung.

## Bắt đầu

- `REPORT_CONTENT.md` và `chapters/chapter01.md`–`chapter09.md`: nội dung theo chương, hình/bảng/công thức/thuật toán và bằng chứng.
- `FIGURE_INDEX.md`, `TABLE_INDEX.md`: tìm tài nguyên,caption,label; mỗi hình có `.md` riêng chứa nhận xét khoa học và nguồn.
- `SYSTEM_STATUS_MATRIX.md`, `CONTRIBUTION_MATRIX.md`: phân biệt kế thừa/cải tiến/mới và offline/mock/live/chưa xác minh.
- `BENCHMARK_SUMMARY.md`: ba nhóm Benchmark và trạng thái label/scoring/freeze.
- `DATA_SOURCE_MAPPING.md`, `VERIFICATION_REPORT.md`, `MISSING_EVIDENCE.md`: truy nguồn,integrityvàgiớihạn.
- `SCREENSHOT_GUIDE.md`:13ảnhsẵn có và13mụcchụpthủcông; không tựchạylại hệ thống.

## Overleaf

Upload **OVERLEAF_PACKAGE.zip**, chọn main `latex/example_main.tex` và compilerXeLaTeX. Gói chứa vectorPDF,cácbảnglongtable,pseudocode,côngthức vàảnhgốcđãchọn. Để ghép vào mẫu trường, chèn từng `\\input{{latex/figure_d01.tex}}`, `\\input{{tables/08_experiment_results.tex}}`; tham khảo `latex/README.md`. Không đưa secrets/datasets/checkpoints vào Overleaf. Chưa có TeX compiler tại chỗ, nên chưa xác nhận compilation hoặc bố cục theo mẫu trường.

## Đọc đúng kết quả

HDFS final dùng recovery đã lưu; LA-MP tăngF1/ROC-AUC nhưng tăngFPR31,50điểmphầntrăm. Microservices live dùngAUTO→RULE_BASED vớiDOMAIN_NOT_VALIDATED; chưa có MeCoLogscoringlive. Gemini development có20validoutputs nhưng referenceDERIVED_UNVERIFIED,formalprotocolBLOCKED; không cóqualityRCA/ESR/UCRđộc lập. Pipeline live local có5businesscases,4reportshợp lệ vàreplay/restartgiữ4generation. CostNOT_AVAILABLE. Xemcácràngbuộcchi tiếttrongBenchmarkSummaryvàT29.

## Tái tạo bộ tài nguyên (offline)

Từ workspace root, dùng Python cónumpy,Pillow,reportlab; không import app runtime và không cầnDocker/API. Môi trường bundled đã dùng: `{__import__('sys').executable}`. Không yêu cầu cài package mạng.

```powershell
& "{__import__('sys').executable}" -B report_assets/source_scripts/rebuild_all.py
```

`rebuild_all.py` chỉ ghi bên trong report_assets và dừng khi researchintegrity/metricskhôngkhớp. Không huấn luyện/nạpcheckpoint/forward/rerunfinal/testhệthống/gọiAPI. `verify_assets.py --check-only` chỉ đọc hash sau tạo gói. Chi tiếtphạmviđọcở`evidence/SYSTEM_SURVEY.md`.

## Cấu trúc

`diagrams/` .json/.mmd/.png/.pdf/.svg/.md; `charts/` .csv/.png/.pdf/.svg/.md; `tables/` .md/.csv/.tex; `screenshots/` ảnhgốcbyte-identical; `algorithms/` .md/.tex/prompt; `chapters/`9file; `latex/`includes vàbib; `source_scripts/`scriptthuầnđọcartifact; `evidence/`inventory,hash,AST,SQL,mapping,metrics,QA.

Kiểmtrahashbộassetkhôngxóacácmismatchcủanguồncũ. Khôngpublish,commit,pushhoặcthayđổihệthốngtrongnhiệmvụnày.
''')
    print('Assembled 9 chapters, report indices, screenshot guide, LaTeX and evidence atlas.')
if __name__=='__main__':run()
