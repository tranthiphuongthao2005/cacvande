# C16. Tỷ lệ OOV, padding và fallback

**Chú thích hình:** Tỷ lệ OOV key, template fallback và padding của ba biểu diễn pilot.

**Nhận xét:** Catalog positional giảm key OOV từ 58/58 xuống 0/58; 638/700 vị trí vẫn là padding. Không có mẫu số character OOV. Giảm OOV chưa đủ để mở MeCoLog scoring.

**Phạm vi:** VERIFIED_SAVED_DATA. Chương 8. Label `fig:oov-padding-fallback`.

**Nguồn:**

- `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
