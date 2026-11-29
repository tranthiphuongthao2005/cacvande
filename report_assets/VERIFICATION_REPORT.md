# Báo cáo xác minh tài nguyên

## Kết quả bộ tài nguyên mới

- Trạng thái kiểm tra tự động: **PASS**.
- 1551 tệp input được đối chiếu SHA-256 cuối nhiệm vụ; số tệp thay đổi: **0**.
- 33 sơ đồ (29 mục yêu cầu +4 panel ERD),25 biểu đồ,29 bảng,18 tài liệu thành phần,9 chương.
- 58 PNG kiểm DPI300 và58PDFvector đã rasterize bằng PDFium; PDF có text/font nhúng; nguồn chỉnh sửa và CSV đầy đủ.
- 118 label LaTeX; duplicate0,unresolved0 nếu asset_statusPASS; paths/input/braces kiểm cấu trúc. **Chưa compile XeLaTeX** vì không có compiler trong runtime.
- 13 ảnh screenshot sao chép nguyên byte từ pictures/, không tạo ảnh thực thi mới. 13 mục chụp thủ công trong SCREENSHOT_GUIDE.md.
- Quét pattern key/privatekey/URLcredentials không in giá trị bí mật; hits: 0. Quét pattern không bảo đảm phát hiện mọi dạng secret; ảnh đã chọn được QA trực quan.

## Số liệu tính lại

Đọc8.000predictions/40run đã lưu từ HDFS final recovery; tính lại TN/FP/FN/TP,Precision/Recall/BinaryF1/MacroF1/ROC-AUC/AP/FPR; sai khác metric: 0. Đối chiếu cả mean/SD với final_summary.json,threshold0,queryIDs cố định vàsupport/queryhash theo cặp seed. SD dùng ddof1; AUC tính bằng cặp positive/negative có half credit cho tie; AP gộp score ties theo descending thresholds. Không nạp model/checkpoint hoặc chạy final evaluation.

LLM development đếm20slot từresults/*.json;Single2ANALYZED/Cross6,20validoutput;usage/latency chỉattemptcuốihợplệ. Context pairs đọc snapshot gốc. Không tự chấm RCA hoặc claim support; không gọi Gemini/OpenAI. Local pipeline numbers lấy summary/results/plan đã lưu; không khởi động Docker hoặc fault.

## Integrity lịch sử — không được bỏ qua

2459 lần đối chiếu tham chiếu hash (có trùng đường dẫn): **2443 PASS / 16 MISMATCH**. Số tệp riêng có mismatch: **5**. Không sửa bytes hay baseline. Danh sách đầy đủ từng tham chiếu trong historical_integrity_checks.csv. Một số path ngắn trong reviewer packet được resolve bằng supporting_evidence.artifacts hoặc unique suffix trong inventory trước khi đối chiếu; không chọn bản thay thế để che mismatch của đường dẫn đã tồn tại.

| File | Expected | Actual | Phạm vi |
| --- | --- | --- | --- |
| thesis-log-anomaly/experiments/system_e2e_9_7/test_plan.json | 2c7feee86a2a0ebc58b57dde3d4a6b6053b52aedd6f285081e75d6cf45756435 | 3207e2f5c61d76f6ebbf69f9f0e9d9c94657d2c36b44713f70e1aea5dad3206e | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/app/llm_analysis.py | 90decdbaaa527ecf47571bc2485917a6f7291c01ea37c3c1b8a3855fe65c0c1d | 99ef30bf0ca065dfaf79fb3927133e4a2a31d9c79bf8f50eb31c526fd5d58126 | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/app/llm_provider.py | 3c3ce219b304f589f7d02afb8b75b3d90fbd94bed108b25e924c9f612c16fc46 | 12b7c96cb5d686812106b457d8cbb15995018b70a76be849fe0f496d3c093f77 | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/app/llm_provider.py | fc21b1d30942005d9b6493f1e0b175dfd7e8e1b542a20beef5caf8dff2d47c61 | 12b7c96cb5d686812106b457d8cbb15995018b70a76be849fe0f496d3c093f77 | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/app/llm_provider.py | cf6f2c1ea236a3b2b029acb2ee7bf9fc122e14bff00bb625c415d34f10621a1f | 12b7c96cb5d686812106b457d8cbb15995018b70a76be849fe0f496d3c093f77 | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/app/llm_provider.py | b6b096577164e1c0677dfeaa9ef2e5cdc1a0ce73ac1265b36ec3439dc311bc44 | 12b7c96cb5d686812106b457d8cbb15995018b70a76be849fe0f496d3c093f77 | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/experiments/gemini_smoke_7b1/private/gemini-smoke-7b1-007.single_service.raw.txt | 4b759176b93bc42253fbf08c908bfaa998571cbceffde5a25896070b9ae3d284 | d3c3ad65d67710e5d88b5532b1b213499c972e3475287ae357ad223f296534f9 | Historical plan/raw artifact mismatch; giữ FAIL |
| thesis-log-anomaly/experiments/gemini_smoke_7b1/private/gemini-smoke-7b1-008.single_service.raw.txt | d7d93f7642a6a5c9d92e6ccd89d5ea2a62849e3e9a7297920fec70baed5cf40b | 309d979079c6bb604403f7f7d89c685cf9b85469bb8b9b266c2ecf44ab819146 | Historical plan/raw artifact mismatch; giữ FAIL |


Các mismatch gồm plan Stage9.7, source LLM theo plan cũ/development và raw response smoke007/008. Không kết luận nguyên nhân của mọi mismatch chỉ là CRLF: code hiện tại còn có thay đổi phiên bản/prompt/runtime. Vì vậy formal full-benchmark reproducibility vẫn FAIL_RETAINED_SCOPED. Thống kê mô tả output LLM đã lưu không đồng nghĩa checkout hiện tại tái tạo được đúng run. Các sourcehash riêng của pipeline_evaluation_001 được kiểm theo plan campaign; bộ nghiên cứu MeCoLog được kiểm theo manifests gốc và không có mismatch.

## Kiểm tra thị giác và giới hạn

Xem VISUAL_QA.md và evidence/pdf_contact_*.png (render từ PDF thật). Các contact sheet là ảnh QA tạo từ tài nguyên, không phải screenshot hệ thống. Nguồn sơ đồ đúng mã hiện có; đầy đủ constraints dùng T14/schema_complete.sql/database_schema_complete.mmd. PDF/PNG dùng cùng geometry nhưng PDF còn được render độc lập để kiểm font.

Không có công cụ TeX nên chưa xác nhận layout/overfull của toàn tài liệu trong template trường; cần compile trên Overleaf. Bibliography hiện chỉ gồm tài liệu nội bộ xác minh cục bộ, chưa có thư mục học thuật đầy đủ. ZIP archive chỉ member-index, checkpoint/weights chỉ hash; không tuyên bố đọc ngữ nghĩa toàn file nhị phân.

## Manifest

ASSET_MANIFEST.sha256 bao phủ mọi output trừ chính manifest. Hash của bộ tài nguyên mới độc lập các hash lịch sử phía trên. Chạy verify_assets.py --check-only chỉ để kiểm checksum output, không khởi động hệ thống hoặc gọi API.
