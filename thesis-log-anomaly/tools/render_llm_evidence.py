"""Show or render LLM and Context Retrieval evidence from the saved v4 run."""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
from functools import lru_cache
import json
import os
from pathlib import Path
import subprocess
import sys
from textwrap import wrap


ROOT = Path(__file__).resolve().parents[1]
RUN = Path('experiments/benchmark_7a8r_v4_development_timeout_retry_run_001')
CONTEXT = Path('experiments/benchmark_7a7/runs/cascade-a-r1')
SMOKE = Path('experiments/gemini_smoke_7b1/gemini-smoke-7b1-009.execution.json')
CASE = RUN / 'results/14-case-09-cross_service.json'
MODES = ('single_service', 'cross_service')
MODE_LABELS = dict(zip(MODES, ('Single-Service', 'Cross-Service')))
OUTCOMES = ('ANALYZED', 'INSUFFICIENT_EVIDENCE')
PICTURES = ROOT.parent / 'pictures/llm-context'
VIETNAM_TIME = timezone(timedelta(hours=7))


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def result_rows():
    return [read(path) for path in sorted((ROOT / RUN / 'results').glob('*.json'))]


def context_view(mode):
    raw = read(CONTEXT / f'context-{mode}.json')
    return {key: raw[key] for key in ('trace_id', 'mode', 'selected_service', 'services',
                                     'event_count', 'completeness_status', 'timeline')}


def smoke_view():
    raw = read(SMOKE)
    results = {}
    for mode in MODES:
        row = raw[mode]['result']
        results[mode] = {
            'http_status': row['http_status'], 'status': row['status'],
            **{key: row['response'][key] for key in ('provider', 'model_name', 'analysis_status')},
        }
    return {'approval_id': raw['approval_id'], 'runtime_calls_consumed': raw['runtime_calls_consumed'], **results}


def analysis_view():
    row = read(CASE)
    return {'case_id': row['case_id'], 'mode': row['mode'], 'outcome': row['outcome'],
            **{key: row['parsed_output'][key] for key in ('analysis_status', 'suspected_root_cause_service',
                                                         'suspected_root_cause', 'limitations')}}


def comparison_view():
    rows = result_rows()
    summary = read(RUN / 'summary.json')
    if len(rows) != summary['valid_outputs'] or any(row['outcome'] != 'VALID_OUTPUT' for row in rows):
        raise ValueError('Saved results do not match the run summary')
    counts = Counter((row['mode'], row['parsed_output']['analysis_status']) for row in rows)
    values = {mode: {outcome: counts[mode, outcome] for outcome in OUTCOMES} for mode in MODES}
    if sum(sum(value.values()) for value in values.values()) != len(rows):
        raise ValueError('Unknown mode or analysis status')
    return values


def evidence_view():
    from app.llm_analysis import validate_model
    from tools.run_benchmark_7a8r_v4_retry import inputs

    _, configured = inputs()
    planned = {(slot['sequence'], slot['case_id'], slot['mode']): (prepared, source)
               for slot, _, prepared, source in configured}
    rows = result_rows()
    checked = set()
    requires_review = 0
    for row in rows:
        key = (row['sequence'], row['case_id'], row['mode'])
        prepared, source = planned[key]
        _, warnings = validate_model(row['parsed_output'], prepared)
        if (key in checked or row['source_snapshot'] != source or row['outcome'] != 'VALID_OUTPUT'
                or row['input_event_ids'] != list(prepared.events) or warnings != row['validation_warnings']):
            raise ValueError(f'Saved evidence differs from validation for {key}')
        checked.add(key)
        requires_review += 'CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW' in warnings
    if checked != planned.keys():
        raise ValueError('Saved results do not cover the full plan')

    case = read(CASE)
    prepared, _ = planned[case['sequence'], case['case_id'], case['mode']]
    return {
        'validated_outputs': len(checked), 'planned_outputs': len(planned),
        'requires_claim_review': requires_review, 'api_calls': 0, 'case_id': case['case_id'],
        'validation_warnings': case['validation_warnings'],
        'citations': [
            {'event_id': item['event_id'], 'service': item['service_name'],
             'kind': item['observation']['kind'], 'value': item['observation']['value'],
             'snapshot_status': prepared.events[item['event_id']]['status_code'],
             'snapshot_message': prepared.events[item['event_id']]['message'],
             'snapshot_dependency': prepared.events[item['event_id']]['dependency_service']}
            for item in case['parsed_output']['evidence']
        ],
    }


