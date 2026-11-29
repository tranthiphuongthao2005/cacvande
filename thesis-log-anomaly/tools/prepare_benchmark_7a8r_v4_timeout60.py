"""Create a distinct offline freeze for Gemini with a 60-second request timeout."""

import json
from shutil import copyfile

from tools.collect_benchmark_7a1 import digest
from tools.freeze_benchmark_7a8r import FROZEN, ROOT, gate

SOURCE = ROOT / "experiments/benchmark_7a8r_exploratory_v4_1200"
TARGET = ROOT / "experiments/benchmark_7a8r_exploratory_v4_1200_timeout60"


def main():
    if TARGET.exists():
        raise RuntimeError("Freeze already exists; never overwrite a frozen plan")
    entries = [line.split("  ", 1) for line in
               (SOURCE / "freeze_manifest.sha256").read_text(encoding="ascii").splitlines()]
    if len(entries) != len(FROZEN) or {name for _, name in entries} != FROZEN:
        raise RuntimeError("Source freeze coverage mismatch")
    if any(digest(SOURCE / name) != sha for sha, name in entries):
        raise RuntimeError("Source freeze integrity mismatch")
    TARGET.mkdir()
    for name in FROZEN - {"evaluation_plan.json"}:
        copyfile(SOURCE / name, TARGET / name)
    plan = json.loads((SOURCE / "evaluation_plan.json").read_text(encoding="utf-8"))
    if plan["max_output_tokens"] != 1200 or plan["prompt_version"] != "rca-evidence-v4":
        raise RuntimeError("Unexpected source plan")
    previous = {row["path"]: row["sha256"] for row in plan["source_code"]}
    provider = "app/llm_provider.py"
    if provider not in previous or digest(ROOT / provider) == previous[provider]:
        raise RuntimeError("Expected a changed provider implementation")
    for row in plan["source_code"]:
        if row["path"] == provider:
            row["sha256"] = digest(ROOT / provider)
    plan["prior_freeze_sha256"] = digest(SOURCE / "freeze_manifest.sha256")
    plan["revision_reason"] = "60-second Gemini request timeout after three 20-second 504 responses"
    plan["provider_timeout_seconds"] = 60
    plan["minimum_interval_seconds"] = 15
    (TARGET / "evaluation_plan.json").write_text(
        json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    with (TARGET / "freeze_manifest.sha256").open("x", encoding="ascii", newline="\n") as stream:
        for name in sorted(FROZEN):
            stream.write(f"{digest(TARGET / name)}  {name}\n")
    ready = gate(freeze_dir=TARGET)
    (TARGET / "exploratory_readiness.json").write_text(
        json.dumps(ready, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "NEW_FREEZE_READY", "provider_timeout_seconds": 60,
                      "freeze_index_sha256": ready["freeze_index_sha256"], "api_calls": 0}, indent=2))


if __name__ == "__main__":
    main()
