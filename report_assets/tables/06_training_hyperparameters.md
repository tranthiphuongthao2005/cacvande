# T06. Hyperparameter huấn luyện đã lưu

Chương 3; label `tab:training-hyperparameters`.

| Hyperparameter | Đã chạy baseline100 | Mặc định config.py | Nguồn |
| --- | --- | --- | --- |
| episodes | 100 | 2000 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| window_size | 20 | 20 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| k_norm | 2 | 5 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| k_anom | 2 | 5 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| m_query | 1 | 10 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| temperature | 0.07 | 0.2 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| lr | 1e-5 | 1e-05 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| num_layers | 1 | 1 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| param_dim | 8 | 8 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| loss_type | apcl | CLI default: apcl | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| margin_mode | adaptive | adaptive | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| margin_scale | 1.0 | 1.0 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| seed | 123 | 123 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/config.py |
| optimizer | Adam; weight_decay=0 | meta_train.py | tuanmartin-MeCoLog-8c446ac/meta_train.py:377 |
| gradient clipping | max_norm=0.5 | meta_train.py | tuanmartin-MeCoLog-8c446ac/meta_train.py:417 |



Nguồn: tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; tuanmartin-MeCoLog-8c446ac/meta_train.py
