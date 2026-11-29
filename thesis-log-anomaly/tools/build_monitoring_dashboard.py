"""Create and export the local Kibana monitoring dashboard."""

import base64
import json
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "logging" / "monitoring-dashboard.ndjson"
KIBANA = "http://127.0.0.1:5601"
credentials = dict(line.split("=", 1) for line in (ROOT / ".env.elk").read_text().splitlines())
token = base64.b64encode(f"elastic:{credentials['ELASTIC_PASSWORD']}".encode()).decode()


def request(path, payload, *, raw=False):
    body = json.dumps(payload).encode()
    headers = {"Authorization": f"Basic {token}", "Content-Type": "application/json",
               "kbn-xsrf": "monitoring-dashboard"}
    with urlopen(Request(KIBANA + path, body, headers, method="POST"), timeout=60) as response:
        return response.read() if raw else json.load(response)


def spec(aggregation, property_path, mark, encoding, transforms=None):
    chart = {"$schema": "https://vega.github.io/schema/vega-lite/v5.json",
             "autosize": {"type": "fit", "contains": "padding"},
             "data": {"url": {"%context%": True, "%timefield%": "@timestamp",
                              "index": "thesis-logs-*", "body": {"size": 0, "aggs": aggregation}},
                      "format": {"property": property_path}},
             "mark": mark, "encoding": encoding}
    if transforms:
        chart["transform"] = transforms
    return json.dumps(chart, ensure_ascii=False)


requests = {"filter": {"bool": {"must": [{"match_phrase": {"message": "request_completed"}}],
                                  "must_not": [{"terms": {"endpoint": ["/health", "/ready"]}}]}}}
service_axis = {"field": "key", "type": "nominal", "title": "Service",
                "sort": ["user", "product", "order"], "axis": {"labelAngle": 0}}
charts = [
    ("Lưu lượng request", spec(
        {"requests": {**requests, "aggs": {"times": {"date_histogram": {
            "field": "@timestamp", "fixed_interval": "1m", "min_doc_count": 1},
            "aggs": {"services": {"terms": {"field": "service_name", "size": 3}}}}}}},
        "aggregations.requests.times.buckets", "bar",
        {"x": {"field": "key", "type": "temporal", "title": "Thời gian",
               "axis": {"format": "%H:%M", "labelAngle": 0, "tickCount": 5,
                        "labelOverlap": True}},
         "y": {"field": "service.doc_count", "type": "quantitative", "title": "Request"},
         "color": {"field": "service.key", "type": "nominal", "title": "Service"}},
        [{"flatten": ["services.buckets"], "as": ["service"]}])),
    ("Tỷ lệ lỗi HTTP 5xx", spec(
        {"requests": {**requests, "aggs": {"services": {"terms": {"field": "service_name", "size": 3},
            "aggs": {"errors": {"filter": {"range": {"status_code": {"gte": 500}}}}}}}}},
        "aggregations.requests.services.buckets", "bar",
        {"x": service_axis, "y": {"field": "error_rate", "type": "quantitative",
                                    "title": "Tỷ lệ 5xx (%)", "scale": {"domain": [0, 100]}},
         "tooltip": [{"field": "doc_count", "title": "Tổng request"},
                     {"field": "errors.doc_count", "title": "Lỗi 5xx"},
                     {"field": "error_rate", "title": "Tỷ lệ (%)", "format": ".1f"}]},
        [{"calculate": "datum.doc_count ? datum.errors.doc_count / datum.doc_count * 100 : 0",
          "as": "error_rate"}])),
    ("Độ trễ p50 và p95", spec(
        {"requests": {**requests, "aggs": {"services": {"terms": {"field": "service_name", "size": 3},
            "aggs": {"latency": {"percentiles": {"field": "duration_ms", "percents": [50, 95]}}}}}}},
        "aggregations.requests.services.buckets", "bar",
        {"x": service_axis, "y": {"field": "duration", "type": "quantitative", "title": "Độ trễ (ms)"},
         "color": {"field": "percentile", "type": "nominal", "title": "Phân vị"},
         "xOffset": {"field": "percentile"}},
        [{"calculate": "datum.latency.values['50.0']", "as": "p50"},
         {"calculate": "datum.latency.values['95.0']", "as": "p95"},
         {"fold": ["p50", "p95"], "as": ["percentile", "duration"]}])),
    ("Tình trạng log theo service", spec(
        {"services": {"terms": {"field": "service_name", "size": 3},
                      "aggs": {"last_seen": {"max": {"field": "@timestamp"}}}}},
        "aggregations.services.buckets", "bar",
        {"x": service_axis, "y": {"field": "doc_count", "type": "quantitative", "title": "Số log"},
         "tooltip": [{"field": "doc_count", "title": "Số log"},
                     {"field": "last_seen.value_as_string", "title": "Log mới nhất"}]})),
]


def main():
    panels = []
    references = []
    for number, (title, chart_spec) in enumerate(charts):
        identifier = f"thesis-monitoring-{number + 1}"
        attributes = {"title": title, "description": "Monitoring Dashboard 10.1",
                      "visState": json.dumps({"title": title, "type": "vega", "aggs": [],
                                               "params": {"spec": chart_spec}}),
                      "uiStateJSON": "{}", "version": 1,
                      "kibanaSavedObjectMeta": {"searchSourceJSON": "{}"}}
        request(f"/api/saved_objects/visualization/{identifier}?overwrite=true",
                {"attributes": attributes})
        panel_id = f"monitoring-panel-{number + 1}"
        panels.append({"version": "8.19.25", "type": "visualization",
                       "gridData": {"x": (number % 2) * 24, "y": (number // 2) * 17,
                                    "w": 24, "h": 17, "i": panel_id},
                       "panelIndex": panel_id, "embeddableConfig": {}, "panelRefName": f"panel_{panel_id}"})
        references.append({"name": f"{panel_id}:panel_{panel_id}", "type": "visualization",
                           "id": identifier})
    dashboard = {"title": "Monitoring Dashboard — Microservices", "description":
                 "User, Product, Order. Dùng bộ lọc thời gian và trace_id để điều tra request.",
                 "hits": 0, "optionsJSON": json.dumps({"hidePanelTitles": False, "useMargins": True}),
                 "panelsJSON": json.dumps(panels), "timeRestore": True,
                 "timeFrom": "now-7d", "timeTo": "now", "version": 1,
                 "kibanaSavedObjectMeta": {"searchSourceJSON": json.dumps(
                     {"query": {"query": "", "language": "kuery"}, "filter": []})}}
    request("/api/saved_objects/dashboard/thesis-monitoring?overwrite=true",
            {"attributes": dashboard, "references": references})
    export = request("/api/saved_objects/_export",
                     {"objects": [{"type": "dashboard", "id": "thesis-monitoring"}],
                      "includeReferencesDeep": True}, raw=True)
    OUTPUT.write_bytes(export)
    print(f"Created dashboard and exported {len(charts)} panels to {OUTPUT.name}")


if __name__ == "__main__":
    main()
