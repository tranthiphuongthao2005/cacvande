# T07. So sánh Single-Prototype và LA-MP

Chương 4; label `tab:single-vs-lamp`.

| Đặc tính | Single-Prototype | LA-MP | Nguồn |
| --- | --- | --- | --- |
| Encoder/checkpoint | Giống nhau | Giống nhau | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Normal centroid | Một normalized mean | Giữ nguyên một normalized mean | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Anomaly centroid | Một normalized mean toàn Anomaly | ≤4 và >4 event; tối đa hai normalized mean | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Fallback | Không chia nhóm | Nếu một nhóm <2 mẫu: dùng một Anomaly centroid | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Scoring | cos(z,cA) − cos(z,cN) | max_j cos(z,cAj) − cos(z,cN) | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Dùng query length | Không | Không route query theo length | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Ngưỡng | 0, anomaly nếu score>0 | 0, anomaly nếu score>0 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Cosine/query | 2 | Tối đa 3 | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| Bộ centroid float32 768D | 6 KiB | 9 KiB nếu hai Anomaly centroid | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |



Nguồn: tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py; thesis-log-anomaly/app/prototypes.py
