# T02. Cấu hình môi trường thực nghiệm

Chương 7; label `tab:experiment-environment`.

| Hạng mục | Giá trị | Nguồn |
| --- | --- | --- |
| Hệ điều hành | Windows x64; runtime CPU | tuanmartin-MeCoLog-8c446ac/requirements.txt |
| CPU/RAM host (lịch sử) | 12 logical CPUs; 8.048.712 KiB visible RAM | thesis-log-anomaly/docs/STAGE_9_7_READINESS.md |
| Docker VM (lịch sử) | 4 CPU; 6.215.151.616 byte RAM | thesis-log-anomaly/docs/STAGE_9_7_READINESS.md |
| Torch / NumPy / threads | 2.7.1+cpu / 1.26.4 / 2 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json |
| Huấn luyện 100 episodes | 10.7308 s; peak working set train 577.01 MiB | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json |
| Checkpoint | 1 layer; 8 heads; 768D; 32 tensors; strict load đã lưu | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit_seed123/frozen_protocol.json |
| Đợt pipeline live | poll 2 s; quiet 8 s; concurrency 1; Gemini max output 2400 | thesis-log-anomaly/compose.pipeline-gemini.yaml |

Thông tin host là snapshot lịch sử; không đo lại máy hay Docker trong nhiệm vụ này.

Nguồn: tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/baseline100_seed123/training_audit.json; thesis-log-anomaly/docs/STAGE_9_7_READINESS.md
