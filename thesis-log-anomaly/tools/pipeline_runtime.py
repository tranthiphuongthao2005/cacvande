"""Start and inspect the local automatic Detection-to-Gemini pipeline."""

import argparse
import json
import os
import secrets
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from time import monotonic, sleep

import httpx

ROOT = Path(__file__).resolve().parents[1]
FILES = ["compose.yaml", "compose.logging.yaml", "compose.detection.yaml", "compose.context.yaml",
         "compose.llm.yaml", "compose.n8n.yaml", "compose.monitoring.yaml", "compose.context-integration.yaml",
         "compose.workflow.yaml", "compose.incident-management.yaml", "compose.pipeline-gemini.yaml"]
PROFILES = ["monitoring", "context-integration", "workflow-stage95", "incident-management"]


def read_env(path):
    return dict(line.split("=", 1) for line in path.read_text(encoding="utf-8").splitlines()
                if line and not line.startswith("#") and "=" in line)


def environment():
    values = dict(os.environ)
    for name in (".env.elk", ".env.detection", ".env.context", ".env.n8n", ".env.gemini.local", ".env.pipeline"):
        values.update(read_env(ROOT / name))
    values["WORKFLOW_N8N_ENCRYPTION_KEY"] = values["N8N_ENCRYPTION_KEY"]
    return values


def command():
    args = ["docker", "compose"]
    for profile in PROFILES:
        args += ["--profile", profile]
    for file in FILES:
        args += ["-f", file]
    return args


def docker(*args, env=None):
    result = subprocess.run(["docker", *args], cwd=ROOT, env=env, capture_output=True,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError("Docker operation failed: " + result.stderr[-1500:])
    return result.stdout


def compose(*args):
    # Compose receives credentials through process environment, never command arguments.
    return docker(*command()[1:], *args, env=environment())


def query(sql, *, service="monitoring-worker", database="/data/monitoring.sqlite"):
    script = ("import json,sqlite3; db=sqlite3.connect('" + database + "'); "
              "db.row_factory=sqlite3.Row; print(json.dumps([dict(r) for r in db.execute(" + repr(sql) + ")]))")
    return json.loads(compose("exec", "-T", service, "python", "-c", script))


def wait_query(sql):
    deadline = monotonic() + 60
    while monotonic() < deadline:
        try:
            if query(sql):
                return
        except (RuntimeError, ValueError):
            pass
        sleep(1)
    raise RuntimeError("Pipeline database did not become ready")


def activate_workflow(client):
    owner = read_env(ROOT / ".env.n8n-owner")
    client.post("http://127.0.0.1:5678/rest/login", json={"emailOrLdapLoginId": owner["N8N_OWNER_EMAIL"],
                "password": owner["N8N_OWNER_PASSWORD"]}).raise_for_status()
    listing = client.get("http://127.0.0.1:5678/rest/workflows").raise_for_status().json()["data"]
    items = listing.get("data", []) if isinstance(listing, dict) else listing
    specification = json.loads((ROOT / "workflows/detection-gemini-incident.json").read_text())
    matches = [item for item in items if item["name"] == specification["name"]]
    if len(matches) > 1:
        raise RuntimeError("Duplicate pipeline workflow names")
    body = {key: specification[key] for key in ("name", "nodes", "connections", "settings")}
    if matches:
        identity = matches[0]["id"]
        if matches[0].get("active"):
            client.post(f"http://127.0.0.1:5678/rest/workflows/{identity}/deactivate").raise_for_status()
        existing = client.get(f"http://127.0.0.1:5678/rest/workflows/{identity}").raise_for_status().json()["data"]
        result = client.patch(f"http://127.0.0.1:5678/rest/workflows/{identity}",
                              json={**body, "versionId": existing["versionId"]}).raise_for_status().json()["data"]
    else:
        result = client.post("http://127.0.0.1:5678/rest/workflows", json=body).raise_for_status().json()["data"]
        identity = result["id"]
    client.post(f"http://127.0.0.1:5678/rest/workflows/{identity}/activate",
                json={"versionId": result["versionId"]}).raise_for_status()
    return identity


def initialize():
    path = ROOT / ".env.pipeline"
    if not path.exists():
        run_id = "pipeline-live-001"
        values = {"PIPELINE_NAMESPACE": run_id, "WORKFLOW_GEMINI_RUN_ID": run_id,
                  "WORKFLOW_GEMINI_MAX_CALLS": "6",
                  "WORKFLOW_GEMINI_EXPIRES_UTC": (datetime.now(timezone.utc) + timedelta(hours=2)).isoformat(),
                  "WORKFLOW_WEBHOOK_TOKEN": secrets.token_hex(24), "INCIDENT_API_TOKEN": secrets.token_hex(24),
                  "INCIDENT_READ_TOKEN": secrets.token_hex(24)}
        path.write_text("".join(f"{key}={value}\n" for key, value in values.items()), encoding="utf-8")


def start():
    initialize()
    print("Building pipeline services", flush=True)
    compose("build", "detection-service", "monitoring-worker", "context-integration",
            "workflow-dispatcher", "gemini-analysis", "incident-management")
    compose("up", "-d", "--no-deps", "detection-service", "monitoring-worker")
    wait_query("SELECT name FROM sqlite_master WHERE name='results'")
    compose("up", "-d", "--no-deps", "context-integration")
    wait_query("SELECT name FROM sqlite_master WHERE name='analysis_readiness_queue'")
    compose("up", "-d", "--no-deps", "workflow-dispatcher")
    wait_query("SELECT name FROM sqlite_master WHERE name='workflow_jobs'")
    compose("up", "-d", "--no-deps", "gemini-analysis", "incident-management")
    with httpx.Client(timeout=20, trust_env=False) as client:
        workflow_id = activate_workflow(client)
        capabilities = client.get("http://127.0.0.1:8014/detect/capabilities").raise_for_status().json()
        assert capabilities["rule_based_available"] and capabilities["auto_available"]
    output = ROOT / "experiments/pipeline_runtime_001.json"
    output.write_text(json.dumps({"workflow_id": workflow_id, "capabilities": capabilities,
                     "started_at": datetime.now(timezone.utc).isoformat()}, indent=2), encoding="utf-8")
    print("Automatic pipeline started. Runtime receipt: " + str(output.relative_to(ROOT)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("start", "status", "close-generation"))
    args = parser.parse_args()
    if args.action == "start":
        start()
    elif args.action == "status":
        print(compose("ps"))
        print(json.dumps(query("SELECT state,count(*) AS count FROM workflow_jobs GROUP BY state"), indent=2))
    else:
        compose("stop", "gemini-analysis")
        print("Gemini generation stopped. Durable queues and reports remain available.")


if __name__ == "__main__":
    main()
