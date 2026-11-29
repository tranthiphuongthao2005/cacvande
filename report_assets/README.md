# Tài nguyên báo cáo MeCoLog và hệ thống mở rộng

Đề tài: **NGHIÊN CỨU VÀ MỞ RỘNG HỆ THỐNG MECOLOG TRONG PHÁT HIỆN VÀ PHÂN TÍCH BẤT THƯỜNG LOG MICROSERVICES KẾT HỢP MÔ HÌNH NGÔN NGỮ LỚN**.

Tạo từ workspace ngày 29/11/2026, múi giờ Asia/Saigon. Bộ đầu ra gồm **33 sơ đồ,25 biểu đồ,29 bảng,18 tài liệu thành phần,9 chương,13 ảnh có sẵn**. Có thêm 13 mục ảnh chụp thủ công hướng dẫn. Số lượng sơ đồ gồm 29 yêu cầu và 4 ERD bổ sung.

## Bắt đầu

- `REPORT_CONTENT.md` và `chapters/chapter01.md`–`chapter09.md`: nội dung theo chương, hình/bảng/công thức/thuật toán và bằng chứng.
- `FIGURE_INDEX.md`, `TABLE_INDEX.md`: tìm tài nguyên, caption, label; mỗi hình có `.md` riêng chứa nhận xét khoa học và nguồn.
- `SYSTEM_STATUS_MATRIX.md`, `CONTRIBUTION_MATRIX.md`: phân biệt kế thừa/cải tiến/mới và offline/mock/live/chưa xác minh.
- `BENCHMARK_SUMMARY.md`: ba nhóm Benchmark và trạng thái label/scoring/freeze.
- `DATA_SOURCE_MAPPING.md`, `VERIFICATION_REPORT.md`, `MISSING_EVIDENCE.md`: truy nguồn, integrityvà giới hạn.
- `SCREENSHOT_GUIDE.md`:13 ảnh sẵn có và 13 mụcchụp thủ công; không tự chạy lại hệ thống.

## Overleaf

Upload **OVERLEAF_PACKAGE.zip**, chọn main `latex/example_main.tex` và compiler XeLaTeX. Gói chứa vector PDF, các bảng longtable, pseudocode, công thức và ảnh gốc đã chọn. Để ghép vào mẫu trường, chèn từng `\input{latex/figure_d01.tex}`, `\input{tables/08_experiment_results.tex}`; tham khảo `latex/README.md`. Không đưa secrets/datasets/checkpoints vào Overleaf. Chưa có TeX compiler tại chỗ, nên chưa xác nhận compilation hoặc bố cục theo mẫu trường.

## Đọc đúng kết quả

HDFS final dùng recovery đã lưu; LA-MP tăngF 1/ROC-AUC nhưng tăng FPR 31,50 điểm phần trăm. Microservices live dùng AUTO → RULE_BASED với DOMAIN_NOT_VALIDATED; chưa có MeCoLog scoring live. Gemini development có 20 valid outputs nhưng reference DERIVED_UNVERIFIED, formal protocol BLOCKED; không có quality RCA/ESR/UCR độc lập. Pipeline live local có 5 business cases,4 reports hợp lệ và replay/restart giữ 4 generation. Cost NOT_AVAILABLE. Xem các ràng buộc chi tiết trong BENCHMARK_SUMMARY.md và T 29.

## Tái tạo bộ tài nguyên (offline)

Từ workspace root, dùng Python có numpy, Pillow, reportlab; không import app runtime và không cần Docker/API. Môi trường bundled đã dùng: `C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe`. Không yêu cầu cài package mạng.

```powershell
& "C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe" -B report_assets/source_scripts/rebuild_all.py
```

`rebuild_all.py` chỉ ghi bên trong report_assets và dừng khi research integrity/metrics không khớp. Không huấn luyện/nạp checkpoint/forward/rerun final/test hệ thống/gọi API. `verify_assets.py --check-only` chỉ đọc hash sau tạo gói. Chi tiết phạm vi đọc ở`evidence/SYSTEM_SURVEY.md`.

## Cấu trúc

`diagrams/` .json/.mmd/.png/.pdf/.svg/.md; `charts/` .csv/.png/.pdf/.svg/.md; `tables/` .md/.csv/.tex; `screenshots/` ảnh gốc byte-identical; `algorithms/` .md/.tex/prompt; `chapters/`9 file; `latex/`includes và bib; `source_scripts/`script thuần đọc artifact; `evidence/`inventory, hash, AST, SQL, mapping, metrics, QA.

Kiểm tra hash bộ asset không xóa các mismatch của nguồn cũ. Không publish, commit, push hoặc thay đổi hệ thống trong nhiệm vụ này.
