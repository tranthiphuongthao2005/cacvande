# Workflow n 8 n và Dispatcher

**Đóng góp:** Xây dựng mới.

**Mục đích:** Điều phối package analysis có binding/idempotency từ queue bền.

**Input:** READY_FOR_ANALYSIS package; request binding; webhook token; worker settings.

**Output:** Workflow state/result, execution ID và incident handoff.

## Quy trình triển khai

1. Trigger SQLite enqueue_workflow_package tạo job theo package_id unique.
2. Dispatcher claim job/lease và gửi production webhook với binding/hash/context payload.
3. n 8 n Webhook → HTTP Request /analyze/package → Respond; adapter kiểm token và idempotency/replay.
4. Gemini adapter claim generation budget theo job_id và run_id; expiry/max calls tồn tại qua restart.
5. Dispatcher parse/validate envelope và commit workflow_results; handoff chỉ đọc committed results.
6. Timeout có thể là outcome unknown; không tự gọi lại model khi không biết lần trước đã thực thi.

## Công thức theo mã

Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.

## Pseudocode

```text
01  Trigger SQLite enqueue_workflow_package tạo job theo package_id unique.
02  Dispatcher claim job/lease và gửi production webhook với binding/hash/context payload.
03  n8n Webhook → HTTP Request /analyze/package → Respond; adapter kiểm token và idempotency/replay.
04  Gemini adapter claim generation budget theo job_id và run_id; expiry/maxcalls tồn tại qua restart.
05  Dispatcher parse/validate envelope và commit workflow_results; handoff chỉ đọc committed results.
06  Timeout có thể là outcome unknown; không tự gọi lại model khi không biết lần trước đã thực thi.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Pipeline source workflow active=false nhưng runtime receipt/ảnh ghi Published workflow;4 execution 25–28. Replay webhook giữ cùng report và 4 generation.

## Hạn chế

Không có transaction xuyên n 8 n/source/destination DB. Source workflow exported inactive không tự chứng minh Published; phải dẫn receipt. Provider generation lỗi/unknown có thể cần review thủ công.

## File và hàm thực tế

- `thesis-log-anomaly/app/workflow_dispatcher.py:78-140 (Dispatcher)`
- `thesis-log-anomaly/app/gemini_package_api.py:22-42 (GenerationBudget)`
- `thesis-log-anomaly/app/workflow_models.py:97-114 (validate_result)`

## Trích đoạn thực thi

Nguồn đối chiếu: `thesis-log-anomaly/app/workflow_dispatcher.py:78-140 (Dispatcher)`.

```python
class Dispatcher:
    def __init__(self, settings, store, context, client, *, clock=time.time):
        self.settings, self.store, self.context, self.client = settings, store, context, client
        self.clock = clock
        self.stopping = asyncio.Event()

    async def process(self, claim):
        started = time.perf_counter()
        try:
            package = self.context.read_ready(claim.package_id)
        except (ValueError, RecursionError):
            package = None
        envelope = self.store.before_dispatch(claim, package, self.clock())
        if envelope is None:
            return
        outcome = await self.client.dispatch(envelope)
        state = self.store.dispatch_outcome(claim, self.clock(), outcome.state, outcome.code,
                                            (time.perf_counter() - started) * 1000,
                                            safe_retry=outcome.safe_retry)
        report("workflow_dispatch", package_id=claim.package_id, state=state, webhook_outcome=outcome.code)
        return state

    async def tick(self):
        if self.stopping.is_set():
            return []
        async with asyncio.TaskGroup() as group:
            tasks = [group.create_task(self.process(claim)) for claim in self.store.claims(self.clock())]
        return [task.result() for task in tasks]

    async def run(self, *, once=False):
        if not self.settings.dispatch_enabled:
            report("workflow_status", state="DISABLED", ready=False)
            return
        if self.settings.dispatch_dry_run:
            with self.store.connect() as db:
                count = db.execute("SELECT count(*) FROM analysis_readiness_queue").fetchone()[0]
            report("workflow_status", state="DRY_RUN", ready=False, ready_packages=count)
            return
        self.store.install()
        self.store.mark("STARTING", self.clock())
        state = "STARTING"
        try:
            while not self.stopping.is_set():
                outcomes = await self.tick()
                if any(item in {"DISPATCH_FAILED", "OUTCOME_UNKNOWN", "RETRY_PENDING", "ANALYSIS_FAILED"}
                       for item in outcomes):
                    state = "DEGRADED"
                elif "COMPLETED" in outcomes:
                    state = "RUNNING"
                if state == "STARTING" and not self.stopping.is_set():
                    state = "RUNNING" if await self.client.ready() else "DEGRADED"
                self.store.mark(state, self.clock())
                if once:
                    break
                try:
                    await asyncio.wait_for(self.stopping.wait(), self.settings.poll_interval_seconds)
                except TimeoutError:
                    pass
        except Exception:
            self.store.mark("FAILED", self.clock())
            raise
        self.store.mark("STOPPED", self.clock())
        report("workflow_shutdown", state="STOPPED")
```
