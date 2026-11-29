"""Capture real local mock-workflow incidents and verify dashboard reads and replay."""
import argparse
import json
from pathlib import Path
from uuid import uuid4

import httpx

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace-id", action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    env = dict(line.split("=", 1) for line in (ROOT / ".env.n8n").read_text().splitlines()
               if line and not line.startswith("#") and "=" in line)
    auth = {"Authorization": "Bearer " + env["WORKFLOW_TRIGGER_TOKEN"]}
    artifacts = []
    with httpx.Client(timeout=65, trust_env=False) as client:
        assert client.get("http://127.0.0.1:8016/ready").json()["provider"] == "mock"
        assert client.get("http://127.0.0.1:8017/incidents").status_code == 401
        for trace in args.trace_id:
            for mode, service in (("cross_service", None), ("single_service", "order")):
                payload = {"trace_id": trace, "analysis_mode": mode, "request_id": uuid4().hex}
                if service:
                    payload["service_name"] = service
                response = client.post("http://127.0.0.1:5678/webhook/scenario-incident", json=payload, headers=auth)
                result = response.raise_for_status().json()
                assert result["provider_type"] == "mock" and result["report"]
                replay = client.post("http://127.0.0.1:5678/webhook/scenario-incident", json=payload, headers=auth)
                assert replay.raise_for_status().json() == {**result, "replayed": True}
                artifacts.append({"request": payload, "incident": result, "replay_reused_incident": True})
        assert client.post("http://127.0.0.1:8017/dashboard/login",
                           json={"password": env["DASHBOARD_PASSWORD"]}).status_code == 200
        for artifact in artifacts:
            result = artifact["incident"]
            detail = client.get("http://127.0.0.1:8017/dashboard/incidents/" + result["incident_id"]).raise_for_status().json()
            assert detail["replay_count"] == 1 and detail["context_source"] == "snapshot_at_analysis"
            snapshot_ids = {e["event_id"] for e in detail["context"]["events"]}
            assert set(result["report"]["evidence_event_ids"]) <= snapshot_ids
            artifact["dashboard"] = detail
        total = client.get("http://127.0.0.1:8017/incidents").raise_for_status().json()["total"]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"provider": "mock", "total_incidents": total, "runs": artifacts}, indent=2), encoding="utf-8")
    print(f"Verified {len(artifacts)} incidents, snapshots and replay. Artifact: {args.output}")


if __name__ == "__main__":
    main()
