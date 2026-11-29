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
