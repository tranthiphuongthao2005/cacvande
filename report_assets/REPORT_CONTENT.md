# Bộ nội dung phục vụ báo cáo

- [Chương 1](chapters/chapter01.md)
- [Chương 2](chapters/chapter02.md)
- [Chương 3](chapters/chapter03.md)
- [Chương 4](chapters/chapter04.md)
- [Chương 5](chapters/chapter05.md)
- [Chương 6](chapters/chapter06.md)
- [Chương 7](chapters/chapter07.md)
- [Chương 8](chapters/chapter08.md)
- [Chương 9](chapters/chapter09.md)

# Chương 1. Tổng quan đề tài

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Bối cảnh và vấn đề nghiên cứu

Hệ thống nghiên cứu kế thừa nằm trong `tuanmartin-MeCoLog-8c446ac`; phần dịch vụ mở rộng nằm trong `thesis-log-anomaly`. MeCoLog biểu diễn template và tham số, meta-train encoder trên nguồn rồi dựng prototype từ support của miền đích. Đề tài khảo sát cơ chế kế thừa, cải tiến bước đại diện Anomaly và mở rộng thành luồng giám sát log Microservices. Nguồn: `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`, `tuanmartin-MeCoLog-8c446ac/model.py`.

## Mục tiêu và đóng góp

Đóng góp phương pháp là LA-MP: chia Anomaly support theo độ dài rồi dùng maximum cosine, giữ nguyên encoder/checkpoint/threshold. Đóng góp hệ thống gồm User/Product/Order, ELK, rules, Hybrid routing, Monitoring, Context Retrieval, LLM có kiểm bằng chứng, n 8 n và Incident Management. GKI, Ro PE, APCL và Single-Prototype thuộc baseline kế thừa; không trình bày là thuật toán mới của nhóm. Xem T28, `CONTRIBUTION_MATRIX.md`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`.

## Phạm vi thực hiện

Nhóm A dùng kết quả offline đã khóa trên BGL → HDFS; nhóm B có 10 cặp LLM development chưa chấm độc lập; nhóm C có năm trace live local. Tách ba phạm vi giúp tránh dùng chất lượng offline để khẳng định hiệu quả Microservices online, hoặc dùng VALID_OUTPUT làm RCA accuracy. Nguồn: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`, `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`, `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`.

## Câu hỏi nghiên cứu có thể trả lời

LA-MP thay đổi F1, ranking và FPR thế nào khi cùng encoder/support/query? Cross-service bổ sung những event nào so với Single-service, và model có đưa ra phân tích hay abstain? Luồng tự động có bảo toàn binding, evidence, idempotency và kết quả qua restart trong lab không? Câu hỏi RCA đúng và khả năng tổng quát chưa được trả lời đầy đủ nếu thiếu independent review hoặc thêm cohort độc lập.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D10 | Kiến trúc trước và sau mở rộng | diagrams/10_before_after_extension.pdf | fig:extended-architecture |
| D27 | Kiến trúc ba nhóm Benchmark | diagrams/27_benchmark_architecture.pdf | fig:benchmark-pipeline |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T28 | Phần kế thừa, cải tiến và xây dựng mới | tables/28_contributions.tex | tab:contributions |
| T27 | Tổng hợp trạng thái triển khai | tables/27_implementation_status.tex | tab:implementation-status |

## Công thức và thuật toán

Chương này không cần thêm công thức ngoài phần dẫn chiếu.

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`
- `thesis-log-anomaly/docs/PROJECT_PROGRESS.md`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/thesis_results/METHODOLOGY.md`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 2. Cơ sở lý thuyết và nghiên cứu liên quan

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Biểu diễn log

Drain nhận Content theo regex dataset, mask biến động và tìm template qua prefix tree. Semantic embedding dùng local Distil BERT SBERT mean pooling 768 chiều. Tham số được phân loại NUM/IP/HEX/PATH/STR, có key/type embeddings và numeric/Char CNN branches. Đây là mô tả hiện thực tại `tuanmartin-MeCoLog-8c446ac/Drain.py`, `tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py`, `tuanmartin-MeCoLog-8c446ac/preprocess/embeddings.py`, `tuanmartin-MeCoLog-8c446ac/model.py`, không phải bản khảo sát mọi biến thể Drain/SBERT.

## Encoder và học theo episode

GKI cộng parameter projection có sigmoid gate vào K; Ro PE xoay Q/K; Transformer attention và FFN tạo CLS embedding. Episodic training xây prototype từ support và dùng query labels trong loss. Mã hiện tại tối ưu một encoder chung bằng Adam, không có inner-loop MAML. APCL tăng normal logit ở denominator cho query Anomaly; công thức phải theo `losses.py`, không thay bằng một contrastive loss tổng quát. Xem A05–A08 và `tuanmartin-MeCoLog-8c446ac/meta_train.py`.

## Prototype và phát hiện bất thường

Single dùng một normalized mean mỗi lớp. LA-MP giữ Normal centroid, chia Anomaly support thành ≤4 và >4 event nếu mỗi nhóm có ít nhất hai mẫu, rồi lấy max cosine. Query length không dùng để chọn prototype; embedding vẫn có thể chứa tín hiệu padding/length. Nguồn: `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`; công thức `eq:prototype-score` và `eq:lamp-score`.

## Context, LLM và bằng chứng

Cross-service gom các quan sát cùng trace; log của caller về dependency vẫn là quan sát caller. Timestamp và HTTP 502 không tự chứng minh quan hệ cha–con hay root cause. Validator xác minh ID và fact cấu trúc; semantic claim support và causality cần reviewer. Source `thesis-log-anomaly/app/incident_context.py`, `thesis-log-anomaly/app/llm_analysis.py`.

## Tài liệu tham khảo

