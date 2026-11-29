"""Freeze a new development rerun that also retries transport timeouts."""
import json
from shutil import copyfile
from tools.collect_benchmark_7a1 import digest
from tools.freeze_benchmark_7a8r import FROZEN,ROOT,gate

SOURCE=ROOT/"experiments/benchmark_7a8r_v4_development_20"
TARGET=ROOT/"experiments/benchmark_7a8r_v4_development_20_timeout_retry"

def main():
    gate(freeze_dir=SOURCE)
    if TARGET.exists():
        raise RuntimeError("Development freeze exists; do not overwrite")
    TARGET.mkdir()
    for name in FROZEN-{"evaluation_plan.json"}:
        copyfile(SOURCE/name,TARGET/name)
    plan=json.loads((SOURCE/"evaluation_plan.json").read_text(encoding="utf-8"))
    plan.update({"retry_on_transport_timeout":True,
                 "transport_timeout_receipt":"UNKNOWN_POSSIBLY_PROCESSED",
                 "revision_reason":"Development full rerun: also retry transport timeout at most twice; each uncertain attempt counts toward cap",
                 "prior_freeze_sha256":digest(SOURCE/"freeze_manifest.sha256")})
    (TARGET/"evaluation_plan.json").write_text(json.dumps(plan,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    with (TARGET/"freeze_manifest.sha256").open("x",encoding="ascii",newline="\n") as stream:
        for name in sorted(FROZEN):
            stream.write(f"{digest(TARGET/name)}  {name}\n")
    ready=gate(freeze_dir=TARGET)
    (TARGET/"exploratory_readiness.json").write_text(json.dumps(ready,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"DEVELOPMENT_FREEZE_READY","freeze_index_sha256":ready["freeze_index_sha256"],"api_calls":0},indent=2))

if __name__=="__main__":
    main()
