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
