"""Run a bounded Gemini Single/Cross demo through n8n on existing lab traces."""

import argparse
import json
import os
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from time import monotonic, sleep
from uuid import uuid4

import httpx

ROOT = Path(__file__).resolve().parents[1]
MODEL = "gemini-3.1-flash-lite"
COMPOSE = ["docker", "compose", "--env-file", ".env.elk", "--env-file", ".env.context",
           "--env-file", ".env.n8n", "-f", "compose.yaml", "-f", "compose.logging.yaml",
           "-f", "compose.context.yaml", "-f", "compose.llm.yaml", "-f", "compose.n8n.yaml"]


def read_env(path):
    return dict(line.split("=", 1) for line in path.read_text(encoding="utf-8").splitlines()
                if line and not line.startswith("#") and "=" in line)


def compose(environment, *arguments):
    reply = subprocess.run([*COMPOSE, *arguments], cwd=ROOT, env=environment,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    if reply.returncode:
        raise RuntimeError("Docker Compose failed. Check container build and health.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-file", type=Path, action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-attempts", type=int, default=8, choices=range(6, 9))
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if args.output.exists() and not args.resume:
        raise FileExistsError(args.output)
    cases = [json.loads(path.read_text()) for path in args.run_file]
    if sorted(case["scenario_id"] for case in cases) != ["cascade", "normal", "timeout"]:
        raise ValueError("Supply exactly one normal, cascade and timeout run")
    environment = {**os.environ, **read_env(ROOT / ".env.gemini.local"),
                   "LLM_PROVIDER": "gemini", "LLM_MODEL": MODEL, "LLM_ALLOW_EXTERNAL": "1",
                   "LLM_CALL_CAP": "2", "LLM_VALIDATION_RETRIES": "0", "LLM_INPUT_BUDGET": "16000",
                   "LLM_MAX_OUTPUT_TOKENS": "2400", "LLM_GEMINI_TIMEOUT_MS": "40000",
                   "LLM_GEMINI_WORKFLOW_ALLOWED": "1", "WORKFLOW_REQUIRED_PROVIDER": "gemini",
                   "WORKFLOW_LLM_MODEL": MODEL}
    if not environment.get("GEMINI_API_KEY", "").strip():
        raise ValueError("Missing local Gemini key")
    auth = {"Authorization": "Bearer " + read_env(ROOT / ".env.n8n")["WORKFLOW_TRIGGER_TOKEN"]}
    state = {"started_at": datetime.now(timezone.utc).isoformat(), "model": MODEL,
             "purpose": "LOCAL_INTEGRATION_DEMO", "max_attempts": args.max_attempts,
             "cases": cases, "attempts": []}
    if args.resume:
        state = json.loads(args.output.read_text(encoding="utf-8"))
        if state["cases"] != cases or state["max_attempts"] != args.max_attempts:
            raise ValueError("Resume must preserve the original cases and attempt limit")
        if len(state["attempts"]) >= args.max_attempts:
            raise ValueError("Attempt budget exhausted")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    def save():
        temporary = args.output.with_suffix(".pending.json")
        temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        temporary.replace(args.output)

    save()
    with httpx.Client(timeout=70, trust_env=False) as client:
        # Preflight every context before creating any external generation attempt.
        for case in cases:
            trace = case["observed"]["trace_id"]
            for mode in ("cross_service", "single_service"):
                params = {"mode": mode}
                if mode == "single_service":
                    params["service_name"] = "order"
                context = client.get(f"http://127.0.0.1:8015/context/trace/{trace}", params=params).raise_for_status().json()
                if not context["events"]:
                    raise ValueError("Context has no events")
        first = cases[0]["observed"]["trace_id"]
        environment["LLM_GEMINI_SMOKE_TRACE_ID"] = first
        environment["LLM_GEMINI_SMOKE_APPROVAL_ID"] = "incident-demo-" + uuid4().hex
        environment["LLM_GEMINI_SMOKE_EXPIRES_UTC"] = (datetime.now(timezone.utc) + timedelta(minutes=30)).isoformat()
        compose(environment, "up", "-d", "--build", "--no-deps", "llm-service", "incident-adapter")

        def activate(trace):
            environment["LLM_GEMINI_SMOKE_TRACE_ID"] = trace
            environment["LLM_GEMINI_SMOKE_APPROVAL_ID"] = "incident-demo-" + uuid4().hex
            environment["LLM_GEMINI_SMOKE_EXPIRES_UTC"] = (datetime.now(timezone.utc) + timedelta(minutes=30)).isoformat()
            compose(environment, "up", "-d", "--no-deps", "llm-service")
            deadline = monotonic() + 45
            while monotonic() < deadline:
                try:
                    reply = client.get("http://127.0.0.1:8016/ready")
                    if reply.status_code == 200 and reply.json().get("provider") == "gemini":
                        return
                except httpx.HTTPError:
                    pass
                sleep(1)
            raise RuntimeError("Gemini did not become ready")

        def attempt(case, mode):
            record = {"scenario": case["scenario_id"], "mode": mode,
                      "started_at": datetime.now(timezone.utc).isoformat(), "status": "STARTED"}
            state["attempts"].append(record)
            save()
            payload = {"trace_id": case["observed"]["trace_id"], "analysis_mode": mode, "request_id": uuid4().hex}
            if mode == "single_service":
                payload["service_name"] = "order"
            record["request"] = payload
            save()
            try:
                response = client.post("http://127.0.0.1:5678/webhook/scenario-incident", headers=auth, json=payload)
                record.update(http_status=response.status_code, result=response.json())
                result = record["result"]
                identity = result.get("incident_id")
                if identity:
                    record["dashboard"] = client.get("http://127.0.0.1:8017/dashboard/incidents/" + identity,
                                                     headers=auth).raise_for_status().json()
                record["status"] = "VALID_REPORT" if response.status_code == 200 and result.get("report") else "FAILED"
                if record["status"] == "VALID_REPORT":
                    before = client.get("http://127.0.0.1:8016/ready").json()
                    replay = client.post("http://127.0.0.1:5678/webhook/scenario-incident", headers=auth, json=payload).raise_for_status().json()
                    after = client.get("http://127.0.0.1:8016/ready").json()
                    assert replay == {**result, "replayed": True} and before == after
                    record["replay_reused_incident_without_generation"] = True
            except (httpx.HTTPError, ValueError) as exc:
                record.update(status="FAILED", exception_type=type(exc).__name__)
            record["completed_at"] = datetime.now(timezone.utc).isoformat()
            save()
            print(f"{record['scenario']} {mode}: {record['status']}", flush=True)

        attempted_slots = {(record["scenario"], record["mode"]) for record in state["attempts"]}
        for case in cases:
            modes = [mode for mode in ("single_service", "cross_service")
                     if (case["scenario_id"], mode) not in attempted_slots]
            if modes and len(state["attempts"]) < args.max_attempts:
                activate(case["observed"]["trace_id"])
                for mode in modes:
                    if len(state["attempts"]) >= args.max_attempts:
                        break
                    attempt(case, mode)
                    sleep(10)
        valid_slots = {(record["scenario"], record["mode"]) for record in state["attempts"]
                       if record["status"] == "VALID_REPORT"}
        failed_slots = [record for record in state["attempts"] if record["status"] != "VALID_REPORT"
                        and (record["scenario"], record["mode"]) not in valid_slots]
        for record in failed_slots:
            if len(state["attempts"]) >= args.max_attempts:
                break
            case = next(case for case in cases if case["scenario_id"] == record["scenario"])
            activate(case["observed"]["trace_id"])
            attempt(case, record["mode"])
            sleep(10)
    state["completed_at"] = datetime.now(timezone.utc).isoformat()
    environment["LLM_ALLOW_EXTERNAL"] = "0"
    environment["LLM_CALL_CAP"] = "0"
    compose(environment, "up", "-d", "--no-deps", "llm-service")
    state["external_generation"] = "DISABLED_AFTER_RUN"
    save()
    print(f"Demo artifacts saved to {args.output}")


if __name__ == "__main__":
    main()
