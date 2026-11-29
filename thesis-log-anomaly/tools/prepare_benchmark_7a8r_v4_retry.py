"""Freeze a new 20-slot protocol with up to two retries for transient 503/504."""
import json
from shutil import copyfile
from tools.collect_benchmark_7a1 import digest
from tools.freeze_benchmark_7a8r import FROZEN, ROOT, gate

SOURCE=ROOT/"experiments/benchmark_7a8r_exploratory_v4_retry"
TARGET=ROOT/"experiments/benchmark_7a8r_exploratory_v4_retry_v2"

def main():
    entries=[line.split("  ",1) for line in (SOURCE/"freeze_manifest.sha256").read_text(encoding="ascii").splitlines()]
    if len(entries)!=len(FROZEN) or {name for _,name in entries}!=FROZEN or any(digest(SOURCE/name)!=sha for sha,name in entries):
        raise RuntimeError("Source freeze integrity mismatch")
    if TARGET.exists():
        raise RuntimeError("Retry freeze already exists; never overwrite")
    TARGET.mkdir()
    for name in FROZEN-{"evaluation_plan.json"}:
        copyfile(SOURCE/name,TARGET/name)
    plan=json.loads((SOURCE/"evaluation_plan.json").read_text(encoding="utf-8"))
    for row in plan["source_code"]:
        if row["path"]=="app/llm_provider.py":
            row["sha256"]=digest(ROOT/row["path"])
    plan.update({"retries":2,"max_api_attempts":60,
                 "retry_on_provider_http_status":[503,504],
                 "retry_delays_seconds":[30,60],
                 "minimum_interval_seconds":15,
                 "revision_reason":"Versioned retry policy for transient Gemini 503/504; keep old runs separate",
                 "prior_freeze_sha256":digest(SOURCE/"freeze_manifest.sha256")})
    (TARGET/"evaluation_plan.json").write_text(json.dumps(plan,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    with (TARGET/"freeze_manifest.sha256").open("x",encoding="ascii",newline="\n") as f:
        for name in sorted(FROZEN):
            f.write(f"{digest(TARGET/name)}  {name}\n")
    result=gate(freeze_dir=TARGET)
    (TARGET/"exploratory_readiness.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"RETRY_FREEZE_READY","freeze_index_sha256":result["freeze_index_sha256"],"api_calls":0},indent=2))

if __name__=="__main__":
    main()
