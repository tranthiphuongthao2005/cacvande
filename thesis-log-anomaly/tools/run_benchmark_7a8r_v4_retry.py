"""Execute the separate, frozen retry protocol; never reuse an earlier run directory."""
import argparse
import hashlib
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

from app.llm_analysis import AnalysisRequest, PROMPT_VERSION, prepare, validate_model
from app.llm_provider import GeminiProvider, ProviderFailure
from tools.freeze_benchmark_7a8r import ROOT, gate

FREEZE=ROOT/"experiments/benchmark_7a8r_v4_development_20_timeout_retry"

def retry_reason(result):
    if result["outcome"]=="PROVIDER_FAILURE":
        if result.get("upstream_http_status") in (503,504):
            return "TRANSIENT_UPSTREAM"
        if result.get("provider_error_code")=="PROVIDER_TIMEOUT" and result.get("upstream_http_status") is None:
            return "TRANSPORT_TIMEOUT_RECEIPT_UNKNOWN"
        if result.get("provider_error_code") in ("INVALID_MODEL_OUTPUT","PROVIDER_NO_STRUCTURED_RESULT"):
            return "INVALID_OUTPUT"
    if result["outcome"]=="INVALID_OUTPUT":
        return "INVALID_OUTPUT"
    return None

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_new(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("x",encoding="utf-8",newline="\n") as f:
        json.dump(value,f,ensure_ascii=False,indent=2)
        f.write("\n")

def inputs():
    plan=read(FREEZE/"evaluation_plan.json")
    cases={r["case_id"]:r for r in read(FREEZE/"inference_manifest.json")["records"]}
    if (len(cases)!=10 or len(plan["calls"])!=20 or plan["retries"]!=2
            or plan["max_api_attempts"]!=60 or plan["retry_delays_seconds"]!=[30,60]
            or plan["retry_on_provider_http_status"]!=[503,504]
            or plan.get("retry_on_invalid_output") is not True
            or plan.get("retry_on_transport_timeout") is not True
            or plan.get("continue_after_failed_slots") is not True
            or plan["prompt_version"]!=PROMPT_VERSION or plan["max_output_tokens"]!=1200
            or [x["sequence"] for x in plan["calls"]]!=list(range(1,21))):
        raise RuntimeError("Unexpected retry plan")
    rows=[]
    for slot in plan["calls"]:
        source=cases[slot["case_id"]]["snapshots"][slot["mode"]]
        path=ROOT/source["path"]
        if hashlib.sha256(path.read_bytes()).hexdigest()!=source["sha256"]:
            raise RuntimeError("Snapshot checksum mismatch")
        raw=read(path)
        query=AnalysisRequest(trace_id=raw["trace_id"],mode=slot["mode"],
                              service_name="order" if slot["mode"]=="single_service" else None)
        evidence=prepare(raw,query,plan["input_evidence_ascii_bytes"])
        if not evidence.events or evidence.omitted or evidence.redacted:
            raise RuntimeError("Input event missing or filtered")
        rows.append((slot,query,evidence,source))
    return plan,rows

def preflight(auth_path):
    ready=gate(auth_path,freeze_dir=FREEZE)
    plan,rows=inputs()
    print(json.dumps({"status":"READY_TO_EXECUTE" if ready["all_checks_met"] else "READY_FOR_APPROVAL",
                      "planned_slots":len(rows),"max_api_attempts":plan["max_api_attempts"],
                      "retries_for_503_504":plan["retries"],"retry_delays_seconds":plan["retry_delays_seconds"],
                      "retry_invalid_output":plan["retry_on_invalid_output"],
                      "retry_transport_timeout":plan["retry_on_transport_timeout"],
                      "continue_after_failed_slots":plan["continue_after_failed_slots"],
                      "prompt_version":plan["prompt_version"],"max_output_tokens":plan["max_output_tokens"],
                      "freeze_index_sha256":ready["freeze_index_sha256"],"gates":ready["gates"],"api_calls":0},indent=2))

def execute(auth_path,output):
    ready=gate(auth_path,freeze_dir=FREEZE)
    auth=read(auth_path)
    if not ready["all_checks_met"] or auth.get("status")!="APPROVED":
        raise RuntimeError("Operator approval and Gemini credential required")
    expires=datetime.fromisoformat(auth["expires_at_utc"])
    if not 0<(expires-datetime.now(timezone.utc)).total_seconds()<=3600:
        raise RuntimeError("Authorization expired or exceeds one hour")
    plan,rows=inputs()
    output=output.resolve()
    if (not output.is_relative_to((ROOT/"experiments").resolve())
            or output.is_relative_to(FREEZE.resolve()) or output.exists()):
        raise RuntimeError("Choose a new directory under experiments, outside the freeze")
    output.mkdir()
    write_new(output/"run_manifest.json",{"authorization_id":auth["authorization_id"],
              "freeze_index_sha256":ready["freeze_index_sha256"],"status":"STARTED",
              "planned_slots":20,"max_api_attempts":60,"retries":2,
              "retry_delays_seconds":[30,60],"prompt_version":PROMPT_VERSION,
              "model":auth["model_snapshot"],"created_at_utc":datetime.now(timezone.utc).isoformat()})
    count=0
    completed=[]
    last_started=None
    for slot,query,evidence,source in rows:
        stem=f'{slot["sequence"]:02d}-{slot["case_id"]}-{slot["mode"]}'
        attempts=[]
        for attempt in range(1,4):
            if datetime.now(timezone.utc)>=expires:
                write_new(output/"stopped_early.json",{"reason":"AUTHORIZATION_EXPIRED","slot":slot["sequence"],"attempt":attempt})
                return
            if count>=plan["max_api_attempts"]:
                write_new(output/"stopped_early.json",{"reason":"CALL_CAP_REACHED","slot":slot["sequence"]})
                return
            if last_started is not None:
                time.sleep(max(0,15-(time.monotonic()-last_started)))
            last_started=time.monotonic()
            count+=1
            base={"sequence":slot["sequence"],"case_id":slot["case_id"],"mode":slot["mode"],
                  "attempt":attempt,"source_snapshot":source,"input_event_ids":list(evidence.events),
                  "input_sha256":hashlib.sha256(evidence.payload.encode("ascii")).hexdigest(),
                  "started_at_utc":datetime.now(timezone.utc).isoformat()}
            attempt_path=output/"attempts"/f"{stem}-attempt{attempt}.json"
            write_new(attempt_path,{**base,"outcome":"STARTED"})
            start=time.perf_counter()
            provider=GeminiProvider(os.environ["GEMINI_API_KEY"],auth["model_snapshot"],1200,query.trace_id)
            try:
                response=provider.generate(evidence)
                parsed,warnings=validate_model(response.body,evidence)
                result={"outcome":"VALID_OUTPUT","parsed_output":parsed.model_dump(mode="json"),
                        "model_snapshot":response.model,"validation_warnings":warnings,
                        "token_usage":response.usage}
            except ProviderFailure as exc:
                result={"outcome":"PROVIDER_FAILURE","provider_error_code":exc.code,
                        "provider_http_status":exc.status,
                        "upstream_http_status":exc.upstream_http_status}
            except (ValueError,TypeError) as exc:
                result={"outcome":"INVALID_OUTPUT","validation_error":str(exc)}
            finally:
                provider.close()
            result={**base,**result,"latency_ms":round((time.perf_counter()-start)*1000,3),
                    "completed_at_utc":datetime.now(timezone.utc).isoformat()}
            write_new(output/"attempt_results"/attempt_path.name,result)
            attempts.append(result)
            reason=retry_reason(result)
            if reason is None or attempt==3:
                break
            delay=plan["retry_delays_seconds"][attempt-1]
            print(json.dumps({"sequence":slot["sequence"],"attempt":attempt,
                              "error_http":result.get("upstream_http_status"),
                              "retry_reason":reason,
                              "wait_seconds":delay}),flush=True)
            time.sleep(delay)
        final={**attempts[-1],"attempt_count":len(attempts),"attempts_used":count}
        write_new(output/"results"/f"{stem}.json",final)
        completed.append(final)
        print(json.dumps({"sequence":slot["sequence"],"case_id":slot["case_id"],
                          "mode":slot["mode"],"outcome":final["outcome"],
                          "attempt_count":len(attempts)}),flush=True)
    write_new(output/"summary.json",{"status":"COMPLETED","planned_slots":20,
              "recorded_results":len(completed),"valid_outputs":sum(x["outcome"]=="VALID_OUTPUT" for x in completed),
              "failed_slots":sum(x["outcome"]!="VALID_OUTPUT" for x in completed),
              "api_attempts":count,"retries_used":count-20,
              "evaluation_scope":"DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK"})

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorization",type=Path,required=True)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preflight",action="store_true")
    mode.add_argument("--execute",action="store_true")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.execute:
        if args.output is None:
            parser.error("--execute requires --output")
        execute(args.authorization,args.output)
    else:
        preflight(args.authorization)

if __name__=="__main__":
    main()
