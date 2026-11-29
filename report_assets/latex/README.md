# Sử dụng trên Overleaf

1. Upload nội dung report_assets hoặc OVERLEAF_PACKAGE.zip để diagrams/, charts/, tables/, algorithms/, latex/ nằm ở project root.
2. Chọn compiler **XeLaTeX**, main document **latex/example_main.tex**; root path vẫn là project root, không phải thư mục latex.
3. Nếu ghép vào mẫu trường, chỉ lấy những package chưa có từ preamble.tex; không khai geometry/font lại khi mẫu trường đã quy định.
4. Chèn từng `\input{latex/figure_d01.tex}` hoặc `\input{tables/08_experiment_results.tex}` tại chương tương ứng. `figures.tex` và `tables.tex` là catalog tổng hợp, không cần đưa tất cả vào nội dung chính.
5. Ưu tiên PDF vector; PNG300DPI là fallback. Dùng width=\linewidth và keepaspectratio.
6. Bảng dài dùng longtable, độ rộng cột đã chia theo linewidth; không đặt longtable trong table/resizebox. API/schema có thể đưa phụ lục và cần kiểm dàn trang bằng mẫu trường.
7. Không dùng cùng một label hoặc input cùng công thức ở nhiều chương. references.bib chỉ có nguồn nội bộ có metadata xác minh cục bộ; cần bổ sung bài báo chính thức trước bản báo cáo học thuật cuối.
8. Không có TeX compiler trong runtime hiện tại: đã kiểm cấu trúc và paths, chưa compile XeLaTeX; Overleaf compile là bước kiểm tra còn lại.
