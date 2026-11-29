# C25. Tài nguyên hệ thống lấy mẫu

**Chú thích hình:** RAM lớn nhất trong các mẫu tài nguyên đã lưu của năm container được chọn.

**Nhận xét:** Elasticsearch và n8n chiếm phần lớn RAM lấy mẫu. Các snapshot rời rạc có thể bỏ lỡ peak CPU/RAM; số đo không phải giới hạn tối đa của hệ thống.

**Phạm vi:** VERIFIED_SAVED_DATA. Chương 8. Label `fig:sampled-resource-usage`.

**Nguồn:**

- `thesis-log-anomaly/experiments/pipeline_evaluation_001/summary.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