references.bib chỉ đưa tài liệu cục bộ có tiêu đề và đường dẫn xác minh được. Workspace có liên kết bài báo MeCoLog/OTel/Elastic nhưng chưa lưu đầy đủ metadata tác giả/năm/DOI để kiểm thư mục học thuật. Không tạo DOI hoặc authors suy đoán; danh mục nghiên cứu liên quan của bản báo cáo cuối cần bổ sung nguồn chính thức khi được phép truy cập.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D03 | Encoder nhận biết tham số | diagrams/03_encoder.pdf | fig:encoder |
| D06 | Single-Prototype | diagrams/06_single_prototype.pdf | fig:single-prototype |

## Danh sách bảng

_NOT_AVAILABLE_

## Công thức và thuật toán

Các nhãn công thức: `eq:parameter-number`, `eq:gki`, `eq:rope`, `eq:apcl`, `eq:prototype-score`.
- `A02`: [Drain và DrainAdapter](../algorithms/02_drain.md).
- `A03`: [Semantic Embedding](../algorithms/03_semantic_embedding.md).
- `A04`: [Parameter Embedding](../algorithms/04_parameter_embedding.md).
- `A05`: [Gated Key Injection (GKI)](../algorithms/05_gki.md).
- `A06`: [Transformer và Ro PE](../algorithms/06_transformer_rope.md).
- `A07`: [Meta-learning theo episode trong mã nguồn](../algorithms/07_meta_learning.md).
- `A08`: [Asymmetric Prototype Contrastive Loss (APCL)](../algorithms/08_apcl.md).
- `A09`: [Single-Prototype](../algorithms/09_single_prototype.md).

## Nguồn bằng chứng và phạm vi xác minh

- `tuanmartin-MeCoLog-8c446ac/meta_test.py:395-403 (prototype_scores)`
- `tuanmartin-MeCoLog-8c446ac/model.py:120-204 (ParamAwareEncoderLayer)`
- `tuanmartin-MeCoLog-8c446ac/model.py:229-249 (encode)`
- `tuanmartin-MeCoLog-8c446ac/model.py:84-117 (ParamEncoder)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:41-45 (unit_mean)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:48-54 (score)`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 3. Nghiên cứu hệ thống MeCoLog có sẵn

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Cấu trúc và ranh giới baseline

Chín file gốc được audit bảo vệ là Drain.py, config.py, dataloader.py, losses.py, meta_test.py, meta_train.py, model.py, parse_log.py và parse_thunderbird.py. `preprocess/` bổ sung pipeline tái lập; `real_smoke_cpu/` chứa archive/local SBERT, training audit, diagnostics, locked feature, protocol và results. T03 giải thích từng file; atlas đầy đủ trong `evidence/SOURCE_ATLAS.md`. Nguồn `thesis-log-anomaly/tools/audit_research.py` và recovery_preflight.json.

## Tiền xử lý thực tế

BGL window/stride 20 và nhãn Anomaly nếu có alert line. HDFS gom BlockId, reservoir sampling theo nhãn, loại session có raw line trùng split. Drain fit trên training riêng, transform bằng cây freeze; vocabulary chỉ fit BGL train. NPZ gồm x/y/p_key/p_type/p_val/p_num và metadata. Một số script README như preprocess_hdfs.py và baseline/ không có trong checkout, nên không thể dùng README làm bằng chứng các file đó đã triển khai. Nguồn `tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py`, `tuanmartin-MeCoLog-8c446ac/preprocess/__main__.py`, `tuanmartin-MeCoLog-8c446ac/README.md`.

## Thiết lập chạy đã lưu

BGL training subset 104 Normal/100 Anomaly; BGL testing 38/14. HDFS subset cũ training 102/102, testing 26/26. Checkpoint 100 episode dùng k_norm 2, k_anom 2, m_query 1, temperature 0.07, lr 1 e-5, seed 123, một layer/tám heads/768 D. Đây là cấu hình audit thực chạy, khác config.py mặc định 2.000 episode và temperature 0.2. Nguồn `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json`; T04/T06.

## Hạn chế ở baseline

Model.encode không truyền padding mask dù encoder layer có hỗ trợ; PAD key/type không bảo đảm vector zero và type 0 cũng là NUM. Script meta_test.py có I/O top-level, không phù hợp import trực tiếp vào API. Source baseline được bảo vệ bằng fingerprint trong workspace; chưa có đối chiếu authorship upstream đầy đủ. Nguồn `tuanmartin-MeCoLog-8c446ac/model.py`, `tuanmartin-MeCoLog-8c446ac/meta_test.py`, `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D01 | Kiến trúc baseline MeCoLog kế thừa | diagrams/01_mecolog_architecture.pdf | fig:mecolog-architecture |
| D02 | Quy trình tiền xử lý log | diagrams/02_log_preprocessing.pdf | fig:log-preprocessing |
| D04 | Quy trình Meta-training | diagrams/04_meta_training.pdf | fig:meta-training |
| D05 | Quy trình Meta-testing đã khóa | diagrams/05_meta_testing.pdf | fig:meta-testing |
| C01 | Phân bố Normal và Anomaly | charts/01_normal_anomaly_distribution.pdf | fig:normal-anomaly-distribution |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T03 | Chức năng các file MeCoLog | tables/03_mecolog_files.tex | tab:mecolog-files |
| T05 | Cấu hình tiền xử lý | tables/05_preprocessing_config.tex | tab:preprocessing-config |
| T06 | Hyperparameter huấn luyện đã lưu | tables/06_training_hyperparameters.tex | tab:training-hyperparameters |

## Công thức và thuật toán

Các nhãn công thức: `eq:apcl`, `eq:prototype-score`.
- `A01`: [MeCoLog kế thừa](../algorithms/01_mecolog.md).
- `A02`: [Drain và DrainAdapter](../algorithms/02_drain.md).
- `A03`: [Semantic Embedding](../algorithms/03_semantic_embedding.md).
- `A04`: [Parameter Embedding](../algorithms/04_parameter_embedding.md).
- `A05`: [Gated Key Injection (GKI)](../algorithms/05_gki.md).
- `A06`: [Transformer và Ro PE](../algorithms/06_transformer_rope.md).
- `A07`: [Meta-learning theo episode trong mã nguồn](../algorithms/07_meta_learning.md).
- `A08`: [Asymmetric Prototype Contrastive Loss (APCL)](../algorithms/08_apcl.md).
- `A09`: [Single-Prototype](../algorithms/09_single_prototype.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`
- `tuanmartin-MeCoLog-8c446ac/README.md`
- `tuanmartin-MeCoLog-8c446ac/dataloader.py`
- `tuanmartin-MeCoLog-8c446ac/losses.py`
- `tuanmartin-MeCoLog-8c446ac/meta_test.py`
- `tuanmartin-MeCoLog-8c446ac/meta_train.py`
- `tuanmartin-MeCoLog-8c446ac/model.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/__main__.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 4. Cải tiến Length-Aware Multi-Prototype

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Động cơ và phạm vi thay đổi

LA-MP mở rộng một đại diện Anomaly thành tối đa hai đại diện theo độ dài support; vẫn dùng checkpoint baseline 100 và centroid Normal như Single. Phân nhóm nhằm giữ hai dạng biểu diễn Anomaly trong thực nghiệm development. Không khẳng định độ dài là nguyên nhân lỗi hoặc LA-MP giải quyết mọi domain. Nguồn `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/prototype_experiments_seed123/experiment_runs.csv`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`.

