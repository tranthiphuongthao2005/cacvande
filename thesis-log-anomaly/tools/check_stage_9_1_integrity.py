"""Verify the operator-approved Stage 9.1 scope without importing LLM code."""

import hashlib
import json
import subprocess
from pathlib import Path

from tools.audit_research import audit

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "124b18c684352b59905d7b571efe828ffb5f41f3"
EXPERIMENTS = ROOT / "experiments"
FROZEN = EXPERIMENTS / "benchmark_7a8r_exploratory"
COHORT = EXPERIMENTS / "benchmark_7a7"
PLAN = EXPERIMENTS / "benchmark_7a5"
LLM_BLOBS = {
    "app/llm_analysis.py": "99ef30bf0ca065dfaf79fb3927133e4a2a31d9c79bf8f50eb31c526fd5d58126",
    "app/llm_provider.py": "b6b096577164e1c0677dfeaa9ef2e5cdc1a0ce73ac1265b36ec3439dc311bc44",
}
HISTORICAL = {
    **{(EXPERIMENTS / f"benchmark_7a4_batch{i:02}", "bundle_sha256.json"): count
       for i, count in enumerate((17, 20, 21), 1)},
    (EXPERIMENTS / "benchmark_7a1_pilot_seed124", "checksum_manifest.json"): 33,
    (EXPERIMENTS / "benchmark_7a2_verification", "checksum_manifest.json"): 9,
    (EXPERIMENTS / "benchmark_7a3_smoke", "checksum_manifest.json"): 4,
    (EXPERIMENTS / "benchmark_7a3b_smoke", "checksum_manifest.json"): 4,
    (PLAN / "normal_a_integration_smoke", "bundle_sha256.json"): 15,
    (PLAN / "processing_a_development_pilot", "bundle_sha256.json"): 18,
    (PLAN / "normal_a_integration_smoke", "checksum_manifest.json"): 10,
    (PLAN / "processing_a_development_pilot", "checksum_manifest.json"): 12,
}
STAGE_FILES = {
    "app/detection_api.py", "app/rule_detection.py", "services/detection/Dockerfile",
    "tests/test_rule_detection.py", "tools/check_stage_9_1_integrity.py",
    "docs/STAGE_9_1_SCOPED_INTEGRITY.md", "docs/STAGE_9_1_RULE_BASED_DETECTION.md",
    "app/hybrid_detection.py", "tests/test_hybrid_detection.py", "tests/test_hybrid_api.py",
    "docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md",
    "app/monitoring_client.py", "app/monitoring_config.py", "app/monitoring_models.py",
    "app/monitoring_store.py", "app/monitoring_worker.py",
    "tests/test_monitoring_worker.py", "tests/test_monitoring_store.py", "tests/test_monitoring_integration.py",
    "compose.monitoring.yaml", "services/monitoring/Dockerfile", "docs/STAGE_9_3_AUTOMATIC_LOG_MONITORING.md",
    "app/context_integration.py", "app/context_integration_client.py", "app/context_integration_models.py",
    "app/context_integration_store.py", "tests/test_context_integration.py",
    "tests/test_context_integration_store.py", "tests/test_context_integration_pipeline.py",
    "compose.context-integration.yaml", "services/context-integration/Dockerfile",
    "docs/STAGE_9_4_CONTEXT_INTEGRATION.md",
    "app/mock_analysis_api.py", "app/workflow_config.py", "app/workflow_dispatcher.py",
    "app/workflow_models.py", "app/workflow_store.py", "compose.workflow.yaml",
    "services/workflow-dispatcher/Dockerfile", "workflows/detection-incident.json",
    "tests/test_workflow_dispatcher.py", "tests/test_workflow_integration.py",
    "docs/STAGE_9_5_N8N_INTEGRATION.md", "docs/ANALYSIS_SERVICE_INTEGRATION_CONTRACT.md",
    "app/incident_api.py", "app/incident_config.py", "app/incident_handoff.py", "app/incident_models.py",
    "app/incident_store.py", "app/incident_workflow.py", "app/scenario_incident_store.py",
    "compose.incident-management.yaml", "services/incident/Dockerfile", "services/incident-management/Dockerfile",
    "tests/test_incident_management.py", "tests/test_incident_integration.py",
    "docs/STAGE_9_6_INCIDENT_MANAGEMENT.md", "docs/INCIDENT_API_CONTRACT.md",
    "compose.e2e-stage97.yaml", "tools/stage97.ps1", "tools/stage97_preflight.py", "tools/stage97_runtime.py",
    "services/stage97-pg-tests/Dockerfile", "services/stage97-pg-tests/Dockerfile.dockerignore",
    "tests/test_stage97_preflight.py", "docs/STAGE_9_7_E2E_TEST_PLAN.md", "docs/STAGE_9_7_RUNTIME_SETUP.md",
    "docs/STAGE_9_7_READINESS.md",
    "experiments/system_e2e_9_7/stage97.env.example", "experiments/system_e2e_9_7/test_plan.json",
    "experiments/system_e2e_9_7/test_plan.sha256", "experiments/system_e2e_9_7/environment_manifest.json",
    "experiments/system_e2e_9_7/readiness_matrix.json", "experiments/system_e2e_9_7/fault_execution_plan.json",
    "experiments/system_e2e_9_7/operator_approval_template.json", "experiments/system_e2e_9_7/test_case_manifest.json",
    "experiments/system_e2e_9_7/metrics_schema.json", "experiments/system_e2e_9_7/limitations.json",
    ".gitattributes",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify_digests(directory, entries, count):
    if len(entries) != count:
        raise ValueError(f"Expected {count} entries in {directory.relative_to(ROOT)}, found {len(entries)}")
    for name, expected in entries.items():
        path = (directory / name).resolve(strict=True)
        if not path.is_relative_to(directory.resolve()) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Digest or scope mismatch: {directory.relative_to(ROOT)}/{name}")
    return count


def frozen():
    lines = (FROZEN / "freeze_manifest.sha256").read_text(encoding="ascii").splitlines()
    entries = {name: sha for sha, name in (line.split("  ", 1) for line in lines)}
    if len(lines) != 8:
        raise ValueError("Unexpected frozen manifest line count")
    return verify_digests(FROZEN, entries, 8)


def verify_manifest(directory, name, count):
    return verify_digests(directory, read_json(directory / name), count)


def bundles(directories, directory_count, expected):
    if len(set(directories)) != directory_count:
        raise ValueError("Unexpected bundle coverage")
    total = 0
    for directory in directories:
        manifest = read_json(directory / "bundle_sha256.json")
        total += verify_digests(directory, manifest, len(manifest))
    if total != expected:
        raise ValueError(f"Expected {expected} bundle digests, found {total}")
    return total


def cohort():
    verify_digests(COHORT, {"collection_plan.json": (COHORT / "collection_plan.sha256").read_text().strip()}, 1)
    plan = read_json(COHORT / "collection_plan.json")
    verify_digests(ROOT, plan["fingerprints"], len(plan["fingerprints"]))
    directories = [ROOT / slot["output_directory"] for slot in plan["slots"]]
    return bundles(directories, 10, 190)


def research():
    count = audit()["verified_unique_files"]
    if count != 63:
        raise ValueError(f"Expected 63 research fingerprints, found {count}")
    return count


def unchanged_known_llm_sources():
    for name, expected in LLM_BLOBS.items():
        contents = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(contents).hexdigest() != expected:
            raise ValueError(f"New LLM source drift: {name}")
    return "baseline byte content verified (LF/CRLF)"


def git_names(*arguments):
    toplevel = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=ROOT, text=True).strip()).resolve()
    prefix = "" if toplevel == ROOT.resolve() else ROOT.resolve().relative_to(toplevel).as_posix() + "/"
    output = subprocess.check_output(["git", *arguments], cwd=ROOT)
    names = set()
    for item in filter(None, output.decode("utf-8").split("\0")):
        names.add(item.removeprefix(prefix) if prefix and item.startswith(prefix) else item)
    return names


