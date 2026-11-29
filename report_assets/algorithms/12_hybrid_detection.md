# Hybrid Detection

**Đóng góp:** Xây dựng mới; nối phần nghiên cứu qua readiness gate.

**Mục đích:** Chọn model hoặc rules dựa readiness và mode với lý do fallback rõ.

**Input:** Mode AUTO/RULE_BASED/MECOLOG_ONLY; trace_id; store; model adapter và ModelReadiness.

**Output:** HybridResult: requested/executed mode, fallback, readiness, status/error.

## Quy trình triển khai

1. RULE_BASED bỏ model gate; AUTO/MECOLOG_ONLY kiểm domain, approved runtime, runtime, checkpoint/config.
2. MECOLOG_ONLY bị chặn trả 503 NOT_READY_FOR_SCORING trước fetch snapshot.
3. Đọc một snapshot; nếu chọn model thì normalize input, kiểm compatible và evidence IDs.
4. AUTO model thành công giữ cả normal/anomaly; input/model lỗi thì chạy rules cùng snapshot.
5. Ghi fallback reason, executed_mode; snapshot failure không giả thành normal.

## Công thức theo mã

Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.

## Pseudocode

```text
01  RULE_BASED bỏ model gate; AUTO/MECOLOG_ONLY kiểm domain, approved runtime, runtime, checkpoint/config.
02  MECOLOG_ONLY bị chặn trả503 NOT_READY_FOR_SCORING trước fetch snapshot.
03  Đọc một snapshot; nếu chọn model thì normalize input, kiểm compatible và evidence IDs.
04  AUTO model thành công giữ cả normal/anomaly; input/model lỗi thì chạy rules cùng snapshot.
05  Ghi fallback reason, executed_mode; snapshot failure không giả thành normal.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Năm ca pipeline saved: requested=AUTO, executed=RULE_BASED, reason=DOMAIN_NOT_VALIDATED; MECOLOG_ONLY chưa được dùng live scoring.

## Hạn chế

Model-ready path được kiểm qua test double; không đồng nghĩa MeCoLog inference live. Snapshot PIT không tự bảo đảm đủ input của PreparedScoring.

## File và hàm thực tế

- `thesis-log-anomaly/app/hybrid_detection.py:128-149 (route)`
- `thesis-log-anomaly/app/hybrid_detection.py:22-39 (ModelReadiness)`
- `thesis-log-anomaly/app/hybrid_detection.py:151-179 (score)`

## Trích đoạn thực thi

Nguồn đối chiếu: `thesis-log-anomaly/app/hybrid_detection.py:128-149 (route)`.

```python
    def route(self, trace_id, mode, load_snapshot, started=None):
        state = RoutingState(trace_id, mode, perf_counter() if started is None else started,
                             None if mode == "RULE_BASED" else self.readiness)
        if mode != "RULE_BASED":
            state.blocked = self.blocker()
        if mode == "MECOLOG_ONLY" and state.blocked:
            return state.failure(503, "NOT_READY_FOR_SCORING")

        rule_selected = mode == "RULE_BASED" or state.blocked is not None
        try:
            snapshot = load_snapshot(trace_id)
        except SnapshotFailure as exc:
            return state.failure(exc.status, exc.code)

        if not rule_selected:
            status, output = self.score(state, snapshot)
            if status == 200 or mode == "MECOLOG_ONLY":
                return status, output
        try:
            return 200, state.wrap(self.rule_engine(trace_id, snapshot, state.started), "RULE_BASED")
        except Exception:
            return state.failure(500, "RULE_EXECUTION_ERROR", "RULE_BASED")
```
