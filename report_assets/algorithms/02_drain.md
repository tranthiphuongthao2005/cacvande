# Drain và DrainAdapter

**Đóng góp:** Drain là kế thừa; DrainAdapter là wrapper tái lập.

**Mục đích:** Tách phần cố định và phần biến đổi của thông điệp log bằng cây prefix độ sâu cố định.

**Input:** Log line theo format BGL/HDFS; mask regex; tập training để fit cây.

**Output:** Event(line_id, event_id, template, parameters); event_id là 8 ký tự MD 5 của template.

## Quy trình triển khai

1. Parse header bằng regex của domain và lấy Content; sai format hoặc Content rỗng thì dừng.
2. Mask explicit assignments, token có kiểu và regex domain; tokenize.
3. Fit: treeSearch; nếu chưa match thì tạo Logcluster và thêm prefix tree; nếu match thì getTemplate merge wildcard.
4. Transform: dùng training cluster hoặc treeSearch trên cây freeze; không cập nhật tree.
5. Nếu không match: dùng chuỗi tokens làm fallback template; extract parameters từ Content/template.

## Công thức theo mã

Code cấu hình `depth=4`, `st=0.5`. Drain gốc so tỉ lệ token giống nhau trong `seqDist` và dùng `fastMatch`; không coi fallback là match học được.

## Pseudocode

```text
01  Parse header bằng regex của domain và lấy Content; sai format hoặc Content rỗng thì dừng.
02  Mask explicit assignments, token có kiểu và regex domain; tokenize.
03  Fit: treeSearch; nếu chưa match thì tạo Logcluster và thêm prefix tree; nếu match thì getTemplate merge wildcard.
04  Transform: dùng training cluster hoặc treeSearch trên cây freeze; không cập nhật tree.
05  Nếu không match: dùng chuỗi tokens làm fallback template; extract parameters từ Content/template.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

Pilot Microservices ghi 62/62 event fallback khi replay cây HDFS đã khớp 3.962 raw training line. Nguồn: `thesis-log-anomaly/experiments/micro_compatibility_seed123.json`.

## Hạn chế

Cú pháp raw HDFS không phù hợp JSON Microservices. Fit và transform phải tách; MD 5 template rút gọn là định danh nội bộ, không phải primitive bảo mật.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py:39-99 (DrainAdapter)`
- `tuanmartin-MeCoLog-8c446ac/Drain.py:32-350 (LogParser)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py:39-99 (DrainAdapter)`.

```python
class DrainAdapter:
    def __init__(self, domain):
        self.parser = LogParser(FORMATS[domain], depth=4, st=0.5, rex=MASKS[domain])
        _, self.pattern = self.parser.generate_logformat_regex(FORMATS[domain])
        self.root = Node()
        self.training_clusters = {}
        self.events = {}
        self.fitted = False

    def content(self, line):
        match = self.pattern.fullmatch(line.text)
        if not match or not match["Content"].strip():
            raise ValueError(f"Drain format mismatch or empty Content at raw line {line.id}")
        return " ".join(match["Content"].split())

    def tokens(self, content):
        def mask_assignment(match):
            prefix_length = match.start("value") - match.start()
            return match.group()[:prefix_length] + "<*>"

        def mask_typed_token(match):
            token = match.group()
            return "<*>" if parameter_type(token) != STR else token

        masked = EXPLICIT.sub(mask_assignment, content)
        masked = re.sub(r"\S+", mask_typed_token, masked)
        return self.parser.preprocess(masked).split()

    @staticmethod
    def unique_lines(sequences):
        lines = {line.id: line for seq in sequences for line in seq.lines}
        return (lines[line_id] for line_id in sorted(lines))

    def fit(self, sequences):
        if self.fitted:
            raise ValueError("Drain adapter is already fitted")
        for line in self.unique_lines(sequences):
            content = self.content(line)
            tokens = self.tokens(content)
            cluster = self.parser.treeSearch(self.root, tokens)
            if cluster is None:
                cluster = Logcluster(tokens, [])
                self.parser.addSeqToPrefixTree(self.root, cluster)
            else:
                cluster.logTemplate = self.parser.getTemplate(tokens, cluster.logTemplate)
            self.training_clusters[line.id] = cluster
        self.fitted = True

    def transform(self, sequences):
        if not self.fitted:
            raise ValueError("Fit Drain before transform")
        for line in self.unique_lines(sequences):
            content = self.content(line)
            tokens = self.tokens(content)
            cluster = self.training_clusters.get(line.id)
            if cluster is None:
                cluster = self.parser.treeSearch(self.root, tokens)
            template = " ".join(tokens if cluster is None else cluster.logTemplate)
            event_id = hashlib.md5(template.encode("utf-8")).hexdigest()[:8]
            self.events[line.id] = Event(line.id, event_id, template, extract_parameters(content, template))
        return self.events
```
