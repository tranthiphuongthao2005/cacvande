# T05. Cấu hình tiền xử lý

Chương 3; label `tab:preprocessing-config`.

| Thành phần | Cấu hình | Nguồn |
| --- | --- | --- |
| Drain | depth=4; st=0,5; fit train; freeze test | tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py:39-99 (DrainAdapter) |
| SBERT | distilbert-base-nli-mean-tokens; mean pooling; 768D; local CPU | tuanmartin-MeCoLog-8c446ac/preprocess/embeddings.py |
| BGL | window=stride=20; start line 15361; 80/20 subset split | tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json |
| HDFS | BlockId session; window=50; shared raw lines excluded | tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py |
| Parameters | NUM/IP/HEX/PATH/STR; P=8; C=16; PAD=0; UNK=1 | tuanmartin-MeCoLog-8c446ac/preprocess/parameters.py |
| Vocab | Fit BGL training only; checkpoint key_vocab_size=12; char_vocab_size=42 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json |
| Số thực | sign(v) × log(1+\|v\|); finite required | tuanmartin-MeCoLog-8c446ac/preprocess/parameters.py:47-51 (normalize_number) |
| Padding/truncation | Zero padding/truncate window; giữ true length/lineage trong manifest | tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py |



Nguồn: tuanmartin-MeCoLog-8c446ac/preprocess/__main__.py; tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/preprocessed_data/manifest.json