class Figure:
    WIDTH = 1560
    MARGIN = 62
    INK = '#142941'
    MUTED = '#466178'
    BLUE = '#136BCA'
    PALE = '#CFDEEE'
    LINE = '#D6E1EB'

    def __init__(self, height, title, subtitle):
        from PIL import Image, ImageDraw

        self.height = height
        self.image = Image.new('RGB', (self.WIDTH, height), 'white')
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, self.WIDTH, 10), fill=self.BLUE)
        self.text(self.MARGIN, 49, title, 52, bold=True)
        self.text(self.MARGIN, 119, subtitle, 26, color=self.MUTED)

    @staticmethod
    @lru_cache(maxsize=None)
    def font(size, bold=False, mono=False):
        from PIL import ImageFont

        fonts = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
        name = 'consola.ttf' if mono else 'segoeuib.ttf' if bold else 'segoeui.ttf'
        return ImageFont.truetype(str(fonts / name), size)

    def text(self, x, y, label, size=25, *, bold=False, mono=False, color=None, anchor='lt'):
        self.draw.text((x, y), str(label), font=self.font(size, bold, mono),
                       fill=color or self.INK, anchor=anchor)

    def table(self, y, columns, rows, *, row_height=54):
        left = self.MARGIN
        right = self.WIDTH - self.MARGIN
        end = y + row_height * (len(rows) + 1)
        self.draw.rounded_rectangle((left, y, right, end), 16, fill='#F3F7FB', outline=self.LINE, width=2)
        for x, label in columns:
            self.text(x, y + 16, label, 21, bold=True, color=self.MUTED)
        for row_number, values in enumerate(rows, start=1):
            top = y + row_number * row_height
            self.draw.line((left + 18, top, right - 18, top), fill=self.LINE, width=2)
            for (x, _), (value, mono) in zip(columns, values, strict=True):
                self.text(x, top + 16, value, 22, mono=mono)
        return end

    def finish(self, filename, source):
        self.draw.line((self.MARGIN, self.height - 68, self.WIDTH - self.MARGIN, self.height - 68),
                       fill=self.LINE, width=2)
        self.text(self.MARGIN, self.height - 44, 'Nguồn  ' + source, 19, color=self.MUTED)
        self.image.save(PICTURES / filename, optimize=True)


def render_context(mode, filename):
    context = context_view(mode)
    events = context['timeline']
    figure = Figure(443 + 54 * len(events), f'Truy xuất {MODE_LABELS[mode]}',
                    f'Case-09 · {context["event_count"]} sự kiện · {", ".join(context["services"])} '
                    f'· Completeness {context["completeness_status"]}')
    figure.text(62, 184, f'Trace ID  {context["trace_id"]}', 24, mono=True)
    date = datetime.fromisoformat(events[0]['timestamp']).astimezone(VIETNAM_TIME).strftime('%d/%m/%Y')
    figure.text(1498, 184, date, 24, color=figure.MUTED, anchor='rt')
    columns = ((85, 'Giờ (UTC+7)'), (338, 'Service'), (486, 'HTTP'), (574, 'Sự kiện'), (1050, 'Event ID'))
    rows = []
    for event in events:
        time = datetime.fromisoformat(event['timestamp']).astimezone(VIETNAM_TIME).strftime('%H:%M:%S.%f')
        rows.append(((time, True), (event['service_name'], True), (event['status_code'], True),
                     (event['observation'], True), (event['evidence_event_ids'][0], True)))
    end = figure.table(235, columns, rows)
    note = ('Phạm vi chọn là order. Các dòng lỗi phụ thuộc được ghi từ phía order.' if mode == 'single_service'
            else 'Cùng trace với Single-Service. Cross-Service thấy thêm User 200 và Product 503.')
    figure.text(62, end + 27, note, 24, color=figure.MUTED)
    figure.finish(filename, (CONTEXT / f'context-{mode}.json').as_posix())


def render_smoke():
    smoke = smoke_view()
    model = smoke[MODES[0]]['model_name']
    figure = Figure(573, 'Gọi LLM thật qua Gemini',
                    f'Smoke {smoke["approval_id"]} · {model} · {smoke["runtime_calls_consumed"]} lượt gọi')
    columns = ((85, 'Chế độ'), (380, 'Provider'), (574, 'HTTP'), (710, 'Smoke'), (910, 'Trạng thái phân tích'))
    rows = []
    for mode in MODES:
        row = smoke[mode]
        rows.append(((MODE_LABELS[mode], False), *((row[key], True)
                     for key in ('provider', 'http_status', 'status', 'analysis_status'))))
    end = figure.table(187, columns, rows, row_height=63)
    figure.text(62, end + 33, 'Cả hai chế độ nhận HTTP 200 và qua kiểm tra smoke.', 26, bold=True)
    figure.text(62, end + 76, 'Single-Service trả về thiếu bằng chứng cho ca smoke này.', 24, color=figure.MUTED)
    figure.finish('03-gemini-smoke.png', SMOKE.as_posix())


def render_analysis():
    lines = [part for line in json.dumps(analysis_view(), ensure_ascii=False, indent=2).splitlines()
             for part in wrap(line, width=115, subsequent_indent='      ', drop_whitespace=False)]
    panel_end = 215 + 29 * len(lines)
    figure = Figure(panel_end + 100, 'JSON phân tích nguyên nhân nghi ngờ',
                    'Case-09 · Cross-Service · Trích các trường chính từ đầu ra Gemini v4')
    figure.draw.rounded_rectangle((62, 173, 1498, panel_end), 18, fill='#F3F7FB', outline=figure.LINE, width=2)
    for index, part in enumerate(lines):
        figure.text(88, 198 + 29 * index, part, 22, mono=True)
    figure.finish('04-json-phan-tich.png', CASE.as_posix())


