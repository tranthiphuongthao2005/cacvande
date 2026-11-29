"""Evaluate new business traces through the running automatic lab pipeline."""

import argparse
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from time import monotonic, sleep

import httpx

from tools.pipeline_runtime import ROOT, compose, docker, environment, query, read_env

CASES = [("normal", 201, "NO_ANOMALY_DETECTED"), ("processing", 500, "ANOMALY"),
         ("database", 503, "ANOMALY"), ("timeout", 504, "ANOMALY"), ("cascade", 502, "ANOMALY")]
TERMINAL = {"COMPLETED", "NEEDS_REVIEW", "ANALYSIS_FAILED", "DISPATCH_FAILED", "OUTCOME_UNKNOWN"}


def stamp():
    return datetime.now(timezone.utc).isoformat()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    args.output.mkdir(parents=True)
    plan = {"purpose": "LOCAL_AUTOMATIC_PIPELINE_EVALUATION", "created_at": stamp(),
            "cases": [{"scenario": name, "http_status": status, "detection": detection}
                      for name, status, detection in CASES],
            "business_denominator": 5, "fault_denominator": 4,
            "criteria": ["HTTP matches scenario", "AUTO detection agrees with RULE_BASED on the same trace",
                         "normal has no incident and no generation", "fault context reconciles detection evidence",
                         "n8n execution reference recorded", "Gemini report validates or failure remains explicit",
                         "incident and dashboard agree", "replay does not generate again", "restart preserves state"],
            "latency_scope": "first indexed detection and managed incident observation includes polling delay",
            "generation_budget": 6, "independent_rca_review": False}
    source_files = ["app/workflow_gemini.py", "app/gemini_package_api.py", "app/workflow_models.py",
                    "app/incident_store.py", "compose.pipeline-gemini.yaml", "workflows/detection-gemini-incident.json"]
    plan["source_sha256"] = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in source_files}
    frozen = json.dumps(plan, sort_keys=True, indent=2).encode()
    (args.output / "plan.json").write_bytes(frozen)
    (args.output / "plan.sha256").write_text(hashlib.sha256(frozen).hexdigest() + "\n")
    state = {"started_at": stamp(), "cases": [], "resources": [], "mechanisms": {}}
    credentials = read_env(ROOT / ".env.pipeline")
    auth = {"Authorization": "Bearer " + credentials["INCIDENT_READ_TOKEN"]}
    workflow_auth = {"Authorization": "Bearer " + credentials["WORKFLOW_WEBHOOK_TOKEN"]}
    dashboard_auth = {"Authorization": "Bearer " + read_env(ROOT / ".env.n8n")["WORKFLOW_TRIGGER_TOKEN"]}

    def save():
        (args.output / "results.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")

    def resources():
        state["resources"].append({"at": stamp(), "docker_stats": docker("stats", "--no-stream", "--format", "{{json .}}")})

    with httpx.Client(timeout=65, trust_env=False) as client:
        client.get("http://127.0.0.1:18017/ready").raise_for_status()
        state["capabilities"] = client.get("http://127.0.0.1:8014/detect/capabilities").raise_for_status().json()
        unauthorized = client.post("http://127.0.0.1:5678/webhook/detection-gemini-incident", json={})
        state["mechanisms"]["unauthorized_webhook_status"] = unauthorized.status_code
        assert unauthorized.status_code == 401
        resources()
        for scenario, expected_http, expected_detection in CASES:
            record = {"scenario": scenario, "started_at": stamp()}
            state["cases"].append(record)
            save()
            before = monotonic()
            run = subprocess.run([str(ROOT / ".venv/Scripts/python.exe"), "-B", "-m", "experiments.run_scenario",
                                  scenario, "--elk"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
            if run.returncode:
                record.update(error="SCENARIO_RUNNER_FAILED", exit_code=run.returncode)
                save()
                raise RuntimeError("Scenario runner failed; check service rollback")
            filename = re.search(r"experiments/runs/([0-9a-f]+\.json)", run.stdout).group(1)
            truth = json.loads((ROOT / "experiments/runs" / filename).read_text())
            trace = truth["observed"]["trace_id"]
            assert re.fullmatch("[0-9a-f]{32}", trace)
            record.update(ground_truth=truth, trace_id=trace, scenario_elapsed_seconds=monotonic() - before)
            deadline = monotonic() + 180
            first_detection = first_incident = None
            while monotonic() < deadline:
                detections = query(f"SELECT * FROM results WHERE trace_id='{trace}' ORDER BY trace_version")
                jobs = query(f"SELECT * FROM workflow_jobs WHERE trace_id='{trace}' ORDER BY trace_version")
                incidents = client.get("http://127.0.0.1:18017/incidents", params={"trace_id": trace},
                                       headers=auth).raise_for_status().json()["items"]
                if detections and first_detection is None:
                    first_detection = monotonic() - before
                if incidents and first_incident is None:
                    first_incident = monotonic() - before
                if expected_detection == "NO_ANOMALY_DETECTED" and detections:
                    sleep(10)
                    break
                if jobs and jobs[-1]["state"] in TERMINAL and incidents:
                    projected = incidents[0]
                    if projected["analysis_status"] in {"ANALYZED", "INSUFFICIENT_EVIDENCE", "NEEDS_REVIEW",
                                                        "ANALYSIS_FAILED", "OUTCOME_UNKNOWN"}:
                        break
                sleep(2)
            record.update(first_detection_observed_seconds=first_detection,
                          first_incident_observed_seconds=first_incident, detections=detections, workflow_jobs=jobs,
                          incidents=incidents, completed_at=stamp())
            rule = client.post("http://127.0.0.1:8014/detect/rule-based", json={"trace_id": trace}).raise_for_status().json()
            hybrid = client.post("http://127.0.0.1:8014/detect/hybrid", json={"trace_id": trace, "mode": "AUTO"}).raise_for_status().json()
            record.update(rule_based=rule, hybrid=hybrid,
                          context_jobs=query(f"SELECT * FROM context_jobs WHERE trace_id='{trace}'"),
                          context_packages=query(f"SELECT * FROM context_packages WHERE trace_id='{trace}'"),
                          workflow_results=query(f"SELECT * FROM workflow_results WHERE trace_id='{trace}'"))
            record["business_http_matches"] = truth["observed"]["status"] == expected_http
            record["detection_matches"] = bool(detections) and all(
                json.loads(item["document"])["detection_status"] == expected_detection for item in detections)
            record["rule_hybrid_agree"] = rule["detection_status"] == hybrid["detection_status"] == expected_detection
            if expected_detection == "NO_ANOMALY_DETECTED":
                record["normal_suppressed"] = not jobs and not incidents
            else:
                record["incident_created"] = len(incidents) == 1
                record["analysis_valid"] = bool(record["workflow_results"])
                if incidents:
                    identity = incidents[0]["incident_id"]
                    record["timeline"] = client.get(f"http://127.0.0.1:18017/incidents/{identity}/timeline",
                                                     headers=auth).raise_for_status().json()
                    record["dashboard"] = client.get(f"http://127.0.0.1:8017/dashboard/incidents/{identity}",
                                                      headers=dashboard_auth).raise_for_status().json()
            resources()
            save()
            print(f"{scenario}: detection={record['detection_matches']}, incidents={len(incidents)}, "
                  f"workflow={[job['state'] for job in jobs]}", flush=True)

        successful = next((case for case in state["cases"] if case.get("workflow_results")), None)
        if successful:
            row = successful["context_packages"][-1]
            from app.context_integration_models import verified_package
            from app.workflow_models import build_request
            envelope = build_request(verified_package(row["document"]), credentials["PIPELINE_NAMESPACE"], "gemini")
            baseline = query("SELECT count(*) AS count FROM gemini_generation_attempts")[0]["count"]
            response = client.post("http://127.0.0.1:5678/webhook/detection-gemini-incident",
                                    json=envelope.model_dump(mode="json"), headers=workflow_auth)
            after = query("SELECT count(*) AS count FROM gemini_generation_attempts")[0]["count"]
            state["mechanisms"]["webhook_replay"] = {"status": response.status_code,
                "same_result": response.status_code == 200 and response.json() == json.loads(successful["workflow_results"][-1]["document"]),
                "generation_count_before": baseline, "generation_count_after": after}
        baseline = query("SELECT count(*) AS count FROM gemini_generation_attempts")[0]["count"]
        compose("restart", "monitoring-worker", "context-integration", "workflow-dispatcher", "gemini-analysis", "incident-management")
        sleep(20)
        after = query("SELECT count(*) AS count FROM gemini_generation_attempts")[0]["count"]
        state["mechanisms"]["restart"] = {"generation_count_before": baseline, "generation_count_after": after,
            "jobs": query("SELECT trace_id,trace_version,state FROM workflow_jobs")}
        state["generation_attempts"] = query("SELECT * FROM gemini_generation_attempts")
        state["completed_at"] = stamp()
        save()
    print("Evaluation artifacts saved to " + str(args.output))


if __name__ == "__main__":
    main()
