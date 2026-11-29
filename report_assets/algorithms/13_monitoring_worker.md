# Monitoring Worker

**Đóng góp:** Xây dựng mới.

**Mục đích:** Tự phát hiện trace log mới và phát Detection Event bền vững.

**Input:** ES polling settings, checkpoint SQLite, event pages, Detection API.

**Output:** Versioned trace state, saved detection, retry/failure, metrics và context queue trigger.

## Quy trình triển khai

1. Lấy cửa sổ lower/cursor từ store và upper clock; poll PIT pages với overlap.
2. accept_page lưu observed event với dedup/conflict và tăng trace version; advance cursor sau poll hoàn tất.
3. Chờ quiet period; claims dùng token, version và lease để xử lý concurrency/stale completion.
4. Gọi Hybrid AUTO; make_event kiểm eligibility và giữ worker evidence IDs.
5. finish commit result idempotent theo trace/version hoặc failure/retry; trigger context/outbox xử lý tiếp.
6. Restart dùng checkpoint và SQLite đã lưu; lỗi poll đánh dấu DEGRADED, không xóa dữ liệu.

## Công thức theo mã

Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.

## Pseudocode

```text
01  Lấy cửa sổ lower/cursor từ store và upper clock; poll PIT pages với overlap.
02  accept_page lưu observed event với dedup/conflict và tăng trace version; advance cursor sau poll hoàn tất.
03  Chờ quiet period; claims dùng token, version và lease để xử lý concurrency/stale completion.
04  Gọi Hybrid AUTO; make_event kiểm eligibility và giữ worker evidence IDs.
05  finish commit result idempotent theo trace/version hoặc failure/retry; trigger context/outbox xử lý tiếp.
06  Restart dùng checkpoint và SQLite đã lưu; lỗi poll đánh dấu DEGRADED, không xóa dữ liệu.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Live config poll 2 s/quiet 8 s/concurrency 1. Pipeline replay/restart giữ generation count 4 và 4 workflow COMPLETED.

## Hạn chế

Quiet period không chứng minh TRACE_COMPLETE. Polling/queue góp vào latency. Clock wall-time giữa log và API chưa hiệu chuẩn.

## File và hàm thực tế

- `thesis-log-anomaly/app/monitoring_worker.py:23-114 (Worker)`
- `thesis-log-anomaly/app/monitoring_store.py:67-320 (MonitoringStore)`
- `thesis-log-anomaly/app/monitoring_models.py:53-66 (make_event)`

## Trích đoạn thực thi

Nguồn đối chiếu: `thesis-log-anomaly/app/monitoring_worker.py:23-114 (Worker)`.

```python
class Worker:
    def __init__(self, settings, store, poller, detector, *, clock=time.time):
        self.settings, self.store = settings, store
        self.poller, self.detector = poller, detector
        self.clock = clock
        self.stopping = asyncio.Event()

    async def poll_once(self):
        upper = self.clock()
        lower, cursor = self.store.window(upper)
        if lower >= upper:
            return False
        last_id = None
        tie = None

        def persist(hits):
            nonlocal last_id, tie
            last_id = self.store.accept_page(hits, self.clock()) or last_id
            if hits and isinstance(hits[-1], dict):
                last_sort = hits[-1].get("sort")
                # Only the stable producer ID is kept as diagnostic metadata.
                if isinstance(last_sort, list) and len(last_sort) == 3 and isinstance(last_sort[1], str):
                    tie = last_sort[1]

        if await self.poller.poll(lower, upper, persist, self.stopping):
            self.store.advance(cursor, upper, tie, last_id, self.clock())
            return True
        return False

    async def detect_one(self, claim):
        started = time.perf_counter()
        try:
            output = await self.detector.detect(claim.trace_id)
            now = self.clock()
            document = make_event(output, claim, now)
            saved = self.store.finish(claim, now, document=document,
                                      latency_ms=(time.perf_counter() - started) * 1000)
            report("monitoring_detection", trace_id=claim.trace_id, trace_version=claim.version,
                   detection_status=output.detection_status, persisted=saved)
        except DetectionFailure as failure:
            self.store.finish(claim, self.clock(), failure=failure, latency_ms=(time.perf_counter() - started) * 1000)
            report("monitoring_detection_error", trace_id=claim.trace_id, trace_version=claim.version,
                   code=failure.code)

    async def dispatch(self):
        if not self.stopping.is_set():
            async with asyncio.TaskGroup() as group:
                for claim in self.store.claims(self.clock()):
                    group.create_task(self.detect_one(claim))

    async def run(self, *, once=False):
        if not self.settings.enabled:
            report("monitoring_status", state="DISABLED", ready=False)
            return
        if self.settings.dry_run:
            # One bounded query, with no checkpoint, Detection API call or local writes.
            now = self.clock()
            seen = 0

            def count(hits):
                nonlocal seen
                seen += len(hits)

            interval = self.settings.lookback_seconds or self.settings.overlap_seconds
            completed = await self.poller.poll(now - interval, now, count, self.stopping)
            report("monitoring_dry_run", events_fetched=seen, completed=completed, ready=False)
            return

        self.store.open(self.clock())
        self.store.mark("STARTING", self.clock())
        try:
            while not self.stopping.is_set():
                started = time.perf_counter()
                try:
                    if await self.poll_once():
                        self.store.mark("RUNNING", self.clock(), latency=(time.perf_counter() - started) * 1000)
                except PollFailure as failure:
                    self.store.mark("DEGRADED", self.clock(), str(failure),
                                    latency=(time.perf_counter() - started) * 1000)
                    report("monitoring_poll_error", code=str(failure))
                await self.dispatch()
                if once:
                    break
                try:
                    await asyncio.wait_for(self.stopping.wait(), self.settings.poll_interval_seconds)
                except TimeoutError:
                    pass
        except Exception:
            self.store.mark("FAILED", self.clock(), "WORKER_FAILURE")
            raise
        self.store.mark("STOPPED", self.clock())
        report("monitoring_shutdown", state="STOPPED")
```
