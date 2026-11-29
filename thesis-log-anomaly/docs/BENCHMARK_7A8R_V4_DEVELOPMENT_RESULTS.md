# Kết quả chạy phát triển Single/Cross v4 (28/11/2026 UTC)

Nguồn: `experiments/benchmark_7a8r_v4_development_timeout_retry_run_001/`. Dữ liệu là 10 cặp Single/Cross dùng prompt `rca-evidence-v4`, model `gemini-3.1-flash-lite`, giới hạn đầu ra 1.200 token. Phạm vi của run: `DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK`. Đây là run mới hoàn chỉnh, không gộp các kết quả thuận lợi từ run cũ.

| Chỉ số | Single | Cross | Tổng |
|---|---:|---:|---:|
| Slot có đầu ra hợp lệ | 10/10 | 10/10 | 20/20 |
| `ANALYZED` | 2/10 | 6/10 | 8/20 |
| `INSUFFICIENT_EVIDENCE` | 8/10 | 4/10 | 12/20 |
| Trung vị latency đầu ra cuối (ms) | 3.212,57 | 3.681,42 | — |
| Input tokens | 7.656 | 10.152 | 17.808 |
| Output tokens | 7.270 | 9.256 | 16.526 |

Run ghi 25 API attempts và 5 lần thử lại cho 20 slot; log có lỗi upstream 503/504 và đầu ra không hợp lệ, sau đó các slot liên quan được thử lại theo protocol đã khóa. `VALID_OUTPUT` chỉ xác nhận đáp án qua kiểm tra định dạng/đối chiếu sự kiện; `ANALYZED` chỉ biểu thị model đã đưa ra nhận định. Hai chỉ số này không chứng minh RCA đúng. 19/20 kết quả có cảnh báo `CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW`. Trung vị latency nêu trên chỉ tính lần gọi cuối có đầu ra hợp lệ, không tính thời gian chờ/thử lại nên không dùng làm latency toàn luồng. Bộ 10 cặp gồm 2 ca Normal và 8 ca fault; trong 8 ca fault, hiện chỉ case-07/08 có cả hai mode `ANALYZED`, vẫn thiếu xác minh nhãn độc lập. Đáng chú ý, Cross ở case-05/06 nêu service `order` trong khi nhãn tham chiếu dự kiến là `product`; reviewer cần kiểm tra mechanism và bằng chứng trước khi kết luận.

## Trạng thái và việc tiếp theo

1. Hoàn tất bước gọi API và tạo đầu ra: 20/20 slot, 10/10 cặp. Chụp màn hình `LLM_20_Ket_Qua_20_Tren_20.png`: hiển thị lệnh `Get-Content experiments\benchmark_7a8r_v4_development_timeout_retry_run_001\summary.json` cùng kết quả.
2. Rà soát thủ công từng cặp, đối chiếu `parsed_output` và event IDs với snapshot và hồ sơ sự cố. Nhãn tham chiếu hiện là `DERIVED_UNVERIFIED` trên cả 10 ca; `formal_counts` đang có `blind_eligible: 0`, `verified_ground_truth: 0`, `verified_groups: 0`, và `formal_split_status: BLOCKED_PROTOCOL_MISMATCH`. Ghi nhận nhãn được kiểm tra độc lập, trường hợp thiếu bằng chứng, mức hỗ trợ của từng claim và bất đồng giữa người chấm. Chụp `LLM_21_Doi_Chieu_Bang_Chung_10_Cap.png` sau khi hoàn thành bảng review.
3. Từ bảng review đã hoàn tất, chấm root cause theo `docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md`: primary trên fault pairs có cả hai mode hợp lệ `ANALYZED` và reference resolved; sensitivity tính trên cả 8 fault planned, với abstention tính không thành công; báo riêng 2 ca Normal, lỗi provider, latency và chi phí. Chỉ sau bước này mới tạo biểu đồ độ chính xác có nhãn `LLM_22_So_Sanh_Single_Cross_V4.png`. Có thể trình bày số `ANALYZED` 6/10 so với 2/10 ngay bây giờ, nhưng phải ghi đây là *tỷ lệ đưa ra phân tích*, không phải accuracy.
4. Nếu muốn benchmark blind/formal, cần giải quyết `BLOCKED_PROTOCOL_MISMATCH`, xác minh nhãn và phân nhóm độc lập, khóa split và protocol *trước* khi chạy tập mới. Không chuyển 20 đầu ra run phát triển này thành kết quả blind chỉ bằng cách review hậu nghiệm.

Phần đánh giá này không thay cho luồng Detection → Context → Gemini → n8n → Incident và các dashboard. Xem `docs/PROJECT_PROGRESS.md` để theo dõi các việc tích hợp còn lại.
