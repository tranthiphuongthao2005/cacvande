"""Check the dashboard source and its local Elasticsearch data."""

import base64
import json
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
credentials = dict(line.split("=", 1) for line in (ROOT / ".env.elk").read_text().splitlines())
token = base64.b64encode(f"elastic:{credentials['ELASTIC_PASSWORD']}".encode()).decode()


def get(host, path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    request = Request(host + path, data=data, headers={"Authorization": f"Basic {token}",
                                                    "Content-Type": "application/json", "kbn-xsrf": "monitoring"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


if __name__ == "__main__":
    es = "http://127.0.0.1:9200"
    kibana = "http://127.0.0.1:5601"
    print("Kibana:", get(kibana, "/api/status")["status"]["overall"]["level"])
    request_filter = {"bool": {
        "must": [{"match_phrase": {"message": "request_completed"}}],
        "must_not": [{"terms": {"endpoint": ["/health", "/ready"]}}],
    }}
    service_aggs = {
        "errors": {"filter": {"range": {"status_code": {"gte": 500}}}},
        "p95": {"percentiles": {"field": "duration_ms", "percents": [95]}},
    }
    query = {
        "size": 0,
        "query": {"range": {"@timestamp": {"gte": "now-1h"}}},
        "aggs": {"requests": {"filter": request_filter, "aggs": {
            "services": {"terms": {"field": "service_name", "size": 3}, "aggs": service_aggs},
        }}},
    }
    result = get(es, "/thesis-logs-*/_search", query)
    print("Log count (last 1 hour):", result["hits"]["total"]["value"])
    for item in result["aggregations"]["requests"]["services"]["buckets"]:
        print(item["key"], "requests", item["doc_count"], "5xx", item["errors"]["doc_count"],
              "p95_ms", round(item["p95"]["values"]["95.0"], 2))
    dashboard = get(kibana, "/api/saved_objects/dashboard/thesis-monitoring")
    panels = json.loads(dashboard["attributes"]["panelsJSON"])
    assert len(panels) == 4 and len(dashboard["references"]) == 4
    exported = (ROOT / "logging/monitoring-dashboard.ndjson").read_text(encoding="utf-8").splitlines()
    assert len(exported) >= 5
    print("Dashboard panels:", len(panels), "Exported objects:", len(exported))