## Thuật toán và fallback

L 2 normalize từng embedding; tính normalized mean theo nhóm. Short có length≤4, long có length>4. Nếu một nhóm dưới hai mẫu thì dùng toàn Anomaly như Single. Query score=max cosine Anomaly−cosine Normal, anomaly nếu>0; không clustering và không route theo query length/label. Boundary 4 chọn trên development, đã khóa trước mở final. Source `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`; A10, D07/D09.

## Protocol so sánh công bằng

Mỗi seed 1000–1019 dùng PCG64 hoán vị Normal rồi Anomaly, lấy 10 mẫu/lớp; hai phương pháp cùng support IDs. Query 200 session cố định và disjoint support. Mean±SD dùng ddof=1. Các seed chia sẻ query/checkpoint, nên chỉ đo support sensitivity, không phải retraining hay 20 dataset độc lập. Nguồn protocol và final_runs.csv.

## Chi phí và triển khai

Số cosine/query từ 2 lên tối đa 3. Với 768 D float 32, sốbyte centroid là 2×768×4=6144 và 3×768×4=9216; đây là tính từ shape, không đo RAM toàn model. app/prototypes.py đóng gói pure scorer và overlap checks cho tích hợp tương lai; readiness domain Microservices vẫn chặn scoring. Source `thesis-log-anomaly/app/prototypes.py`, `thesis-log-anomaly/app/hybrid_detection.py`.

## Giới hạn kết luận

F1/ROC-AUC tăng trên final nhưng FPR tăng mạnh ở ngưỡng 0. Không tuning threshold bằng final, không chọn seed tốt nhất, không suy generalization trên trace Microservices. Báo cả MacroF 1 và Precision để tránh chọn metric thuận lợi. Source `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`, `THREATS_TO_VALIDITY.md`.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D07 | Length-Aware Multi-Prototype | diagrams/07_length_aware_multi_prototype.pdf | fig:length-aware-multi-prototype |
| D08 | So sánh hai cách dựng prototype | diagrams/08_prototype_comparison.pdf | fig:prototype-comparison |
| D09 | Lưu đồ thuật toán LA-MP | diagrams/09_lamp_flowchart.pdf | fig:lamp-flowchart |
| C02 | Phân bố độ dài session | charts/02_session_length_distribution.pdf | fig:session-length-distribution |
| C14 | Ảnh hưởng số lượng support | charts/14_support_samples.pdf | fig:support-samples |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T07 | So sánh Single-Prototype và LA-MP | tables/07_single_vs_lamp.tex | tab:single-vs-lamp |
| T08 | Kết quả thực nghiệm HDFS final: Mean ± SD | tables/08_experiment_results.tex | tab:experiment-results |
| T10 | Kết quả theo độ dài session | tables/10_length_results.tex | tab:length-results |
| T11 | Kết quả theo từng random seed | tables/11_seed_results.tex | tab:seed-results |

## Công thức và thuật toán