def render_evidence(validation):
    figure = Figure(641, 'Kiểm tra Evidence từ snapshot',
                    f'{validation["validated_outputs"]}/{validation["planned_outputs"]} đầu ra khớp schema và sự kiện '
                    f'· {validation["api_calls"]} lượt gọi API khi kiểm tra lại')
    figure.text(62, 186, 'Hai trích dẫn trong kết quả Cross-Service của case-09', 26, bold=True)
    columns = ((85, 'Event ID'), (515, 'Service'), (660, 'Quan sát của LLM'), (1065, 'Giá trị đối chiếu từ log'))
    rows = []
    for item in validation['citations']:
        snapshot_fact = (f'HTTP {item["snapshot_status"]}' if item['kind'] == 'status'
                         else f'dependency_service = {item["snapshot_dependency"]}')
        rows.append(((item['event_id'], True), (item['service'], True),
                     (f'{item["kind"]} = {item["value"]}', True), (snapshot_fact, True)))
    end = figure.table(235, columns, rows, row_height=62)
    figure.text(62, end + 30, f'{validation["requires_claim_review"]}/{validation["planned_outputs"]} đầu ra vẫn cần '
                'người đọc xác nhận mức hỗ trợ của các nhận định.', 25, bold=True)
    figure.text(62, end + 76, 'Cảnh báo trong ca mẫu  ' + ', '.join(validation['validation_warnings'][:1]),
                22, color=figure.MUTED)
    figure.text(62, end + 112, validation['validation_warnings'][1], 22, mono=True, color=figure.MUTED)
    figure.finish('05-kiem-tra-evidence.png', 'app/llm_analysis.py · snapshot và kết quả của run v4 20/20')


def render_comparison():
    counts = comparison_view()
    figure = Figure(657, 'Single và Cross đưa ra phân tích bao nhiêu lần?',
                    'Kết quả phát triển Gemini v4 · 10 ca ghép cặp · 20/20 đầu ra hợp lệ')
    left, right = 342, 1445
    colors = (figure.BLUE, figure.PALE)
    denominators = {sum(counts[mode].values()) for mode in MODES}
    if len(denominators) != 1 or not all(denominators):
        raise ValueError('The comparison requires equal, nonempty denominators')
    denominator = denominators.pop()
    for (outcome, color, x) in zip(OUTCOMES, colors, (342, 685), strict=True):
        figure.draw.rounded_rectangle((x, 191, x + 25, 216), 5, fill=color)
        figure.text(x + 38, 192, outcome, 24, mono=True)
    for i in range(0, denominator + 1, 2):
        x = left + (right - left) * i / denominator
        figure.draw.line((x, 258, x, 479), fill=figure.LINE, width=2)
        figure.text(x, 503, i, 21, color=figure.MUTED, anchor='mt')
    for mode, y in zip(MODES, (278, 394), strict=True):
        figure.text(62, y + 20, MODE_LABELS[mode], 32, bold=True)
        x = left
        for outcome, color in zip(OUTCOMES, colors, strict=True):
            count = counts[mode][outcome]
            width = (right - left) * count / denominator
            if count:
                figure.draw.rectangle((x, y, x + width, y + 72), fill=color)
                figure.text(x + width / 2, y + 21, f'{count}/{denominator}', 30, bold=True, anchor='mt',
                            color='white' if color == figure.BLUE else figure.INK)
            x += width
    figure.text(62, 550, 'Chỉ số thể hiện tỷ lệ mô hình đưa ra phân tích. Độ chính xác RCA đang chờ chấm độc lập.',
                24, color=figure.MUTED)
    figure.finish('07-so-sanh-single-cross.png', (RUN / 'results/*.json').as_posix())


def main():
    views = {'single': lambda: context_view(MODES[0]), 'cross': lambda: context_view(MODES[1]),
             'gemini': smoke_view, 'analysis': analysis_view, 'evidence': evidence_view,
             'benchmark': lambda: read(RUN / 'summary.json'), 'comparison': comparison_view}
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--show', choices=views)
    action.add_argument('--render', action='store_true')
    parser.add_argument('--project-python', type=Path, default=Path(sys.executable),
                        help='Python with project dependencies (defaults to the current interpreter)')
    args = parser.parse_args()
    if args.show:
        print(json.dumps(views[args.show](), ensure_ascii=True, indent=2))
        return

    result = subprocess.check_output([str(args.project_python.resolve()), '-B', '-m',
                                      'tools.render_llm_evidence', '--show', 'evidence'], cwd=ROOT)
    PICTURES.mkdir(parents=True, exist_ok=True)
    render_context(MODES[0], '01-context-single.png')
    render_context(MODES[1], '02-context-cross.png')
    render_smoke()
    render_analysis()
    render_evidence(json.loads(result))
    render_comparison()
    print(f'Wrote six images to {PICTURES.relative_to(ROOT.parent).as_posix()}')


if __name__ == '__main__':
    main()
