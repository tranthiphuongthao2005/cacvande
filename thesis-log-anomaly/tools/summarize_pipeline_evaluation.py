"""Derive transparent counts and timings from the saved live pipeline evidence."""

import argparse
import hashlib
import json
import re
from datetime import datetime

from tools.pipeline_runtime import ROOT


def seconds(value):
    return datetime.fromisoformat(value).timestamp()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    args = parser.parse_args()
    directory = ROOT / args.directory
    state = json.loads((directory / "results.json").read_text(encoding="utf-8"))
    frozen = (directory / "plan.json").read_bytes()
    plan = json.loads(frozen)
    summary = {"scope": plan["purpose"], "plan_hash_matches": hashlib.sha256(frozen).hexdigest() ==
               (directory / "plan.sha256").read_text().strip(), "cases": [], "resource_samples": {}}
    summary["source_hashes_match"] = all(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                                           for name, digest in plan["source_sha256"].items())
    for case in state["cases"]:
        rule, hybrid = case["rule_based"], case["hybrid"]
        item = {"scenario": case["scenario"], "trace_id": case["trace_id"],
                "http_status": case["ground_truth"]["observed"]["status"],
                "http_matches": case["business_http_matches"], "detection_matches": case["detection_matches"],
                "rule_hybrid_same_evidence": set(rule["evidence_event_ids"]) == set(hybrid["evidence_event_ids"]),
                "matched_rules": [rule["rule_id"] for rule in hybrid["matched_rules"]],
                "executed_mode": hybrid["executed_mode"], "fallback_reason": hybrid["fallback_reason"],
                "incident_count": len(case["incidents"]), "analysis_valid": bool(case["workflow_results"])}
        if case["workflow_results"]:
            report = json.loads(case["workflow_results"][-1]["document"])["analysis"]
            incident, job = case["incidents"][0], case["workflow_jobs"][-1]
            package = json.loads(case["context_packages"][-1]["document"])
            item.update(incident_id=incident["incident_id"], workflow_execution_id=job["execution_id"],
                        workflow_state=job["state"], analysis_status=report["analysis_status"],
                        suspected_service=report["suspected_root_cause_service"],
                        reference_service=case["ground_truth"]["root_cause_service"],
                        service_matches_reference=report["suspected_root_cause_service"] == case["ground_truth"]["root_cause_service"],
                        model_processing_ms=report["processing_time_ms"],
                        context_reconciliation=package["evidence_reconciliation_status"],
                        dashboard_matches=case["dashboard"]["incident"]["report"]["analysis_id"] == report["analysis_id"],
                        incident_created_before_analysis=seconds(incident["created_at"]) <= job["analysis_started_at"],
                        proposed_root_cause=report["suspected_root_cause"], validation_warnings=report["validation_warnings"])
            completions = [seconds(event["timestamp"]) for event in package["context_payload"]["events"]
                           if event["service_name"] == "order" and event["message"] == "request_completed"]
            if completions:
                origin = max(completions)
                detection = json.loads(case["detections"][-1]["document"])
                item.update(completion_to_detection_ms=round((seconds(detection["persisted_at"]) - origin) * 1000, 3),
                            completion_to_incident_ms=round((seconds(incident["created_at"]) - origin) * 1000, 3),
                            completion_to_report_ms=round((job["persisted_at"] - origin) * 1000, 3),
                            workflow_dispatch_to_result_ms=round((job["persisted_at"] - job["dispatched_at"]) * 1000, 3))
        summary["cases"].append(item)
    cases = summary["cases"]
    faults = [case for case in cases if case["scenario"] != "normal"]
    summary.update(business_cases=len(cases), business_detection_matches=sum(case["detection_matches"] for case in cases),
                   fault_cases=len(faults), incidents=sum(case["incident_count"] for case in faults),
                   valid_gemini_reports=sum(case["analysis_valid"] for case in faults),
                   rca_analyzed=sum(case.get("analysis_status") == "ANALYZED" for case in faults),
                   rca_abstained=sum(case.get("analysis_status") == "INSUFFICIENT_EVIDENCE" for case in faults),
                   suspected_service_matches_reference=sum(case.get("service_matches_reference", False) for case in faults),
                   generation_attempts=len(state["generation_attempts"]), mechanisms=state["mechanisms"])
    units = {"B": 1, "KiB": 1024, "MiB": 1024 ** 2, "GiB": 1024 ** 3}
    for sample in state["resources"]:
        for line in sample["docker_stats"].splitlines():
            row = json.loads(line)
            match = re.match(r"([0-9.]+)([A-Za-z]+)", row["MemUsage"])
            memory = float(match[1]) * units[match[2]] / 1024 ** 2
            current = summary["resource_samples"].setdefault(row["Name"], {"max_sampled_mib": 0, "max_sampled_cpu_percent": 0})
            current["max_sampled_mib"] = round(max(current["max_sampled_mib"], memory), 2)
            current["max_sampled_cpu_percent"] = max(current["max_sampled_cpu_percent"], float(row["CPUPerc"].rstrip("%")))
    (directory / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({key: summary[key] for key in ("business_cases", "business_detection_matches", "valid_gemini_reports",
                                                  "generation_attempts", "rca_analyzed", "rca_abstained",
                                                  "suspected_service_matches_reference", "plan_hash_matches", "source_hashes_match")}))


if __name__ == "__main__":
    main()
