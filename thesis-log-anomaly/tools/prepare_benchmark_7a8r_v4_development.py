"""Freeze development rerun of all 20 slots with bounded transient and validation retries."""
import json
from shutil import copyfile
from tools.collect_benchmark_7a1 import digest
from tools.freeze_benchmark_7a8r import FROZEN, ROOT, gate

SOURCE=ROOT/"experiments/benchmark_7a8r_exploratory_v4_retry_v2"
TARGET=ROOT/"experiments/benchmark_7a8r_v4_development_20"

def main():
    gate(freeze_dir=SOURCE)
    if TARGET.exists():
        raise RuntimeError("Development plan exists; verify it without recreating")
    TARGET.mkdir()
    for name in FROZEN-{"evaluation_plan.json"}:
        copyfile(SOURCE/name,TARGET/name)
    plan=json.loads((SOURCE/"evaluation_plan.json").read_text(encoding="utf-8"))
    plan.update({"evaluation_scope":"DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK",
                 "retry_on_invalid_output":True,
                 "continue_after_failed_slots":True,
                 "max_api_attempts":60,
                 "revision_reason":"System development: rerun all 20 slots, retry invalid output and 503/504 up to twice; preserve all attempts",
                 "prior_freeze_sha256":digest(SOURCE/"freeze_manifest.sha256")})
    (TARGET/"evaluation_plan.json").write_text(json.dumps(plan,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    with (TARGET/"freeze_manifest.sha256").open("x",encoding="ascii",newline="\n") as f:
        for name in sorted(FROZEN):
            f.write(f"{digest(TARGET/name)}  {name}\n")
    status=gate(freeze_dir=TARGET)
    (TARGET/"exploratory_readiness.json").write_text(json.dumps(status,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"DEVELOPMENT_PLAN_READY","freeze_index_sha256":status["freeze_index_sha256"],"api_calls":0},indent=2))

if __name__=="__main__":
    main()