def verify_unchanged_subtree(subtree, expected_count):
    rel = subtree.relative_to(ROOT).as_posix()
    dirty = (git_names("diff", "--no-ext-diff", "--name-only", "-z", BASELINE, "--", rel)
             | git_names("diff", "--cached", "--no-ext-diff", "--name-only", "-z", BASELINE, "--", rel)
             | git_names("ls-files", "--others", "--exclude-standard", "-z", "--", rel))
    if dirty:
        raise ValueError(f"Subtree changed since post-merge baseline: {sorted(dirty)}")
    files = [path for path in subtree.rglob("*") if path.is_file()]
    if len(files) < expected_count:
        raise ValueError(f"Expected at least {expected_count} files in {rel}, found {len(files)}")
    return f"post-merge baseline unchanged ({len(files)} files)"


def main():
    report = {
        "baseline_commit": BASELINE,
        "mandatory": {},
        "known_limitations": [
            "HISTORICAL_SCOPE_UNRESOLVED", "LLM_SOURCE_DIGEST_MISMATCH", "FULL_LLM_BENCHMARK_INTEGRITY_FAIL",
            "POST_MERGE_KHANH_124B18C_LLM_BASELINE", "POST_MERGE_7A8R_7A7_MANIFEST_DRIFT",
        ],
        "new_mismatches": {},
    }
    changed = (git_names("diff", "--no-ext-diff", "--name-only", "-z", BASELINE, "--", ".")
               | git_names("diff", "--cached", "--no-ext-diff", "--name-only", "-z", BASELINE, "--", ".")
               | git_names("ls-files", "--others", "--exclude-standard", "-z", "--", "."))
    report["protected_or_out_of_scope_changes"] = sorted(changed - STAGE_FILES - {"git"})

    def check(label, verify, *args):
        try:
            report["mandatory"][label] = {"count_or_result": verify(*args), "status": "PASS"}
        except (OSError, ValueError, TypeError, KeyError) as exc:
            report["mandatory"][label] = {"status": "FAIL"}
            report["new_mismatches"][label] = str(exc)

    check("frozen", verify_unchanged_subtree, FROZEN, 8)
    check("cohort", verify_unchanged_subtree, COHORT, 190)
    check("acceptance", bundles, sorted(PLAN.glob("accept_7a6d2_*")), 5, 95)
    check("research", research)
    check("llm_sources_vs_approved_baseline", unchanged_known_llm_sources)
    check("historical_draft_protocol", lambda: verify_digests(
        PLAN, {"evaluation_protocol.json": read_json(PLAN / "collector_validation.json")[
            "draft_protocol_file_sha256"]}, 1
    ))
    for (directory, name), count in HISTORICAL.items():
        check((directory / name).relative_to(ROOT).as_posix(), verify_manifest, directory, name, count)
    report["scoped_integrity"] = (
        "FAIL" if report["new_mismatches"] or report["protected_or_out_of_scope_changes"] else "PASS"
    )
    print(json.dumps(report, indent=2))
    return int(report["scoped_integrity"] == "FAIL")


if __name__ == "__main__":
    raise SystemExit(main())
