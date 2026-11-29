import json
import sqlite3
from time import time

from fastapi.testclient import TestClient

from app.incident_workflow import create_app


def test_dashboard_auth_filters_legacy_and_retention(tmp_path, monkeypatch):
    monkeypatch.setenv("DASHBOARD_PASSWORD", "reader-password")
    path = tmp_path / "incidents.db"
    with TestClient(create_app(path, "token-" * 8)) as api:
        assert api.get("/", follow_redirects=False).headers["location"] == "/dashboard"
        with sqlite3.connect(path) as db:
            for identity, created, service in (("new", time(), "order"), ("old", time() - 8 * 86400, "product")):
                result = {"incident_id": identity, "trace_id": "a" * 32, "analysis_mode": "cross_service",
                          "analysis_status": "INSUFFICIENT_EVIDENCE", "report": {
                              "observations": [{"service_name": service}]}}
                db.execute("INSERT INTO incidents VALUES (?, ?, ?, ?, ?, NULL)",
                           (identity, identity, identity, created, json.dumps(result)))
        assert api.get("/incidents").status_code == 401
        assert api.get("/dashboard/incidents/new").status_code == 401
        assert api.post("/dashboard/login", json={"password": "wrong"}).status_code == 401
        response = api.post("/dashboard/login", json={"password": "reader-password"})
        assert "HttpOnly" in response.headers["set-cookie"]
        assert api.get("/incidents?service=order").json()["total"] == 1
        assert api.get("/incidents?service=product").json()["total"] == 0
        assert api.get("/incidents?mode=single_service").json()["total"] == 0
        assert api.get("/incidents?provider=gemini").json()["total"] == 0
        assert api.get("/incidents?page_size=1&page=2").json()["items"] == []
        assert api.get("/incidents?trace_id=bad").status_code == 422
        assert api.get("/incidents?since=2026-11-29T00:00:00").status_code == 422
        assert api.get("/dashboard/incidents/old").status_code == 404
        detail = api.get("/dashboard/incidents/new").json()
        assert detail["context"] is None and detail["replay_count"] is None
        assert api.post("/trigger", json={"trace_id": "a" * 32, "analysis_mode": "cross_service",
                                          "request_id": "reader-denied"}).status_code == 401
        api.post("/dashboard/logout")
        assert api.get("/incidents").status_code == 401
