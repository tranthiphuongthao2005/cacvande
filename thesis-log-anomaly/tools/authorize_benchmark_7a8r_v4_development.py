"""Operator approval for 20-slot development rerun, capped at 60 Gemini attempts."""
import argparse
import json
from datetime import datetime,timedelta,timezone
from tools.freeze_benchmark_7a8r import ROOT,gate

FREEZE=ROOT/"experiments/benchmark_7a8r_v4_development_20_timeout_retry"
PENDING=ROOT/"experiments/benchmark_7a8r_v4_development_timeout_retry_authorization.pending.json"
APPROVED=ROOT/"experiments/benchmark_7a8r_v4_development_timeout_retry_authorization.approved.json"

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approve-up-to-60-new-attempts",action="store_true",required=True)
    parser.parse_args()
    if APPROVED.exists():
        raise RuntimeError("Authorization already exists; never reuse it")
    auth=json.loads(PENDING.read_text(encoding="utf-8"))
    ready=gate(freeze_dir=FREEZE)
    if (auth["status"]!="PENDING" or auth["freeze_index_sha256"]!=ready["freeze_index_sha256"]
            or auth["max_calls"]!=60 or auth["retries"]!=2
            or auth["evaluation_scope"]!="DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK"):
        raise RuntimeError("Authorization and development plan differ")
    now=datetime.now(timezone.utc)
    auth.update({"authorization_id":"benchmark-7a8r-v4-development-timeout-retry-002",
                 "status":"APPROVED","approved_at_utc":now.isoformat(),
                 "expires_at_utc":(now+timedelta(minutes=55)).isoformat()})
    with APPROVED.open("x",encoding="utf-8",newline="\n") as f:
        json.dump(auth,f,indent=2)
        f.write("\n")
    print(json.dumps({"status":"APPROVED","planned_slots":20,"max_api_attempts":60,
                      "expires_at_utc":auth["expires_at_utc"],"api_calls":0},indent=2))

if __name__=="__main__":
    main()