Các nhãn công thức: `eq:centroid`, `eq:lamp-partition`, `eq:lamp-score`.
- `A09`: [Single-Prototype](../algorithms/09_single_prototype.md).
- `A10`: [Length-Aware Multi-Prototype (LA-MP)](../algorithms/10_length_aware_multi_prototype.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/prototypes.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:35-38 (anomaly_partition)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py:48-54 (score)`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/prototype_experiments_seed123/experiment_runs.csv`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 5. Phân tích và thiết kế hệ thống mở rộng

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Yêu cầu và kiến trúc thực tế

Ba app User/Product/Order có Postgre SQL riêng; Fast API factory dùng chung app/api.py và PostgresRepository. Order GET kiểm User/Product rồi ghi records; không có FK hay transaction xuyên service. Request có W 3 C trace context, response x-trace-id. Log JSONL đi Filebeat/Elasticsearch/Kibana. Nguồn compose.yaml, app/api.py, app/storage.py, app/telemetry.py; D11–D15/T12–T14.

## Luồng phát hiện và phân tích

Monitoring poll log, dedup/version/claim bền qua SQLite, gọi Hybrid AUTO. Domain gate chưa đạt nên live dùng RULE_BASED, không MeCoLog score. Context Integration đối chiếu Detection evidence, tạo package canonical/hash. Dispatcher → n 8 n → Gemini package adapter → validation → Workflow Result → Incident Handoff. Đây là kiến trúc có mã và artifact live; không vẽ Jaeger/Tempo/Kafka hay module đề xuất chưa có. Source `thesis-log-anomaly/compose.pipeline-gemini.yaml`, `thesis-log-anomaly/app/hybrid_detection.py`, `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`.

## Dữ liệu và consistency

Ba Postgre SQL dùng bảng records(id uuid, payload jsonb, created_at timestamptz); users thêm unique email case-insensitive. Monitoring SQLite có traces/observed/results; Context và Workflow tables dùng triggers, state/lease và unique keys. Destination Incident SQLite lưu revisions/timeline/status history/receipts cùng transaction; ACK source sau commit nên replay được chặn bằng receipt, không phải transaction phân tán. D13/D30–D33, T14, `thesis-log-anomaly/app/incident_store.py`.

## Trạng thái và ranh giới trách nhiệm

Lifecycle OPEN/INVESTIGATING/RESOLVED/CLOSED độc lập analysis status. COMPLETED là workflow đã lưu kết quả; ANALYZED là LLM đưa ra nhận định; VALID_OUTPUT là qua schema/fact checks. Các trạng thái này không chứng minh root cause đúng hoặc sự cố đã khắc phục. Chưa có auto-remediation hoặc human verification operation. Nguồn app/incident_models.py, app/workflow_models.py và app/llm_analysis.py.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D10 | Kiến trúc trước và sau mở rộng | diagrams/10_before_after_extension.pdf | fig:extended-architecture |
| D11 | Kiến trúc tổng thể hệ thống | diagrams/11_system_architecture.pdf | fig:system-architecture |
| D12 | Kiến trúc Microservices nghiệp vụ | diagrams/12_microservices_architecture.pdf | fig:microservices-architecture |
| D13 | ERD tổng quan các kho dữ liệu | diagrams/13_database_overview.pdf | fig:database-overview |
| D30 | ERD Monitoring và Context | diagrams/30_monitoring_context_erd.pdf | fig:monitoring-context-erd |
| D31 | ERD Workflow và ngân sách generation | diagrams/31_workflow_erd.pdf | fig:workflow-erd |
| D32 | ERD Incident Management | diagrams/32_incident_erd.pdf | fig:incident-erd |
| D33 | Kho dữ liệu phụ trợ và điều phối | diagrams/33_auxiliary_stores_erd.pdf | fig:auxiliary-stores-erd |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T12 | Danh sách dịch vụ và process | tables/12_microservices.tex | tab:microservices |
| T14 | Danh sách database và bảng SQL | tables/14_database_schema.tex | tab:database-schema |

## Công thức và thuật toán

Các nhãn công thức: `eq:context-hash`.
- `A11`: [Rule-based Detection](../algorithms/11_rule_based_detection.md).
- `A12`: [Hybrid Detection](../algorithms/12_hybrid_detection.md).
- `A13`: [Monitoring Worker](../algorithms/13_monitoring_worker.md).
- `A14`: [Context Retrieval](../algorithms/14_context_retrieval.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).
- `A17`: [Workflow n 8 n và Dispatcher](../algorithms/17_n 8 n_workflow.md).
- `A18`: [Incident Management](../algorithms/18_incident_management.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/api.py:86-264 (create_app)`
- `thesis-log-anomaly/app/context_integration_store.py`
- `thesis-log-anomaly/app/gemini_package_api.py`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/incident_handoff.py`
- `thesis-log-anomaly/app/incident_store.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/producer_accounting.py`
- `thesis-log-anomaly/app/scenario_incident_store.py`
- `thesis-log-anomaly/app/storage.py`
- `thesis-log-anomaly/app/workflow_store.py`
- `thesis-log-anomaly/compose.pipeline-gemini.yaml`
- `thesis-log-anomaly/compose.yaml`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 6. Triển khai hệ thống

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## API và công nghệ

T01 tổng hợp version pins và image tags, T12 liệt kê app/worker/hạ tầng, T13 khai triển CRUD factory cho users/products/orders và các API Detection/Context/LLM/Incident/n 8 n. Khai báo version pin không đồng nghĩa binary đang chạy; chỉ runtime audit có thể xác nhận execution environment. Các endpoint có gate 503 vẫn là implemented endpoint, chưa phải scoring đã hoạt động. Nguồn requirements, Dockerfiles, decorator AST và `thesis-log-anomaly/app/detection_api.py`.

## Monitoring và Context

Worker lưu cursor, overlap polling, event dedup, trace_version và lease. Cấu hình pipeline đã lưu là poll 2 s, quiet 8 s, concurrency 1. Context dùng PIT/search_after, giới hạn 512 rawdocuments; COMPLETE yêu cầu trusted proof và watermark, không suy từ Order completion đơn lẻ. Context package reconcile Detection IDs và giữ hash/namespace/version. Source `thesis-log-anomaly/app/monitoring_worker.py`, `thesis-log-anomaly/app/context_store.py`, `thesis-log-anomaly/app/context_integration_models.py`.

## LLM và workflow

Prompt hiện tại rca-evidence-v4; provider Gemini dùng JSON schema, thinking MINIMAL và tắt automatic function calling. Development Single/Cross max 1200 token; package pipeline max 2400 token và durable generation budget. Export workflow JSON có active=false; bằng chứng Published live nằm ở receipt/ảnh, không trong file export. Source `thesis-log-anomaly/app/llm_provider.py`, `thesis-log-anomaly/app/gemini_package_api.py`, `thesis-log-anomaly/workflows/detection-gemini-incident.json`, `thesis-log-anomaly/experiments/pipeline_runtime_001.json`.

## Evidence Validation và vận hành Incident

Preflight kiểm scope/trace/IDs/timestamps, project allowlist. Postflight so exact message/status/dependency fields, service của suspected cause và grounded references. Nhận định vẫn mang CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW. Incident dựa eligible anomalies, tạo trước analysis trong live campaign, giữ revisions và dashboard projection. Không nêu secret thực tế trong báo cáo, không đưa .env, token, raw Authorization vào Overleaf.

## Minh chứng giao diện và terminal

Dùng SCREENSHOT_GUIDE.md và các ảnh đã lưu được sao chép byte-identical. Không gọi API hay start Docker để tạo hình mới trong nhiệm vụ này. Ảnh dài nên người viết chọn vùng cần đọc khi dàn trang; không gắn ảnh scenario Gemini cũ thành ảnh pipeline tự động mới.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D14 | Quy trình thu thập log | diagrams/14_log_collection.pdf | fig:log-collection |
| D15 | Distributed Tracing theo W3C | diagrams/15_distributed_tracing.pdf | fig:distributed-tracing |
| D16 | Rule-based Detection R01–R08 | diagrams/16_rule_based_detection.pdf | fig:rule-based-detection |
| D17 | Hybrid Detection Router | diagrams/17_hybrid_detection_router.pdf | fig:hybrid-detection-router |
| D18 | Automatic Log Monitoring | diagrams/18_automatic_log_monitoring.pdf | fig:automatic-log-monitoring |
| D19 | Context Retrieval và Context Package | diagrams/19_context_retrieval.pdf | fig:context-retrieval |
| D21 | Quy trình phân tích bằng LLM | diagrams/21_llm_analysis.pdf | fig:llm-analysis |
| D22 | Evidence Validation | diagrams/22_evidence_validation.pdf | fig:evidence-validation |
| D23 | Workflow n8n nhánh tự động | diagrams/23_n8n_workflow.pdf | fig:n8n-workflow |
| D24 | Incident Management | diagrams/24_incident_management.pdf | fig:incident-management |
| D25 | Sequence toàn hệ thống | diagrams/25_system_sequence.pdf | fig:system-sequence |
| D26 | Sequence Cascade Failure | diagrams/26_cascade_failure_sequence.pdf | fig:cascade-failure-sequence |
| C17 | Phân bố log theo Microservice | charts/17_logs_by_microservice.pdf | fig:logs-by-microservice |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T01 | Công nghệ và phiên bản | tables/01_technologies_versions.tex | tab:technologies-versions |
| T13 | Danh sách API và webhook | tables/13_api_endpoints.tex | tab:api-endpoints |
| T15 | Danh sách Detection Rule | tables/15_detection_rules.tex | tab:detection-rules |
| T16 | Các chế độ Hybrid Detection | tables/16_hybrid_modes.tex | tab:hybrid-modes |
| T17 | Trạng thái và chuyển trạng thái Incident | tables/17_incident_states.tex | tab:incident-states |
| T18 | Cấu hình LLM theo từng nhánh | tables/18_llm_configuration.tex | tab:llm-configuration |
| T19 | Cấu trúc prompt và Output Schema | tables/19_prompt_output_schema.tex | tab:prompt-output-schema |

## Công thức và thuật toán

Các nhãn công thức: `eq:context-hash`.
- `A11`: [Rule-based Detection](../algorithms/11_rule_based_detection.md).
- `A12`: [Hybrid Detection](../algorithms/12_hybrid_detection.md).
- `A13`: [Monitoring Worker](../algorithms/13_monitoring_worker.md).
- `A14`: [Context Retrieval](../algorithms/14_context_retrieval.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).
- `A17`: [Workflow n 8 n và Dispatcher](../algorithms/17_n 8 n_workflow.md).
- `A18`: [Incident Management](../algorithms/18_incident_management.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/api.py`
- `thesis-log-anomaly/app/context_integration_models.py`
- `thesis-log-anomaly/app/context_store.py`
- `thesis-log-anomaly/app/detection_api.py`
- `thesis-log-anomaly/app/gemini_package_api.py`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/hybrid_detection.py:128-149 (route)`
- `thesis-log-anomaly/app/hybrid_detection.py:151-179 (score)`
- `thesis-log-anomaly/app/hybrid_detection.py:30-39 (blocker)`
- `thesis-log-anomaly/app/incident_api.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/app/incident_dashboard_projection.py`
- `thesis-log-anomaly/app/incident_handoff.py`
- `thesis-log-anomaly/app/incident_models.py`
- `thesis-log-anomaly/app/incident_store.py`
- `thesis-log-anomaly/app/llm_analysis.py`
- `thesis-log-anomaly/app/llm_analysis.py:121-157 (prepare)`
- `thesis-log-anomaly/app/llm_analysis.py:166-216 (validate_model)`
- `thesis-log-anomaly/app/llm_provider.py`
- `thesis-log-anomaly/app/mock_analysis_api.py`
- `thesis-log-anomaly/app/monitoring_client.py`
- `thesis-log-anomaly/app/monitoring_store.py`
- `thesis-log-anomaly/app/monitoring_worker.py`
- `thesis-log-anomaly/app/rule_detection.py`
- `thesis-log-anomaly/app/rule_detection.py:107-123 (event_rules)`
- `thesis-log-anomaly/app/rule_detection.py:126-153 (cascade_evidence)`
- `thesis-log-anomaly/app/rule_detection.py:156-203 (detect)`
- `thesis-log-anomaly/app/rule_detection.py:79-104 (normalize)`
- `thesis-log-anomaly/app/telemetry.py`
- `thesis-log-anomaly/app/workflow_dispatcher.py`
- `thesis-log-anomaly/app/workflow_gemini.py`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/experiments/elk_verification.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `thesis-log-anomaly/logging/bootstrap.py`
- `thesis-log-anomaly/logging/filebeat.yml`
- `thesis-log-anomaly/requirements.txt`
- `thesis-log-anomaly/workflows/detection-gemini-incident.json`
- `tuanmartin-MeCoLog-8c446ac/requirements.txt`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 7. Xây dựng Benchmark và phương pháp đánh giá

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## A — Benchmark phương pháp

BGL source checkpoint 100 episode; HDFS development/final support pools 40 và query 200 mỗi split, disjoint theo BlockId/rawline. Protocol khóa seed 1000–1019, shots 10/lớp, boundary 4, min_cluster 2, threshold 0. Kết quả final lấy recovery do lần đầu lỗi NumPy int 32 serialization; bảo toàn incident trail và không tuning sau final. Nguồn `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_evaluation_locked_seed123/incident.json`, `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/recovery_manifest.json`.

## B — Benchmark LLM

Cohort development có 5 cấu hình×2 repetitions=10 case,2 Normal/8 fault,20 Single/Crossslots. Snapshot pairing SAME_TRACE_ORDER_PROJECTION, Single UNKNOWN/Cross PARTIAL. Freeze giữ byte của snapshot/reference/scoring protocol nhưng reference labels đều DERIVED_UNVERIFIED; independently_verified 0 và formal split BLOCKED_PROTOCOL_MISMATCH. Run hiện có được ghi DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK. Nguồn `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json`, `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`.

## Scoring LLM và mẫu số

Primary là mean paired Cross−Single exact RCA trên fault pair hai output valid ANALYZED và reference resolved; exact cần mechanism/root service/evidence đúng. Sensitivity báo exact/8 fault planned, các outcome ngoài correct tính 0; primary null nếu không có scorable pair. Evidence support và unsupported claim rate cần claim-level review. Abstention, provider failure, invalid, missing và Normal false attribution báo riêng. Không tạo quality score từ validator hay trạng thái ANALYZED. Nguồn `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json`.

## C — Benchmark hệ thống

Local campaign pipeline_evaluation_001 có 1 Normal+4 fault Processing/Database/Timeout/Cascade, riêng mẫu số 5 business trace. Phép đo gồm detection match, package reconciliation, incident/report counts, timestamp latency, replay/restart generation counts và 6 resource snapshots. Scenario Unavailable/Retry có collection evidence khác nhưng không tự đưa vào campaign 5 ca. Full isolated Stage 9.7 cũ còn PREPARATION_ONLY và plan hash lệch; không dùng local campaign thay toàn bộ acceptance plan cũ. Nguồn `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`, `thesis-log-anomaly/experiments/system_e2e_9_7/limitations.json`.

## Khả năng tái lập và integrity

Phải phân biệt hash khóa byte với canonical lock hash, code hiện tại với code tại lúc chạy và kết quả descriptive với formal comparability. evidence/historical_integrity_checks.csv giữ cả mismatch; không sửa source/protocol để làm PASS. Không rerun HDFS final hoặc live LLM để lấp bằng chứng trong quá trình tạo tài nguyên.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D20 | Single-service và Cross-service Context | diagrams/20_single_cross_context.pdf | fig:single-cross-context |
| D27 | Kiến trúc ba nhóm Benchmark | diagrams/27_benchmark_architecture.pdf | fig:benchmark-pipeline |
| D28 | Quy trình xây dựng Benchmark LLM | diagrams/28_benchmark_building.pdf | fig:benchmark-building |
| D29 | Đánh giá LLM Single-service / Cross-service | diagrams/29_llm_paired_evaluation.pdf | fig:llm-paired-evaluation |
| C18 | Độ bao phủ Single / Cross context | charts/18_context_coverage.pdf | fig:context-coverage |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T02 | Cấu hình môi trường thực nghiệm | tables/02_experiment_environment.tex | tab:experiment-environment |
| T04 | Thống kê dataset và cohort | tables/04_dataset_statistics.tex | tab:dataset-statistics |
| T20 | Danh sách Benchmark Scenario | tables/20_benchmark_scenarios.tex | tab:benchmark-scenarios |
| T21 | Cấu trúc dữ liệu Benchmark | tables/21_benchmark_dataset_structure.tex | tab:benchmark-dataset-structure |
| T22 | Phương pháp gán nhãn Ground Truth | tables/22_ground_truth_labeling.tex | tab:ground-truth-labeling |
| T23 | Các chỉ số đánh giá Benchmark | tables/23_benchmark_metrics.tex | tab:benchmark-metrics |

## Công thức và thuật toán

Các nhãn công thức: `eq:precision`, `eq:recall`, `eq:f1`, `eq:fpr`.
- `A10`: [Length-Aware Multi-Prototype (LA-MP)](../algorithms/10_length_aware_multi_prototype.md).
- `A14`: [Context Retrieval](../algorithms/14_context_retrieval.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/app/context_store.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_DATASET_FREEZE.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_REFERENCE_LABELS.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/GROUND_TRUTH_PROTOCOL.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/1371a475e726accb6eb78e66c8d60be4/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/1371a475e726accb6eb78e66c8d60be4/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/2c6cdbfd96c961845e8de9d9992e7b6c/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/2c6cdbfd96c961845e8de9d9992e7b6c/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/33a18e3bcbb3770cccb2fd265c3d558f/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/33a18e3bcbb3770cccb2fd265c3d558f/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/4edfedcd68661d340a39fa095801d80c/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/4edfedcd68661d340a39fa095801d80c/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/6317b3cfd046f6a225b6bb599b74a608/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/6317b3cfd046f6a225b6bb599b74a608/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/9253cc9ec0eac69e42208bc340942c69/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/9253cc9ec0eac69e42208bc340942c69/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/bc13a751d11b8b4b3115753be0620a62/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/bc13a751d11b8b4b3115753be0620a62/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/ddc0fc6e6329639fcf1ff872cc963fb8/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/ddc0fc6e6329639fcf1ff872cc963fb8/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/f06659d95c6507b75eb0a87ddbff392d/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/f06659d95c6507b75eb0a87ddbff392d/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/fcb8317f0f3ab06ce7a33b010f8b77b8/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/fcb8317f0f3ab06ce7a33b010f8b77b8/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/evaluation_manifest.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json`
- `thesis-log-anomaly/experiments/ground_truth.json`
- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/plan.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `thesis-log-anomaly/experiments/run_scenario.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py`
- `tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/hdfs_protocol_seed123.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/support_stability.py`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 8. Kết quả thực nghiệm và thảo luận

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Kết quả HDFS

Từ 8.000 predictions/40 run đã lưu, tính lại confusion counts, Precision/Recall/F1/MacroF 1/AUC/AP/FPR khớp toàn bộ. Single → LA-MP: BinaryF 1 0,6473 → 0,7897; ROC-AUC 0,6104 → 0,9116; AP 0,7479 → 0,9363; Recall 0,4900 → 0,8675. Precision giảm 0,9603 → 0,7347 và FPR tăng 2,65% → 34,15%. Mean±SD chi tiết T08/C03–C06, source `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`.

## Theo seed và độ dài

F1/AUC cải thiện 20/20 cặp seed; MacroF 1 giảm 9/20 seed dù mean tăng 0,7152 → 0,7566. LA-MP F1 SD 0,0891 lớn hơn Single 0,0256; không mô tả là ổn định hơn trên mọi metric. Recall tăng rõ ở Anomaly 20–29 events; đây là hậu kiểm, không điều chỉnh boundary. C07–C14, T09–T11. Độ dài query không được dùng để route prototype; source pre_final_audit.py.

## Domain shift

Pilot 14 trace/62 event có 638/700 vị trí padding, HDFS replay 62/62 fallback và 58/58 key OOV. Catalog positional giảm key OOV 0/58 nhưng không chứng minh ý nghĩa tham số tương đương BGL. Bản split development/evaluation thiếu Normal, support không đủ Anomaly dài, toàn 14 snapshot partial. Vì vậy MeCoLog NOT_READY_FOR_SCORING là điều kiện đúng với bằng chứng. Source `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`, C15/C16.

## LLM Single/Cross development

20/20 slot có output hợp lệ,25 API attempts/5 retries. Single ANALYZED 2/10 và Cross 6/10; insufficient 8/10 và 4/10. Trung vị latency attempt cuối 3212,57 ms/3681,42 ms; Single input/output 7656/7270 token, Cross 10152/9256 token. Các số này mô tả output và tài nguyên của run, không phải RCA Accuracy. 19/20 có warning review. Chưa có ESR/UCR/quality score độc lập hoặc billing cost. Source `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`, C18/C19/C21/C22.

## Hệ thống tổng thể local live

Detection match 5/5; Normal 0 incident/0 generation;4 fault 4 incident/4 report hợp lệ/4 workflow COMPLETED. RCA 3 ANALYZED/1 INSUFFICIENT, suspected service khớp nhãn scenario 2/4 fault. Timeout chọn Order trong khi Product gây chậm: model nhận diện caller symptom, chưa đúng root service của scenario. Report latency 28,875–45,492 s tính từ Order completion, clocks chưa hiệu chuẩn. Replay/restart giữ 4 generation. Source `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`; C23–C25/T26.

## Giới hạn suy luận

Chỉ một mẫu mỗi scenario trong local E2E, bốn fault RCA chưa được chấm độc lập. Resource samples rời rạc và Kibana tạm dừng khi đo. Không gọi service-match 2/4 là exact RCA accuracy. Không cộng test counts giữa suite chồng lấn. Hash source LLM theo plan cũ và một số run không khớp checkout hiện tại, do đó không tuyên bố reproducibility formal đầy đủ; xem VERIFICATION_REPORT.md.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| C03 | Precision, Recall và F1 | charts/03_precision_recall_f1.pdf | fig:precision-recall-f1 |
| C04 | Macro F1 | charts/04_macro_f1.pdf | fig:macro-f1 |
| C05 | ROC-AUC và Average Precision | charts/05_roc_auc_ap.pdf | fig:roc-auc-ap |
| C06 | False Positive Rate | charts/06_false_positive_rate.pdf | fig:false-positive-rate |
| C07 | Confusion Matrix Single-Prototype | charts/07_confusion_single.pdf | fig:confusion-single |
| C08 | Confusion Matrix LA-MP | charts/08_confusion_length_two.pdf | fig:confusion-length-two |
| C09 | Recall theo độ dài session | charts/09_recall_by_length.pdf | fig:recall-by-length |
| C10 | FPR theo độ dài session | charts/10_fpr_by_length.pdf | fig:fpr-by-length |
| C11 | F1 theo random seed | charts/11_f1_by_seed.pdf | fig:f1-by-seed |
| C12 | ROC-AUC theo random seed | charts/12_auc_by_seed.pdf | fig:auc-by-seed |
| C13 | Boxplot độ ổn định F1 | charts/13_stability_boxplot.pdf | fig:stability-boxplot |
| C15 | Domain shift và thiếu lớp trong split | charts/15_domain_shift_split.pdf | fig:domain-shift-split |
| C16 | Tỷ lệ OOV, padding và fallback | charts/16_oov_padding_fallback.pdf | fig:oov-padding-fallback |
| C19 | Trạng thái phân tích LLM | charts/19_llm_analysis_status.pdf | fig:llm-analysis-status |
| C20 | Thống kê kiểm thử theo campaign | charts/20_documented_tests.pdf | fig:documented-tests |
| C21 | Latency LLM Single / Cross | charts/21_llm_latency.pdf | fig:llm-latency |
| C22 | Token LLM Single / Cross | charts/22_llm_tokens.pdf | fig:llm-tokens |
| C23 | Kết quả hệ thống tổng thể | charts/23_system_e2e_outcomes.pdf | fig:system-e2e-outcomes |
| C24 | Latency hệ thống tổng thể | charts/24_pipeline_latency.pdf | fig:pipeline-latency |
| C25 | Tài nguyên hệ thống lấy mẫu | charts/25_sampled_resource_usage.pdf | fig:sampled-resource-usage |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T08 | Kết quả thực nghiệm HDFS final: Mean ± SD | tables/08_experiment_results.tex | tab:experiment-results |
| T09 | Confusion Matrix trung bình mỗi seed | tables/09_confusion_matrices.tex | tab:confusion-matrices |
| T10 | Kết quả theo độ dài session | tables/10_length_results.tex | tab:length-results |
| T11 | Kết quả theo từng random seed | tables/11_seed_results.tex | tab:seed-results |
| T24 | Kết quả LLM development đã lưu | tables/24_llm_evaluation_results.tex | tab:llm-evaluation-results |
| T25 | Kết quả kiểm thử theo module/campaign | tables/25_module_test_results.tex | tab:module-test-results |
| T26 | Kết quả End-to-End live local | tables/26_end_to_end_results.tex | tab:end-to-end-results |

## Công thức và thuật toán

Các nhãn công thức: `eq:f1`, `eq:fpr`.
- `A10`: [Length-Aware Multi-Prototype (LA-MP)](../algorithms/10_length_aware_multi_prototype.md).
- `A15`: [LLM Analysis](../algorithms/15_llm_analysis.md).
- `A16`: [Evidence Validation](../algorithms/16_evidence_validation.md).

## Nguồn bằng chứng và phạm vi xác minh

- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/LLM_VERIFICATION.md`
- `thesis-log-anomaly/docs/SCORING_READINESS.md`
- `thesis-log-anomaly/docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md`
- `thesis-log-anomaly/docs/STAGE_9_6_INCIDENT_MANAGEMENT.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/docs/VERIFICATION.md`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/01-case-01-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/02-case-01-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/03-case-07-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/04-case-07-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/05-case-10-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/06-case-10-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/07-case-08-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/08-case-08-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/09-case-04-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/10-case-04-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/11-case-03-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/12-case-03-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/13-case-09-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/14-case-09-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/15-case-06-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/16-case-06-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/17-case-05-single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/18-case-05-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/19-case-02-cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/results/20-case-02-single_service.json`
- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/results.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_predictions.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_runs.csv`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.


---

# Chương 9. Kết luận và hướng phát triển

Tài nguyên trích xuất ngày 29/11/2026 (Asia/Saigon). Nội dung là cơ sở viết báo cáo, cần ghép với mẫu trường và phần tổng quan học thuật đã kiểm thư mục.

## Kết quả đạt được

Bộ tài nguyên xác lập ba đóng góp có ranh giới: khảo sát baseline MeCoLog, cải tiến LA-MP ở inference và hệ thống tự động Microservices với rules/LLM/Incident. LA-MP cải thiện ranking và Recall trên HDFS subset đã khóa, kèm chi phí FPR. Luồng AUTO fallback Rule-based đã có artifact live từ log tới dashboard, giữ evidence binding và idempotency trong phạm vi lab.

## Các mục chưa hoàn thành

MeCoLog Microservices scoring chưa được domain validation/approved support protocol; model-ready routing mới được test double. LLM formal benchmark chưa có independent ground-truth/claim scoring; Stage 9.7 isolated campaign chưa có full live acceptance và plan hash còn lệch. Open AI real provider chưa có live evidence. Human verification và automatic remediation chưa được triển khai. Xem T27/T29 và SYSTEM_STATUS_MATRIX.md.

## Hướng phát triển có căn cứ

Trước hết xác minh độc lập nhãn/reference/grouping và claim support, giữ run development khỏi blind benchmark. Xây cohort support/development/evaluation Microservices có đủ lớp và cơ chế độc lập, đánh giá biểu diễn/padding/domain trước mở scoring. Thử calibration threshold trên development mới để nghiên cứu trade-off FPR, không chỉnh HDFS final. Mở rộng E2E độc lập cho lỗi context/provider/infrastructure, đo clock offset và resource liên tục. Mọi kiến trúc mới nếu đưa vào tương lai phải ghi Proposed Architecture, không ghép vào sơ đồ actual.

## Tính minh bạch

Giữ sự cố final serialization/recovery và mismatch integrity trong phần tái lập; báo đúng NOT_AVAILABLE/NOT_TESTED_LIVE. Các tài nguyên được tạo từ dữ liệu lưu sẵn; không thay source, checkpoint, dataset, labels hay protocol và không thực thi hệ thống hoặc API ngoài. Nguồn ràng buộc: SOURCE_BASELINE.sha 256, ASSET_MANIFEST.sha 256, VERIFICATION_REPORT.md.

## Danh sách hình

| Mã | Hình | File vector | Label |
| --- | --- | --- | --- |
| D08 | So sánh hai cách dựng prototype | diagrams/08_prototype_comparison.pdf | fig:prototype-comparison |
| D11 | Kiến trúc tổng thể hệ thống | diagrams/11_system_architecture.pdf | fig:system-architecture |

## Danh sách bảng

| Mã | Bảng | LaTeX | Label |
| --- | --- | --- | --- |
| T27 | Tổng hợp trạng thái triển khai | tables/27_implementation_status.tex | tab:implementation-status |
| T29 | Hạn chế kỹ thuật và tính hợp lệ | tables/29_system_limitations.tex | tab:system-limitations |
| T28 | Phần kế thừa, cải tiến và xây dựng mới | tables/28_contributions.tex | tab:contributions |

## Công thức và thuật toán

Chương này không cần thêm công thức ngoài phần dẫn chiếu.

## Nguồn bằng chứng và phạm vi xác minh

- `report_assets/evidence/historical_integrity_checks.csv`
- `thesis-log-anomaly/app/api.py`
- `thesis-log-anomaly/app/gemini_package_api.py`
- `thesis-log-anomaly/app/hybrid_detection.py`
- `thesis-log-anomaly/app/incident_context.py`
- `thesis-log-anomaly/app/llm_analysis.py`
- `thesis-log-anomaly/compose.pipeline-gemini.yaml`
- `thesis-log-anomaly/compose.yaml`
- `thesis-log-anomaly/docs/AUTOMATIC_PIPELINE_EVALUATION.md`
- `thesis-log-anomaly/docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md`
- `thesis-log-anomaly/docs/INCIDENT_API_CONTRACT.md`
- `thesis-log-anomaly/docs/LLM_VERIFICATION.md`
- `thesis-log-anomaly/docs/MECOLOG_HANDOFF.md`
- `thesis-log-anomaly/docs/PROJECT_PROGRESS.md`
- `thesis-log-anomaly/docs/STAGE_9_7_READINESS.md`
- `thesis-log-anomaly/experiments/benchmark_7a8/benchmark_lock_readiness.json`
- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`
- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`
- `tuanmartin-MeCoLog-8c446ac/README.md`
- `tuanmartin-MeCoLog-8c446ac/model.py`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/RECOVERY_REPORT.md`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery_seed123/final_summary.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json`
- `tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/thesis_results/METHODOLOGY.md`

Các đường dẫn tính từ workspace root. Phạm vi dòng/hàm nằm trong metadata từng hình/bảng và evidence/source_symbols.json. Bằng chứng live là artifact quá khứ, không xác nhận runtime hiện tại.
