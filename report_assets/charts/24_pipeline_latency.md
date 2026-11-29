# C24. Latency hệ thống tổng thể

**Chú thích hình:** Thời gian từ Order completion đến Detection, Incident và Workflow Result trong bốn ca fault.

**Nhận xét:** Report được lưu sau khoảng 28,87–45,49 s. Thời gian bao gồm ingestion, polling, quiet period và hàng đợi; clock chưa được hiệu chuẩn riêng. Mỗi scenario chỉ có một quan sát.

**Phạm vi:** VERIFIED_SAVED_DATA. Chương 8. Label `fig:pipeline-latency`.

**Nguồn:**

- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
