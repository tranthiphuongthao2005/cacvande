"""Read-only incident dashboard over the existing durable ledger."""

import json
import os
import secrets
import sqlite3
from contextlib import closing
from datetime import datetime
from hmac import compare_digest
from pathlib import Path
from time import time
from typing import Literal

from fastapi import HTTPException, Query, Request
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from pydantic import BaseModel

ASSETS = Path(__file__).with_name("dashboard")


class Login(BaseModel):
    password: str


def install_dashboard(api, authorized):
    sessions = {}

    def require_reader(request):
        session = request.cookies.get("incident_session")
        if sessions.get(session, 0) > time() or authorized(request.headers.get("authorization")):
            return
        raise HTTPException(401, "Cần đăng nhập để xem incident")

    @api.middleware("http")
    async def private_response(request, call_next):
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Content-Security-Policy"] = "default-src 'self'; style-src 'self'; script-src 'self'; frame-ancestors 'none'"
        return response

    @api.get("/dashboard")
    def dashboard():
        return FileResponse(ASSETS / "index.html")

    @api.get("/")
    def home():
        return RedirectResponse("/dashboard")

    @api.get("/dashboard/assets/{name}")
    def asset(name: Literal["dashboard.js", "dashboard.css"]):
        return FileResponse(ASSETS / name)

    @api.post("/dashboard/login")
    def login(body: Login, request: Request):
        if request.headers.get("origin") not in (None, str(request.base_url).rstrip("/")):
            raise HTTPException(403, "Origin không hợp lệ")
        password = os.getenv("DASHBOARD_PASSWORD", "")
        if not password or not compare_digest(body.password.encode(), password.encode()):
            raise HTTPException(401, "Mật khẩu không hợp lệ")
        for key, expires in list(sessions.items()):
            if expires <= time():
                sessions.pop(key, None)
        session = secrets.token_urlsafe(32)
        sessions[session] = time() + 8 * 3600
        response = JSONResponse({"status": "ok"})
        response.set_cookie("incident_session", session, httponly=True, samesite="strict", max_age=8 * 3600,
                            secure=request.url.scheme == "https")
        return response

    @api.post("/dashboard/logout")
    def logout(request: Request):
        sessions.pop(request.cookies.get("incident_session"), None)
        response = JSONResponse({"status": "ok"})
        response.delete_cookie("incident_session")
        return response

    @api.get("/incidents")
    def listing(request: Request, trace_id: str | None = None,
                status: Literal["COMPLETED", "INSUFFICIENT_EVIDENCE", "VALIDATION_FAILED", "CONTEXT_UNAVAILABLE",
                                "PROVIDER_UNAVAILABLE", "TIMEOUT", "INTERNAL_ERROR"] | None = None,
                mode: Literal["single_service", "cross_service"] | None = None,
                provider: Literal["mock", "gemini", "openai"] | None = None,
                service: Literal["user", "product", "order"] | None = None,
                since: datetime | None = None, until: datetime | None = None,
                page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
        require_reader(request)
        if trace_id is not None and (len(trace_id) != 32 or any(c not in "0123456789abcdef" for c in trace_id)):
            raise HTTPException(422, "Trace ID phải có 32 ký tự hex thường")
        if any(value is not None and value.tzinfo is None for value in (since, until)):
            raise HTTPException(422, "Thời gian cần có múi giờ")
        if since and until and since > until:
            raise HTTPException(422, "Khoảng thời gian không hợp lệ")
        clauses = ["created >= ?", "result IS NOT NULL"]
        values = [time() - 7 * 24 * 3600]
        for field, value in (("trace_id", trace_id), ("analysis_status", status), ("analysis_mode", mode),
                             ("provider_type", provider)):
            if value is not None:
                clauses.append("json_extract(result, ?) = ?")
                values.extend(["$." + field, value])
        if service:
            clauses.append("(json_extract(result, '$.selected_service') = ? OR EXISTS "
                           "(SELECT 1 FROM json_each(result, '$.report.observations') "
                           "WHERE json_extract(value, '$.service_name') = ?))")
            values.extend([service, service])
        for operator, value in ((">=", since), ("<=", until)):
            if value:
                clauses.append(f"created {operator} ?")
                values.append(value.timestamp())
        where = " AND ".join(clauses)
        with closing(sqlite3.connect(api.state.ledger.path)) as db:
            db.execute("BEGIN")
            total = db.execute("SELECT count(*) FROM incidents WHERE " + where, values).fetchone()[0]
            rows = db.execute("SELECT result FROM incidents WHERE " + where +
                              " ORDER BY created DESC, incident_id DESC LIMIT ? OFFSET ?",
                              [*values, page_size, (page - 1) * page_size]).fetchall()
        items = []
        for row in rows:
            item = json.loads(row[0])
            report = item.pop("report", None) or {}
            item["services"] = sorted({o["service_name"] for o in report.get("observations", [])})
            items.append(item)
        return {"items": items, "total": total, "page": page, "page_size": page_size}

    @api.get("/dashboard/incidents/{identity}")
    def detail(identity: str, request: Request):
        require_reader(request)
        result = api.state.ledger.read(identity)
        if result is None:
            raise HTTPException(404, "Incident không tồn tại hoặc đã hết hạn lưu")
        with closing(sqlite3.connect(api.state.ledger.path)) as db:
            row = db.execute("SELECT replay_count, last_replayed_at, context FROM incident_views WHERE incident_id=?",
                             (identity,)).fetchone()
        return {"incident": result, "replay_count": row[0] if row else None,
                "last_replayed_at": row[1] if row else None,
                "context": json.loads(row[2]) if row and row[2] else None,
                "context_source": "snapshot_at_analysis" if row and row[2] else "unavailable"}
