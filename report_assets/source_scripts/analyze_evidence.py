"""Recompute metrics only from saved CSV/JSON. No model loads, inference, tests or APIs."""
from common import *
from collections import defaultdict, Counter
import numpy as np

def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def verify_historical():
    checks=[]
    def check(manifest,path,expected):
        path=Path(path)
        if not path.is_relative_to(ROOT): return
        actual=digest(path) if path.is_file() else None
        checks.append({'manifest':str(manifest),'path':path.relative_to(ROOT).as_posix(),'expected':expected,'actual':actual,'status':'PASS' if actual==expected else 'MISSING' if actual is None else 'MISMATCH'})
    art=read(R+'thesis_results/ARTIFACT_MANIFEST.json')
    for k,v in art['sources_sha256'].items():check(R+'thesis_results/ARTIFACT_MANIFEST.json',ROOT/R/k.replace('\\','/'),v)
    for k,v in art['outputs_sha256'].items():check(R+'thesis_results/ARTIFACT_MANIFEST.json',ROOT/R/'thesis_results'/k.replace('\\','/'),v)
    rec=read(R+'final_recovery_seed123/recovery_preflight.json')
    for k,v in rec['original_and_protected_files_sha256'].items():check(R+'final_recovery_seed123/recovery_preflight.json',ROOT/M/k.replace('\\','/'),v)
    lock=read(R+'pre_final_audit_seed123/frozen_protocol.json')
    for key,path in [('checkpoint_sha256',lock['checkpoint']),('feature_manifest_sha256','hdfs_locked_features_seed123/feature_manifest.json'),('frozen_scorer_sha256','pre_final_audit.py')]:check('frozen_protocol.json',ROOT/R/path.replace('\\','/'),lock[key])
    for name,row in lock['final_metadata'].items():
        if isinstance(row,dict):check('frozen_protocol.json',ROOT/R/row['feature_path'].replace('\\','/'),row['feature_sha256'])
    canonical=dict(lock); expected=canonical.pop('lock_sha256')
    actual=hashlib.sha256(json.dumps(canonical,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    checks.append({'manifest':'frozen_protocol.json','path':R+'pre_final_audit_seed123/frozen_protocol.json','expected':expected,'actual':actual,'status':'PASS' if actual==expected else 'MISMATCH','method':'canonical JSON excluding lock_sha256'})
    for p in (ROOT/T/'experiments').rglob('*.sha256'):
        content=p.read_text().strip()
        for line in content.splitlines():
            parts=line.split(maxsplit=1)
            if len(parts)==2:check(p.relative_to(ROOT).as_posix(),p.parent/parts[1].strip().lstrip('*'),parts[0])
            elif len(parts)==1 and re.fullmatch('[a-f0-9]{64}',parts[0]):
                candidate=p.with_suffix('.json')
                if candidate.is_file():check(p.relative_to(ROOT).as_posix(),candidate,parts[0])
    for p in (ROOT/T/'experiments').rglob('*.json'):
        data=json.loads(p.read_text(encoding='utf-8-sig'))
        if p.name in {'checksum_manifest.json','bundle_sha256.json'} and isinstance(data,dict):
            for k,v in data.items():
                if isinstance(v,str) and re.fullmatch('[a-f0-9]{64}',v):check(p.relative_to(ROOT).as_posix(),p.parent/k.replace('\\','/'),v)
        def walk(obj,location=''):
            if isinstance(obj,dict):
                if isinstance(obj.get('path'),str) and isinstance(obj.get('sha256'),str) and not Path(obj['path']).is_absolute():
                    relative=obj['path'].replace('\\','/')
                    candidates=[ROOT/T/relative,p.parent/relative]
                    # Reviewer packets sometimes use a run-relative short path but
                    # also declare the full path in supporting_evidence.artifacts.
                    supporting=data.get('supporting_evidence',{}).get('artifacts',{}) if isinstance(data,dict) else {}
                    if relative in supporting and isinstance(supporting[relative],dict):
                        candidates.append(ROOT/T/supporting[relative].get('path','__missing__'))
                    match=next((q for q in candidates if q.is_file()),None)
                    if match is None:
                        suffix='/'+relative
                        matches=[q for q in (ROOT/T/'experiments').rglob(Path(relative).name) if q.as_posix().endswith(suffix)]
                        if len(matches)==1:match=matches[0]
                    if match is None:match=candidates[0]
                    check(p.relative_to(ROOT).as_posix(),match,obj['sha256'])
                for k,v in obj.items():
                    if k in {'source_sha256','source_hashes','frozen_source_sha256'} and isinstance(v,dict):
                        for name,h in v.items():
                            if isinstance(h,str) and re.fullmatch('[a-f0-9]{64}',h):check(p.relative_to(ROOT).as_posix(),ROOT/T/name,h)
                    if isinstance(v,(list,dict)):walk(v,location+'/'+k)
            elif isinstance(obj,list):
                for v in obj:walk(v,location)
        walk(data)
    csvout('evidence/historical_integrity_checks.csv',checks)
    dump('evidence/historical_integrity_summary.json',{'checks':len(checks),'status_counts':dict(Counter(c['status'] for c in checks)),'failed_checks':[c for c in checks if c['status']!='PASS'],'note':'Includes overlapping hash references; not unique files. No baseline rewritten. Source changes invalidate formal comparability; descriptive newer run has separate scope.'})
    return checks

def metrics(g):
    y=np.array([int(r['label']) for r in g]);p=np.array([int(r['prediction']) for r in g]);s=np.array([float(r['score']) for r in g])
    tn=int(((y==0)&(p==0)).sum());fp=int(((y==0)&(p==1)).sum());fn=int(((y==1)&(p==0)).sum());tp=int(((y==1)&(p==1)).sum())
    div=lambda a,b:a/b if b else 0.
    precision=div(tp,tp+fp);recall=div(tp,tp+fn);f1=div(2*tp,2*tp+fp+fn)
    normal_f1=div(2*tn,2*tn+fp+fn)
    auc=float(((s[y==1,None]>s[None,y==0]).sum()+.5*(s[y==1,None]==s[None,y==0]).sum())/((y==1).sum()*(y==0).sum()))
    order=np.argsort(-s,kind='stable'); yy=y[order];ss=s[order];ends=np.r_[np.flatnonzero(np.diff(ss)),len(ss)-1]
    tps=np.cumsum(yy)[ends];precision_at=tps/(ends+1);ap=float(np.sum(np.diff(np.r_[0,tps])/sum(yy)*precision_at))
    return {'binary_precision':precision,'binary_recall':recall,'binary_f1':f1,'macro_f1':(f1+normal_f1)/2,'roc_auc':auc,'average_precision':ap,'fpr':div(fp,tn+fp),'tn':tn,'fp':fp,'fn':fn,'tp':tp,'prediction_threshold_matches':bool(np.all(p==(s>0)))}

def analyze():
    checks=verify_historical()
    finalpred=rows(R+'final_recovery_seed123/final_predictions.csv'); finalruns=rows(R+'final_recovery_seed123/final_runs.csv')
    grouped=defaultdict(list)
    for r in finalpred: grouped[(int(r['seed']),r['method'])].append(r)
    recomputed=[]; failures=[]
    for r in finalruns:
        seed=int(r['seed']);method=r['method'];g=grouped[(seed,method)];m=metrics(g)
        for key,v in m.items():
            if key in r and abs(float(r[key])-v)>1e-10:failures.append({'seed':seed,'method':method,'metric':key,'saved':r[key],'recomputed':v})
        if not m['prediction_threshold_matches']:failures.append({'seed':seed,'method':method,'error':'threshold'})
        if len(g)!=200 or len({q['block_id'] for q in g})!=200: failures.append({'seed':seed,'method':method,'error':'query IDs'})
        recomputed.append({'seed':seed,'method':method,**m})
    for seed in range(1000,1020):
        rr=[r for r in finalruns if int(r['seed'])==seed]
        if len(rr)!=2 or rr[0]['support_sha256']!=rr[1]['support_sha256'] or rr[0]['query_sha256']!=rr[1]['query_sha256']:failures.append({'seed':seed,'error':'unpaired support/query'})
    csvout('evidence/recomputed_final_metrics.csv',recomputed)
    summaries=[]
    for method in ['single','length_two']:
        group=[r for r in recomputed if r['method']==method]
        for key in ['binary_precision','binary_recall','binary_f1','macro_f1','roc_auc','average_precision','fpr','tn','fp','fn','tp']:
            v=np.array([r[key] for r in group],float)
            summaries.append({'method':method,'metric':key,'n_seeds':len(v),'mean':float(v.mean()),'std_ddof1':float(v.std(ddof=1)),'source':R+'final_recovery_seed123/final_predictions.csv'})
    csvout('evidence/final_mean_sd.csv',summaries)
    saved_summary=read(R+'final_recovery_seed123/final_summary.json')
    for row in summaries:
        saved=saved_summary['metrics'][row['method']][row['metric']]
        for ours,theirs in [('mean','mean'),('std_ddof1','std')]:
            if abs(row[ours]-saved[theirs])>1e-10:failures.append({'method':row['method'],'metric':row['metric'],'error':'mean/SD summary mismatch'})
    canonical_ids={(q['block_id'],q['label'],q['length']) for q in next(iter(grouped.values()))}
    for key,g in grouped.items():
        if {(q['block_id'],q['label'],q['length']) for q in g}!=canonical_ids:failures.append({'run':key,'error':'query pool changed across runs'})
    length=[]
    for method in ['single','length_two']:
        for lo,hi in [(2,4),(5,19),(20,29),(30,50)]:
            for label in [0,1]:
                vals=[];den=[]
                for seed in range(1000,1020):
                    g=[r for r in grouped[(seed,method)] if lo<=int(r['length'])<=hi and int(r['label'])==label]
                    if g: vals.append(sum(int(r['prediction']) for r in g)/len(g));den.append(len(g))
                length.append({'method':method,'length_bin':f'{lo}-{hi}','label':label,'metric':'Recall' if label else 'FPR','n_unique_queries':den[0] if den else 0,'n_seeds':len(vals),'mean':float(np.mean(vals)) if vals else None,'std_ddof1':float(np.std(vals,ddof=1)) if len(vals)>1 else None,'source':R+'final_recovery_seed123/final_predictions.csv'})
    csvout('evidence/final_length_metrics.csv',length)
    llmdir=E+'benchmark_7a8r_v4_development_timeout_retry_run_001/'
    llm=[]
    for p in sorted((ROOT/llmdir/'results').glob('*.json')):
        a=json.loads(p.read_text(encoding='utf-8')); parsed=a.get('parsed_output') or {};usage=a.get('token_usage') or {}
        llm.append({'case_id':a['case_id'],'mode':a['mode'],'outcome':a['outcome'],'analysis_status':parsed.get('analysis_status'),'service':parsed.get('suspected_root_cause_service'),'latency_ms_final_attempt':a.get('latency_ms'),'input_tokens':usage.get('input_tokens'),'output_tokens':usage.get('output_tokens'),'total_tokens':usage.get('total_tokens'),'attempts':a.get('attempt_count',a.get('attempts_used')),'input_event_count':len(a.get('input_event_ids',[])),'claim_review_required':'CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW' in a.get('validation_warnings',[]),'source':p.relative_to(ROOT).as_posix(),'ground_truth_status':'DERIVED_UNVERIFIED','root_cause_accuracy':'NOT_AVAILABLE','evidence_support_rate':'NOT_AVAILABLE','unsupported_claim_rate':'NOT_AVAILABLE','cost_usd':'NOT_AVAILABLE'})
    csvout('evidence/llm_development_results.csv',llm)
    llmsummary=[]
    for mode in ['single_service','cross_service']:
        g=[r for r in llm if r['mode']==mode]
        llmsummary.append({'mode':mode,'n':len(g),'valid_outputs':sum(r['outcome']=='VALID_OUTPUT' for r in g),'analyzed':sum(r['analysis_status']=='ANALYZED' for r in g),'insufficient':sum(r['analysis_status']=='INSUFFICIENT_EVIDENCE' for r in g),'median_final_attempt_ms':statistics.median(r['latency_ms_final_attempt'] for r in g),'input_tokens':sum(r['input_tokens'] or 0 for r in g),'output_tokens':sum(r['output_tokens'] or 0 for r in g),'scope':'DEVELOPMENT_RERUN_NOT_BLIND_BENCHMARK'})
    csvout('evidence/llm_development_summary.csv',llmsummary)
    # Saved logs and snapshots, no additional API reads.
    micro=[]
    manifest=read(E+'benchmark_7a8r_v4_development_20_timeout_retry/evaluation_manifest.json')
    for r in manifest['records']:
        for mode,snapshot in r['snapshots'].items():
            d=read(T+snapshot['path'])
            micro.append({'case_id':r['case_id'],'mode':mode,'event_count':d['event_count'],'completeness':d['completeness_status'],'source':T+snapshot['path'],'service_counts':dict(Counter(e['service_name'] for e in d['events']))})
    dump('evidence/context_pair_stats.json',micro)
    dump('evidence/analysis_verification.json',{'final_rows':len(finalpred),'final_runs':len(finalruns),'recomputed_runs':len(recomputed),'metric_mismatches':failures,'llm_slots':len(llm),'llm_modes':llmsummary,'integrity_status_counts':dict(Counter(c['status'] for c in checks)),'status':'PASS_SAVED_METRICS' if not failures else 'FAIL','not_executed':['model loading','model forward','HDFS final evaluation','training','Docker','external APIs','system tests']})
    if failures:raise RuntimeError('Saved metrics failed verification; stop chart generation for HDFS')
    print(json.dumps({'final_rows':len(finalpred),'metrics_mismatches':len(failures),'historical_integrity':dict(Counter(c['status'] for c in checks)),'llm':llmsummary},ensure_ascii=False))
if __name__=='__main__':analyze()
