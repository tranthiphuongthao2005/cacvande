"""Create a new immutable 1200-token freeze from the verified v4 dataset; no API calls."""

import json
from pathlib import Path
from shutil import copyfile

from tools.collect_benchmark_7a1 import digest
from tools.freeze_benchmark_7a8r import FROZEN, OUT, ROOT, gate

NEW = ROOT / "experiments/benchmark_7a8r_exploratory_v4_1200"


def main():
    gate()
    if NEW.exists():
        raise RuntimeError("1200-token freeze already exists; verify it without recreating")
    NEW.mkdir()
    for name in FROZEN - {"evaluation_plan.json"}:
        copyfile(OUT / name, NEW / name)
    plan = json.loads((OUT / "evaluation_plan.json").read_text(encoding="utf-8"))
    if plan["max_output_tokens"] != 800 or plan["prompt_version"] != "rca-evidence-v4":
        raise RuntimeError("Unexpected source plan")
    plan["max_output_tokens"] = 1200
    plan["prior_freeze_sha256"] = digest(OUT / "freeze_manifest.sha256")
    plan["revision_reason"] = "Follow successful 1200-token v4 smoke; retain interrupted 800-token run separately"
    (NEW / "evaluation_plan.json").write_text(
        json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    with (NEW / "freeze_manifest.sha256").open("x", encoding="ascii", newline="\n") as stream:
        for name in sorted(FROZEN):
            stream.write(f"{digest(NEW / name)}  {name}\n")
    readiness = gate(freeze_dir=NEW)
    (NEW / "exploratory_readiness.json").write_text(
        json.dumps(readiness, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "NEW_FREEZE_READY", "max_output_tokens": 1200,
                      "freeze_index_sha256": readiness["freeze_index_sha256"],
                      "api_calls": 0}, indent=2))


if __name__ == "__main__":
    main()
