# C18. Độ bao phủ Single / Cross context

**Chú thích hình:** Số event trong từng cặp context Single-service và Cross-service.

**Nhận xét:** Cross bổ sung log các service cùng trace; việc có nhiều event hơn không tự chứng minh RCA đúng. Completeness trong cohort vẫn là Single UNKNOWN và Cross PARTIAL.

**Phạm vi:** VERIFIED_SAVED_DATA. Chương 7. Label `fig:context-coverage`.

**Nguồn:**

- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/33a18e3bcbb3770cccb2fd265c3d558f/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/33a18e3bcbb3770cccb2fd265c3d558f/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/f06659d95c6507b75eb0a87ddbff392d/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/f06659d95c6507b75eb0a87ddbff392d/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/2c6cdbfd96c961845e8de9d9992e7b6c/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/2c6cdbfd96c961845e8de9d9992e7b6c/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/9253cc9ec0eac69e42208bc340942c69/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/9253cc9ec0eac69e42208bc340942c69/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/ddc0fc6e6329639fcf1ff872cc963fb8/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/ddc0fc6e6329639fcf1ff872cc963fb8/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/1371a475e726accb6eb78e66c8d60be4/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/1371a475e726accb6eb78e66c8d60be4/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/4edfedcd68661d340a39fa095801d80c/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/4edfedcd68661d340a39fa095801d80c/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/bc13a751d11b8b4b3115753be0620a62/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/bc13a751d11b8b4b3115753be0620a62/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/6317b3cfd046f6a225b6bb599b74a608/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/6317b3cfd046f6a225b6bb599b74a608/single_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/fcb8317f0f3ab06ce7a33b010f8b77b8/cross_service.json`
- `thesis-log-anomaly/experiments/benchmark_7a7/inference_snapshots/fcb8317f0f3ab06ce7a33b010f8b77b8/single_service.json`

**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.
