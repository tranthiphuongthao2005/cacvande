"""29 report tables with editable Markdown, UTF-8 CSV and A4 longtable LaTeX."""
from common import *
import ast
from collections import Counter

LIMITATIONS=[
 ('L01','Domain Microservices','MeCoLog scoring chưa sẵn sàng: DOMAIN_NOT_VALIDATED; chưa có approved snapshot adapter.',T+'app/hybrid_detection.py'),
 ('L02','FPR LA-MP','HDFS final FPR tăng 31,50 điểm phần trăm ở ngưỡng 0; Precision giảm.',R+'final_recovery_seed123/final_summary.json'),
 ('L03','Thống kê HDFS','20 seed dùng chung checkpoint/query cân bằng 100/100; không phải 20 dataset độc lập; chưa kiểm prevalence tự nhiên.',R+'pre_final_audit_seed123/frozen_protocol.json'),
 ('L04','Padding encoder','Model.encode không truyền padding mask; p_type=0 cũng là NUM; vị trí pad không được chứng minh trung tính.',M+'model.py'),
 ('L05','Domain shift','Pilot 62/62 HDFS fallback; 638/700 pad; split thiếu Normal ở development/evaluation.',E+'micro_compatibility_seed123.json'),
 ('L06','Nhãn LLM','10 case reference DERIVED_UNVERIFIED; formal split BLOCKED_PROTOCOL_MISMATCH; chưa chấm RCA độc lập.',E+'benchmark_7a8/benchmark_lock_readiness.json'),
 ('L07','Độ đầy đủ context','Single UNKNOWN / Cross PARTIAL; chưa chứng minh source coverage và transport handoff; không suy vắng event là không có lỗi.',T+'app/incident_context.py'),
 ('L08','Evidence Validation','Kiểm ID/fact cấu trúc; chưa xác nhận ý nghĩa supports_claim hoặc quan hệ nhân quả.',T+'app/llm_analysis.py'),
 ('L09','LLM latency/chi phí','Latency development là attempt cuối hợp lệ; token coverage thiếu billing toàn attempt; estimated_cost=null.',T+'docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md'),
 ('L10','E2E mẫu nhỏ','Local live chỉ 5 trace, mỗi scenario 1 mẫu; service-match 2/4 là đối chiếu kỹ thuật, không phải accuracy RCA được review.',E+'pipeline_evaluation_001/summary.json'),
 ('L11','Clock/tài nguyên','Clock log/API chưa hiệu chuẩn; 6 mẫu docker stats rời rạc không đại diện peak.',T+'docs/AUTOMATIC_PIPELINE_EVALUATION.md'),
 ('L12','Consistency','Không có transaction/FK xuyên service; check dependency rồi insert Order có race.',T+'app/api.py'),
 ('L13','Incident identity','Một operator credential nội bộ; human verification chưa bật; không auto-remediation.',T+'docs/INCIDENT_API_CONTRACT.md'),
 ('L14','Integrity lịch sử','Digest code LLM khác plan cũ; plan Stage 9.7 và raw capture smoke có lệch byte. Phải giữ FAIL theo phạm vi.', 'report_assets/evidence/historical_integrity_checks.csv'),
 ('L15','Phạm vi kiểm thử','Campaign/suite chồng lấn; có 10 PostgreSQL SKIP trong Stage 9.7; không cộng tổng các mốc.',T+'docs/STAGE_9_7_READINESS.md'),
 ('L16','Tái lập final','Final ban đầu lỗi serialize NumPy int32; số liệu hợp lệ lấy từ recovery riêng, không bỏ qua sự cố.',R+'final_recovery_seed123/RECOVERY_REPORT.md'),
 ('L17','OpenAI','Có adapter và fixture SDK; chưa có bằng chứng OpenAI live. Gemini live có artifact riêng.',T+'docs/LLM_VERIFICATION.md'),
 ('L18','Tài liệu cũ','README tham chiếu baseline/ và preprocess_hdfs.py không có trong checkout; không thể coi mọi hướng dẫn cũ là khả dụng.',M+'README.md')
]
STATUS=[
 ('MeCoLog Encoder/GKI/RoPE/APCL','Kế thừa','IMPLEMENTED','OFFLINE_SAVED','NOT_TESTED_LIVE trên Microservices',M+'model.py; '+R+'baseline100_seed123/training_audit.json'),
 ('LA-MP','Cải tiến','IMPLEMENTED','OFFLINE_LOCKED_FINAL_RECOVERY','NOT_READY_FOR_SCORING trên Microservices',R+'pre_final_audit.py; '+R+'final_recovery_seed123/final_predictions.csv'),
 ('User/Product/Order + PostgreSQL','Xây dựng mới','IMPLEMENTED','UNIT + INTEGRATION_SAVED','LIVE_SAVED',T+'docs/VERIFICATION.md'),
 ('ELK + Kibana','Xây dựng mới','IMPLEMENTED','CONFIG + SAVED_VERIFICATION','LIVE_SAVED',E+'elk_verification.json'),
 ('Rule R01–R08','Xây dựng mới','IMPLEMENTED','UNIT/MOCK_SAVED','LIVE_SAVED: 5 trace',E+'pipeline_evaluation_001/summary.json'),
 ('Hybrid AUTO / RULE_BASED','Xây dựng mới','IMPLEMENTED','UNIT/MOCK_MODEL_READY_SAVED','LIVE_SAVED: fallback DOMAIN_NOT_VALIDATED',T+'app/hybrid_detection.py; '+E+'pipeline_runtime_001.json'),
 ('Hybrid MECOLOG_ONLY','Xây dựng mới','IMPLEMENTED_GATE','MOCK_ROUTING_SAVED','503 NOT_READY_FOR_SCORING',T+'docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md'),
 ('Monitoring Worker','Xây dựng mới','IMPLEMENTED','OFFLINE/MOCK_SAVED','LIVE_SAVED + replay/restart',E+'pipeline_evaluation_001/results.json'),
 ('Context Retrieval/Integration','Xây dựng mới','IMPLEMENTED','OFFLINE/MOCK_SAVED','LIVE_SAVED; completeness PARTIAL/UNKNOWN',T+'app/context_integration_models.py; '+E+'context_verification.json'),
 ('LLM mock','Xây dựng mới','IMPLEMENTED','MOCK_PROVIDER; HTTP local','LIVE_LOCAL_WITH_MOCK, không phải real LLM',E+'llm_mock_verification.json'),
 ('Gemini LLM','Xây dựng mới','IMPLEMENTED','20 development outputs + 4 pipeline reports','LIVE_SAVED; causal quality UNVERIFIED',T+'docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md; '+E+'pipeline_evaluation_001/summary.json'),
 ('OpenAI adapter','Xây dựng mới','IMPLEMENTED','SDK_FIXTURE_SAVED','NOT_TESTED_LIVE',T+'app/llm_provider.py; '+T+'docs/LLM_VERIFICATION.md'),
 ('Evidence Validation','Xây dựng mới','IMPLEMENTED','FACT/SCHEMA_SAVED','LIVE_SAVED; semantic claim review missing',T+'app/llm_analysis.py'),
 ('n8n + Dispatcher','Xây dựng mới','IMPLEMENTED','STUB/LOCAL_MOCK_SAVED','LIVE_SAVED; execution 25–28',T+'workflows/detection-gemini-incident.json; '+E+'pipeline_evaluation_001/summary.json'),
 ('Incident/Dashboard','Xây dựng mới','IMPLEMENTED','UNIT/INTEGRATION_SAVED','LIVE_SAVED; 4 automatic incidents',T+'app/incident_store.py; '+E+'pipeline_evaluation_001/summary.json'),
 ('LLM benchmark formal','Xây dựng mới','PREPARED_NOT_FORMALLY_LOCKED','FROZEN_EXPLORATORY; DERIVED_UNVERIFIED','BLOCKED_PROTOCOL_MISMATCH',E+'benchmark_7a8/benchmark_lock_readiness.json'),
 ('Stage 9.7 isolated full campaign','Xây dựng mới','PREPARATION_ONLY','303 PASS / 10 SKIP documented','NOT_TESTED_LIVE theo campaign cũ',E+'system_e2e_9_7/limitations.json'),
 ('Local automatic pipeline evaluation','Xây dựng mới','EXECUTED_SAVED','5 business cases + replay/restart','LIVE_SAVED; scope riêng Stage 9.7',E+'pipeline_evaluation_001/summary.json')
]

def sql_tables():
    data=[];sqlblocks=read('report_assets/evidence/sql_schema.json')
    sqlout=[]
    for b in sqlblocks:
        text=b['sql'];sqlout.append('-- '+b['path']+':'+str(b['start'])+'-'+str(b['end'])+'\n'+text)
        for match in re.finditer(r'CREATE\s+TABLE\s+IF\s+NOT\s+EXISTS\s+(\w+)\s*\(',text,re.I):
            start=match.end();depth=1;i=start
            while i<len(text) and depth:
                if text[i]=='(':depth+=1
                elif text[i]==')':depth-=1
                i+=1
            body=' '.join(text[start:i-1].split());name=match.group(1)
            if b['path'].endswith('/storage.py'):store='users/products/orders (3 PostgreSQL riêng)'
            elif b['path'].endswith('/producer_accounting.py'):store='Producer accounting SQLite'
            elif b['path'].endswith('/scenario_incident_store.py'):store='Incident SQLite (legacy scenario)'
            elif b['path'].endswith('/incident_store.py'):store='Incident SQLite (managed)'
            else:store='Monitoring SQLite / upstream coordination'
            data.append({'Database':store,'Bảng':name,'Schema thực tế':body,'Nguồn':f"{b['path']}:{b['start']}-{b['end']}"})
    put('evidence/schema_complete.sql','-- Extraction only. Do not execute: separate database schemas and trigger placeholders.\n\n'+'\n\n'.join(sqlout))
    return data

def build():
    tech=[]
    for path in [M+'requirements.txt',T+'requirements.txt',T+'requirements-dev.txt',T+'requirements-llm.txt']:
        for i,line in enumerate(source_text(path).splitlines(),1):
            m=re.match(r'([\w\[\]-]+)==([^\s#]+)',line)
            if m:tech.append({'Công nghệ':m[1],'Phiên bản':m[2],'Loại bằng chứng':'PIN_KHAI_BÁO; chưa đo runtime hiện tại','Nguồn':f'{path}:{i}'})
    tags=set()
    for p in (ROOT/T).rglob('*'):
        if p.is_file() and (p.suffix in {'.yaml','.yml'} or p.name=='Dockerfile') and not '.venv' in p.parts:
            for i,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
                m=re.search(r'(?:image:|FROM)\s+([^\s]+)',line)
                if m and m[1] not in tags:tags.add(m[1]);tech.append({'Công nghệ':'Container image','Phiên bản':m[1],'Loại bằng chứng':'TAG_KHAI_BÁO; tag không phải immutable digest','Nguồn':f'{p.relative_to(ROOT).as_posix()}:{i}'})
    tech.extend([{'Công nghệ':'Docker / Compose','Phiên bản':'29.2.1 / v5.0.2','Loại bằng chứng':'RUNTIME_LỊCH_SỬ_ĐƯỢC_BÁO_CÁO','Nguồn':T+'docs/STAGE_9_7_READINESS.md'},{'Công nghệ':'Python nghiên cứu','Phiên bản':'3.11 theo requirements; chưa có binary trong checkout','Loại bằng chứng':'MỤC_TIÊU_MÔI_TRƯỜNG','Nguồn':M+'requirements.txt'}])
    table(1,'technologies_versions','Công nghệ và phiên bản',tech,6,notes='Phân biệt version pin, image tag và runtime lịch sử. Không dùng runtime tạo tài nguyên để thay cấu hình thực nghiệm.',sources=[M+'requirements.txt',T+'requirements.txt',T+'docs/STAGE_9_7_READINESS.md'])
    train=read(R+'baseline100_seed123/training_audit.json');lock=read(R+'pre_final_audit_seed123/frozen_protocol.json')
    env=[('Hệ điều hành','Windows x64; runtime CPU',M+'requirements.txt'),('CPU/RAM host (lịch sử)','12 logical CPUs; 8.048.712 KiB visible RAM',T+'docs/STAGE_9_7_READINESS.md'),('Docker VM (lịch sử)','4 CPU; 6.215.151.616 byte RAM',T+'docs/STAGE_9_7_READINESS.md'),('Torch / NumPy / threads',f"{lock['runtime']['torch']} / {lock['runtime']['numpy']} / {lock['runtime']['threads']}",R+'pre_final_audit_seed123/frozen_protocol.json'),('Huấn luyện 100 episodes',f"{train['seconds']:.4f} s; peak working set train {train['peak_working_set_mib_train']} MiB",R+'baseline100_seed123/training_audit.json'),('Checkpoint','1 layer; 8 heads; 768D; 32 tensors; strict load đã lưu',R+'pre_final_audit_seed123/frozen_protocol.json'),('Đợt pipeline live','poll 2 s; quiet 8 s; concurrency 1; Gemini max output 2400',T+'compose.pipeline-gemini.yaml')]
    table(2,'experiment_environment','Cấu hình môi trường thực nghiệm',[{'Hạng mục':a,'Giá trị':b,'Nguồn':c} for a,b,c in env],7,notes='Thông tin host là snapshot lịch sử; không đo lại máy hay Docker trong nhiệm vụ này.',sources=[R+'baseline100_seed123/training_audit.json',T+'docs/STAGE_9_7_READINESS.md'])
    roles={'Drain.py':'Drain: prefix tree, matching template, wildcard merge','config.py':'Cấu hình mặc định train/test; khác cấu hình checkpoint thực chạy','dataloader.py':'Dataset/loader tensor cho training','model.py':'ParamEncoder, GKI, RoPE, Transformer, CLS','losses.py':'APCL, prototypical contrastive và SupCon','meta_train.py':'Episode sampling, encode, objective, Adam, checkpoint','meta_test.py':'Prototype inference tổng quát; I/O ở top-level','parse_log.py':'Cấu hình parser dataset gốc','parse_thunderbird.py':'Parser Thunderbird; chưa có kết quả benchmark trong workspace','preprocess/datasets.py':'Đọc subset BGL/HDFS; labels/lineage/split','preprocess/parsing.py':'DrainAdapter fit/freeze/transform','preprocess/parameters.py':'Typed parameters, vocab, signed log1p, P=8/C=16','preprocess/embeddings.py':'Frozen local SBERT 768D','preprocess/npz_io.py':'Xuất/kiểm tra NPZ và metadata','preprocess/__main__.py':'Orchestrate preprocessing tái lập','real_smoke_cpu/pre_final_audit.py':'Locked scorer và pre-final development audit','real_smoke_cpu/final_recovery.py':'Serialization recovery; không thay scorer/model','real_smoke_cpu/prototype_experiments.py':'Development sweep support/grouping/method'}
    mf=[]
    for name,role in roles.items():
        sy=[r for r in SYMBOLS if r['path']==M+name]
        mf.append({'File':name,'Chức năng':role,'Hàm/lớp':', '.join(dict.fromkeys(r['symbol'] for r in sy)),'Nguồn':M+name})
    table(3,'mecolog_files','Chức năng các file MeCoLog',mf,3,notes='Danh mục đầy đủ 191 file Python và 1.383 symbol nằm trong evidence/source_symbols.json; bảng này chọn các file liên quan thuật toán.',sources=[M+'README.md',T+'docs/MECOLOG_HANDOFF.md'])
    manifest=read(R+'preprocessed_data/manifest.json');dsets=[]
    for domain,splits in manifest['class_counts'].items():
        for split,c in splits.items():dsets.append({'Dataset/split':domain+' '+split,'Normal':c['Normal'],'Anomaly':c['Anomaly'],'Đơn vị':'session subset','Nguồn':R+'preprocessed_data/manifest.json'})
    protocol=read(R+'hdfs_protocol_seed123.json')
    for pool,s in protocol['summary'].items():
        if isinstance(s,dict) and 'counts' in s:dsets.append({'Dataset/split':'HDFS '+pool,'Normal':s['counts'].get('Normal'),'Anomaly':s['counts'].get('Anomaly'),'Đơn vị':'locked session pool','Nguồn':R+'hdfs_protocol_seed123.json'})
    dsets.extend([{'Dataset/split':'Microservices pilot','Normal':2,'Anomaly':12,'Đơn vị':'14 trace / 62 event','Nguồn':E+'micro_compatibility_seed123.json'},{'Dataset/split':'LLM development cohort','Normal':2,'Anomaly':8,'Đơn vị':'10 case / 20 paired contexts','Nguồn':E+'benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json'},{'Dataset/split':'Local pipeline evaluation','Normal':1,'Anomaly':4,'Đơn vị':'5 business trace','Nguồn':E+'pipeline_evaluation_001/plan.json'}])
    table(4,'dataset_statistics','Thống kê dataset và cohort',dsets,7,notes='Các cohort là chiến dịch khác nhau, có thể liên quan nguồn; không cộng thành một dataset. Không dùng số subset thay thống kê toàn HDFS/BGL.',sources=[R+'preprocessed_data/manifest.json',R+'hdfs_protocol_seed123.json',E+'micro_compatibility_seed123.json'])
    prep=[('Drain','depth=4; st=0,5; fit train; freeze test',ref(M+'preprocess/parsing.py','DrainAdapter')),('SBERT','distilbert-base-nli-mean-tokens; mean pooling; 768D; local CPU',M+'preprocess/embeddings.py'),('BGL','window=stride=20; start line 15361; 80/20 subset split',M+'preprocess/datasets.py; '+R+'preprocessed_data/manifest.json'),('HDFS','BlockId session; window=50; shared raw lines excluded',M+'preprocess/datasets.py'),('Parameters','NUM/IP/HEX/PATH/STR; P=8; C=16; PAD=0; UNK=1',M+'preprocess/parameters.py'),('Vocab','Fit BGL training only; checkpoint key_vocab_size=12; char_vocab_size=42',R+'pre_final_audit_seed123/frozen_protocol.json'),('Số thực','sign(v) × log(1+|v|); finite required',ref(M+'preprocess/parameters.py','normalize_number')),('Padding/truncation','Zero padding/truncate window; giữ true length/lineage trong manifest',M+'preprocess/npz_io.py')]
    table(5,'preprocessing_config','Cấu hình tiền xử lý',[{'Thành phần':a,'Cấu hình':b,'Nguồn':c} for a,b,c in prep],3,sources=[M+'preprocess/__main__.py',R+'preprocessed_data/manifest.json'])
    args=train['argv'];actual={args[i]:args[i+1] for i in range(len(args)-1) if args[i].startswith('--')}
    config=ast.literal_eval(next(n for n in ast.walk(ast.parse(source_text(M+'config.py'))) if isinstance(n,ast.Return)).value)['meta_train']
    hypers=[]
    for k in ['episodes','window_size','k_norm','k_anom','m_query','temperature','lr','num_layers','param_dim','loss_type','margin_mode','margin_scale','seed']:
        hypers.append({'Hyperparameter':k,'Đã chạy baseline100':actual.get('--'+k,'NOT_RECORDED'),'Mặc định config.py':config.get(k,'CLI default: apcl' if k=='loss_type' else 'NOT_DECLARED'),'Nguồn':R+'baseline100_seed123/training_audit.json; '+M+'config.py'})
    hypers.extend([{'Hyperparameter':'optimizer','Đã chạy baseline100':'Adam; weight_decay=0','Mặc định config.py':'meta_train.py','Nguồn':M+'meta_train.py:377'},{'Hyperparameter':'gradient clipping','Đã chạy baseline100':'max_norm=0.5','Mặc định config.py':'meta_train.py','Nguồn':M+'meta_train.py:417'}])
    table(6,'training_hyperparameters','Hyperparameter huấn luyện đã lưu',hypers,3,sources=[R+'baseline100_seed123/training_audit.json',M+'meta_train.py'])
    comparison=[('Encoder/checkpoint','Giống nhau','Giống nhau'),('Normal centroid','Một normalized mean','Giữ nguyên một normalized mean'),('Anomaly centroid','Một normalized mean toàn Anomaly','≤4 và >4 event; tối đa hai normalized mean'),('Fallback','Không chia nhóm','Nếu một nhóm <2 mẫu: dùng một Anomaly centroid'),('Scoring','cos(z,cA) − cos(z,cN)','max_j cos(z,cAj) − cos(z,cN)'),('Dùng query length','Không','Không route query theo length'),('Ngưỡng','0, anomaly nếu score>0','0, anomaly nếu score>0'),('Cosine/query','2','Tối đa 3'),('Bộ centroid float32 768D','6 KiB','9 KiB nếu hai Anomaly centroid')]
    table(7,'single_vs_lamp','So sánh Single-Prototype và LA-MP',[{'Đặc tính':a,'Single-Prototype':b,'LA-MP':c,'Nguồn':R+'pre_final_audit.py'} for a,b,c in comparison],4,sources=[R+'pre_final_audit.py',T+'app/prototypes.py'])
    means=rows('report_assets/evidence/final_mean_sd.csv');results=[]
    for m in ['single','length_two']:
        for metric in ['binary_precision','binary_recall','binary_f1','macro_f1','roc_auc','average_precision','fpr']:
            row=next(r for r in means if r['method']==m and r['metric']==metric)
            results.append({'Phương pháp':m,'Metric':metric,'Mean ± SD (ddof=1)':f"{float(row['mean']):.6f} ± {float(row['std_ddof1']):.6f}",'n seed':20,'Nguồn':RUNSOURCE})
    table(8,'experiment_results','Kết quả thực nghiệm HDFS final: Mean ± SD',results,8,notes='Tính lại từ 8.000 predictions đã lưu, 40 run, cùng 200 query; không chạy inference. Final lấy recovery; initial final lỗi serialization. FPR là tỷ lệ 0–1.',sources=[RUNSOURCE,R+'final_recovery_seed123/final_summary.json'])
    cm=[]
    for m in ['single','length_two']:
        cm.append({'Phương pháp':m,**{k.upper():f"{float(next(r['mean'] for r in means if r['method']==m and r['metric']==k)):.2f}" for k in ['tn','fp','fn','tp']},'Nguồn':RUNSOURCE})
    table(9,'confusion_matrices','Confusion Matrix trung bình mỗi seed',cm,8,notes='Các ô là trung bình count, có thể không nguyên; mỗi seed 100 Normal/100 Anomaly.',sources=[RUNSOURCE])
    length=rows('report_assets/evidence/final_length_metrics.csv')
    table(10,'length_results','Kết quả theo độ dài session',[{'Phương pháp':r['method'],'Length bin':r['length_bin'],'Metric':r['metric'],'n query / seed':r['n_unique_queries'],'Mean ± SD':f"{float(r['mean']):.6f} ± {float(r['std_ddof1']):.6f}" if r['mean'] not in {'','None'} else 'NOT_AVAILABLE (mẫu số 0)','Nguồn':r['source']} for r in length],8,notes='Phân tích hậu kiểm; không điều chỉnh protocol bằng final. Nhóm không có mẫu của lớp không có metric.',sources=[RUNSOURCE])
    runs=rows(R+'final_recovery_seed123/final_runs.csv')
    table(11,'seed_results','Kết quả theo từng random seed',[{'Seed':r['seed'],'Phương pháp':r['method'],'Binary F1':f"{float(r['binary_f1']):.6f}",'ROC-AUC':f"{float(r['roc_auc']):.6f}",'FPR':f"{float(r['fpr']):.4f}",'Nguồn':R+'final_recovery_seed123/final_runs.csv'} for r in runs],8,notes='Cùng support hash/query hash theo từng cặp seed đã đối chiếu. Không chọn seed tốt nhất.',sources=[R+'final_recovery_seed123/final_runs.csv'])
    services=[('user-service','8011','CRUD users; PostgreSQL users',T+'services/user/main.py'),('product-service','8012','CRUD products; PostgreSQL products',T+'services/product/main.py'),('order-service','8013','CRUD orders; lookup dependency + retries',T+'services/order/main.py'),('detection-service','8014','Rule/Hybrid API; MeCoLog gate',T+'app/detection_api.py'),('context-service','8015','Context trace single/cross',T+'app/context_api.py'),('llm-service','8016','Scenario trace analysis; provider adapters',T+'app/llm_api.py'),('incident-adapter/dashboard','8017','Scenario trigger, dashboard legacy/projection',T+'app/incident_workflow.py'),('incident-management','18017','Managed Incident REST + handoff',T+'app/incident_api.py'),('monitoring-worker','Không có HTTP public','Polling/scheduling/checkpoint',T+'app/monitoring_worker.py'),('context-integration','Không có HTTP public','Detection → durable Context Package',T+'app/context_integration.py'),('workflow-dispatcher','Không có HTTP public','Durable queue → n8n',T+'app/workflow_dispatcher.py'),('gemini-analysis','Internal 8000','Package-bound real Gemini adapter',T+'services/gemini-analysis/Dockerfile'),('n8n','5678','Workflow orchestration',T+'compose.n8n.yaml'),('Elasticsearch / Kibana','9200 / 5601','Log index / dashboard',T+'compose.logging.yaml'),('Filebeat','Không có HTTP public','Ship application JSONL',T+'logging/filebeat.yml')]
    table(12,'microservices','Danh sách dịch vụ và process',[{'Dịch vụ/process':a,'Cổng host/mạng':b,'Chức năng':c,'Nguồn':d} for a,b,c,d in services],5,notes='Cổng phụ thuộc compose overlay. Bảng phân biệt app service, worker và hạ tầng; không gọi mọi container là nghiệp vụ.',sources=[T+'compose.yaml',T+'compose.pipeline-gemini.yaml'])
    api=[]
    for r in read('report_assets/evidence/api_routes.json'):
        bases=[('user','users','8011'),('product','products','8012'),('order','orders','8013')] if r['path']==T+'app/api.py' else [('',None,None)]
        for svc,resource,port in bases:
            route=r['route']
            if resource:
                route=('/'+resource+'/{key}' if r['function'] in {'get_record','replace','delete'} else '/'+resource) if 'resource' in route else route
            exposure='Declared route; source verified'
            if route in {'/detect/session','/detect/trace'}:exposure='Gate: 503 NOT_READY_FOR_SCORING nếu chưa ready'
            api.append({'Service':svc or Path(r['path']).stem,'Method':r['method'],'Endpoint':route,'Hàm':r['function'],'Phạm vi':exposure,'Nguồn':f"{r['path']}:{r['line']}"})
    api.extend([{'Service':'gemini-analysis','Method':verb,'Endpoint':url,'Hàm':'create_gemini_app → mock_analysis_api.create_app','Phạm vi':'Real analyze callable injected; route factory reused','Nguồn':ref(T+'app/gemini_package_api.py','create_gemini_app')} for verb,url in [('GET','/health'),('POST','/analyze/package')]])
    for p in (ROOT/T/'workflows').glob('*.json'):
        w=json.loads(p.read_text());
        for node in w.get('nodes',[]):
            if node['type'].endswith('.webhook'):
                a=node.get('parameters',{});api.append({'Service':'n8n '+p.stem,'Method':a.get('httpMethod','GET'),'Endpoint':'/webhook/'+a.get('path',''),'Hàm':node['name'],'Phạm vi':'Source active=false; Published live có receipt riêng','Nguồn':p.relative_to(ROOT).as_posix()})
    table(13,'api_endpoints','Danh sách API và webhook',api,6,notes='Endpoint FastAPI /docs và /openapi.json là tự động; không đếm trong danh sách decorator. Tất cả route ở đây được trích AST và mở rộng factory CRUD.',sources=[T+'app/api.py',T+'app/detection_api.py',T+'app/incident_api.py',T+'workflows/detection-gemini-incident.json'])
    schema=sql_tables();table(14,'database_schema','Danh sách database và bảng SQL',schema,5,notes='Schema từ CREATE TABLE trong source; chưa introspect DB live. Cùng tên records dùng ở 3 PostgreSQL database. Payload JSONB không phải các cột SQL name/email/price. SQL trích xuất chỉ để đọc, chứa trigger placeholders.',sources=[T+'app/storage.py',T+'app/monitoring_store.py',T+'app/context_integration_store.py',T+'app/workflow_store.py',T+'app/incident_store.py'])
    rules=[('R01','HTTP_SERVER_ERROR','request_completed và status≥500'),('R02','REQUEST_TIMEOUT','dependency_attempt_failed/exhausted; error_type=dependency_timeout'),('R03','DATABASE_FAILURE','message=database_connection_failed'),('R04','PROCESSING_FAILURE','order_processing_failed hoặc request_failed + internal_error'),('R05','DEPENDENCY_UNAVAILABLE','dependency_exhausted + dependency_unavailable + dependency thuộc allowlist'),('R06','RETRY_EXHAUSTED','message=dependency_exhausted'),('R07','CASCADE_FAILURE','Chuỗi downstream 502/503 GET endpoint → attempt failed → exhausted → Order POST /orders 502; ràng buộc thời gian/request'),('R08','ERROR_EVENT','ERROR/CRITICAL chưa thuộc evidence của rule cụ thể')]
    table(15,'detection_rules','Danh sách Detection Rule',[{'Rule':a,'Loại':b,'Điều kiện thực tế':c,'Nguồn':ref(T+'app/rule_detection.py','cascade_evidence' if a=='R07' else 'detect' if a=='R08' else 'event_rules')} for a,b,c in rules],6,notes='R07 không chạy khi truncated/invalid/conflicting. Rule có bằng chứng và severity; không xác nhận causal ground truth.',sources=[T+'app/rule_detection.py'])
    modes=[('RULE_BASED','Không kiểm model','Rule Engine','fallback_used=false'),('AUTO','Domain/model/config/input đạt','Model scoring','Quyết định normal của model vẫn được giữ'),('AUTO','Gate thiếu / input incompatible / model lỗi','Rule Engine cùng snapshot','Live: DOMAIN_NOT_VALIDATED'),('MECOLOG_ONLY','Gate chưa đạt','503 trước khi fetch log','NOT_READY_FOR_SCORING'),('MECOLOG_ONLY','Input/model lỗi','422 / 503 / 504 tùy loại','Không fallback')]
    table(16,'hybrid_modes','Các chế độ Hybrid Detection',[{'Mode':a,'Điều kiện':b,'Hành vi':c,'Ghi chú':d,'Nguồn':T+'app/hybrid_detection.py'} for a,b,c,d in modes],6,sources=[T+'app/hybrid_detection.py'])
    states=[('Lifecycle','OPEN','→ INVESTIGATING hoặc RESOLVED'),('Lifecycle','INVESTIGATING','→ RESOLVED'),('Lifecycle','RESOLVED','→ CLOSED hoặc OPEN'),('Lifecycle','CLOSED','Terminal')]+[('Analysis',s,'Trạng thái phân tích độc lập lifecycle') for s in ['PENDING','ANALYZING','ANALYZED','NEEDS_REVIEW','ANALYSIS_FAILED','INSUFFICIENT_EVIDENCE','OUTCOME_UNKNOWN']]
    table(17,'incident_states','Trạng thái và chuyển trạng thái Incident',[{'Trục trạng thái':a,'Giá trị':b,'Chuyển/ý nghĩa':c,'Nguồn':T+'app/incident_models.py'} for a,b,c in states],6,notes='PATCH cần reason và expected_version. ANALYZED không tự resolve; workflow COMPLETED không thay lifecycle.',sources=[T+'app/incident_models.py',T+'app/incident_api.py'])
    llmconfig=[('Provider adapters','mock / openai / gemini',T+'app/llm_provider.py'),('Gemini model','gemini-3.1-flash-lite',T+'app/llm_provider.py'),('Prompt/config hiện tại','rca-evidence-v4 / rca-v1',T+'app/llm_analysis.py'),('Output schema','ModelAnalysis strict; unknown fields forbidden',T+'app/llm_analysis.py'),('Single/Cross development','1200 output tokens; timeout60; 20 slots/25 attempts/5 retries',T+'docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md'),('Package adapter pipeline','2400 output tokens; timeout 40000 ms; input budget 16000 bytes',T+'app/gemini_package_api.py; '+T+'app/workflow_gemini.py'),('Generation config','candidate_count=1; thinking MINIMAL; auto function calling disabled',T+'app/llm_provider.py'),('Temperature','NOT_EXPLICITLY_SET trong provider code',T+'app/llm_provider.py'),('Estimated cost','None; NOT_AVAILABLE',T+'app/llm_analysis.py'),('OpenAI live','NOT_TESTED_LIVE; SDK fixture có tài liệu',T+'docs/LLM_VERIFICATION.md')]
    table(18,'llm_configuration','Cấu hình LLM theo từng nhánh',[{'Hạng mục':a,'Cấu hình':b,'Nguồn':c} for a,b,c in llmconfig],6,sources=[T+'app/llm_provider.py',T+'app/gemini_package_api.py',T+'docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md'])
    tree=ast.parse(source_text(T+'app/llm_analysis.py'));structure=[]
    for node in tree.body:
        if isinstance(node,ast.ClassDef) and node.name in {'Observation','Claim','Evidence','ModelAnalysis','IncidentAnalysis'}:
            for n in node.body:
                if isinstance(n,ast.AnnAssign):structure.append({'Cấu trúc':node.name,'Trường':ast.unparse(n.target),'Kiểu':ast.unparse(n.annotation),'Nguồn':f'{T}app/llm_analysis.py:{n.lineno}'})
    table(19,'prompt_output_schema','Cấu trúc prompt và Output Schema',structure,6,notes='Prompt: chỉ evidence, log không tin cậy, facts/hypotheses tách biệt, event IDs bắt buộc, abstention được phép. Xem algorithms/15_llm_analysis.md để đọc prompt chính xác.',sources=[T+'app/llm_analysis.py'])
    truth=read(E+'ground_truth.json');scenario_rows=[]
    for sc in ['normal','timeout','unavailable','database','processing','retry','cascade']:
        g=[r for r in truth if r.get('scenario_id')==sc]
        ex=g[0] if g else {}
        scenario_rows.append({'Scenario':sc,'Kỳ vọng HTTP':ex.get('expected_behavior',{}).get('status','Xem run_scenario.py'),'Cơ chế':ex.get('root_cause_type','none nếu normal'),'Root service (lab)':ex.get('root_cause_service'),'Trạng thái':'LIVE_SAVED scenario; không tương đương RCA độc lập','Nguồn':E+'ground_truth.json; '+T+'experiments/run_scenario.py'})
    table(20,'benchmark_scenarios','Danh sách Benchmark Scenario',scenario_rows,7,notes='Normal/Processing/Database/Timeout/Cascade có thêm campaign pipeline live; Unavailable/Retry có scenario/collection evidence, không tự nhận có full pipeline live.',sources=[E+'ground_truth.json',T+'experiments/run_scenario.py'])
    struct=[('HDFS NPZ','x, y, p_key, p_type, p_val, p_num; metadata vocab',M+'preprocess/npz_io.py'),('HDFS predictions','seed, method, block_id, length, label, score, prediction',RUNSOURCE),('LLM observation snapshot','trace_id, mode, events, timeline, dependencies, completeness_status',T+'app/incident_context.py'),('LLM evaluation manifest','case_id, cutoff, pairing, snapshots.path/sha256',E+'benchmark_7a8r_v4_development_20_timeout_retry/evaluation_manifest.json'),('Reference labels','candidate mechanism/service/handling/group, event IDs, source, status',E+'benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json'),('LLM output','case_id, mode, attempt, source_snapshot, parsed_output, usage, latency',LLMSOURCE),('Pipeline results','cases, detections, jobs, revisions, evidence, resources, mechanisms',E+'pipeline_evaluation_001/results.json')]
    table(21,'benchmark_dataset_structure','Cấu trúc dữ liệu Benchmark',[{'Artifact':a,'Cấu trúc':b,'Nguồn':c} for a,b,c in struct],7,sources=[M+'preprocess/npz_io.py',T+'app/incident_context.py',LLMSOURCE,E+'pipeline_evaluation_001/results.json'])
    labels=[('BGL','Có alert line trong window → Anomaly; dấu - là Normal','LABEL_DERIVED_DATASET',M+'preprocess/datasets.py'),('HDFS','CSV BlockId/Label từ archive; sampling và split có lineage','DATASET_LABEL_SAVED',M+'preprocess/datasets.py'),('Microservices scenario','Runner/injection config + observed HTTP + trace; join sidecar ngoài feature','LAB_DERIVED',T+'experiments/run_scenario.py'),('LLM exploratory reference','Dossier + activation + receipt + snapshot; candidate label từ fault/runtime','DERIVED_UNVERIFIED',E+'benchmark_7a8r_v4_development_20_timeout_retry/reference_labels.json'),('Formal ground truth','Independent review/group verification/eligibility chưa hoàn tất','BLOCKED_PROTOCOL_MISMATCH',E+'benchmark_7a8/benchmark_lock_readiness.json')]
    table(22,'ground_truth_labeling','Phương pháp gán nhãn Ground Truth',[{'Phạm vi':a,'Phương pháp':b,'Trạng thái':c,'Nguồn':d} for a,b,c,d in labels],7,sources=[M+'preprocess/datasets.py',T+'docs/GROUND_TRUTH_PROTOCOL.md',T+'docs/BENCHMARK_7A8R_REFERENCE_LABELS.md'])
    scoring=read(E+'benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json')
    metrics_rows=[{'Nhóm':'A','Chỉ số':k,'Định nghĩa/mẫu số':'Saved per-seed metrics từ y/pred/score; query 100 Normal+100 Anomaly','Trạng thái':'AVAILABLE; recomputed','Nguồn':R+'real_smoke_cpu/support_stability.py'} for k in ['Precision','Recall','Binary F1','Macro F1','ROC-AUC','AP','FPR']]
    for k,v in scoring['secondary'].items():metrics_rows.append({'Nhóm':'B','Chỉ số':k,'Định nghĩa/mẫu số':v,'Trạng thái':'Protocol có; quality scoring NOT_AVAILABLE' if 'accuracy' in k or k in {'evidence_support_rate','unsupported_claim_rate','normal_false_attribution_rate'} else 'Coverage tùy artifact','Nguồn':E+'benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json'})
    metrics_rows.extend([{'Nhóm':'C','Chỉ số':k,'Định nghĩa/mẫu số':v,'Trạng thái':'LIVE_SAVED sample nhỏ','Nguồn':E+'pipeline_evaluation_001/summary.json'} for k,v in [('Detection match','5 business trace so kỳ vọng lab'),('Latency','Order completion → persisted detection/incident/report; clocks chưa hiệu chuẩn'),('Idempotency','Generation count trước/sau replay và restart'),('Resource','Max sampled MiB/CPU từ 6 snapshot, không phải continuous peak')]])
    # Correct the source path for metrics in the original research directory.
    for rr in metrics_rows:
        if rr['Nhóm']=='A':rr['Nguồn']=R+'support_stability.py'
    table(23,'benchmark_metrics','Các chỉ số đánh giá Benchmark',metrics_rows,7,notes='Primary B: paired exact RCA trên fault pair hai output valid ANALYZED và reference resolved. Sensitivity: exact /8 planned faults; null nếu mẫu số scorable bằng 0.',sources=[R+'support_stability.py',E+'benchmark_7a8r_v4_development_20_timeout_retry/scoring_protocol.json',E+'pipeline_evaluation_001/summary.json'])
    llm=rows('report_assets/evidence/llm_development_summary.csv')
    llmrows=[]
    for row in llm:
        llmrows.append({'Mode':row['mode'],'Valid / n':row['valid_outputs']+'/'+row['n'],'ANALYZED / insufficient':row['analyzed']+' / '+row['insufficient'],'Latency median ms':row['median_final_attempt_ms'],'Input / output token':row['input_tokens']+' / '+row['output_tokens'],'RCA / ESR / UCR':'NOT_AVAILABLE; independent review missing','Nguồn':LLMSOURCE})
    table(24,'llm_evaluation_results','Kết quả LLM development đã lưu',llmrows,8,notes='20 outputs hợp lệ ≠20 RCA đúng. Latency/usage chỉ attempt cuối. Không trộn mock. Cost NOT_AVAILABLE. Scoring formal chưa có.',sources=[LLMSOURCE,T+'docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md'])
    testrows=[('Giai đoạn 1','14 PASS','Unit/API + PostgreSQL/W3C/scenarios','LIVE_INTEGRATION_REPORTED',T+'docs/VERIFICATION.md'),('LLM mock giai đoạn 5','40 PASS','LLM mock + regression','MOCK + LOCAL HTTP',T+'docs/LLM_VERIFICATION.md'),('Micro compatibility','26 PASS','Pilot + schema + PostgreSQL regression','LIVE_COLLECTED; MODEL_FORWARD=false',T+'docs/SCORING_READINESS.md'),('Hybrid 9.2','25 unit +10 API +62 regression PASS; 10 PG SKIP','Model-ready là dependency-injected test double','OFFLINE/MOCK',T+'docs/STAGE_9_2_HYBRID_DETECTION_ROUTER.md'),('Incident 9.6','284 PASS;10 SKIP','15 unit/API +11 pipeline +258 regression','OFFLINE/MOCK',T+'docs/STAGE_9_6_INCIDENT_MANAGEMENT.md'),('Stage 9.7','303 PASS;10 SKIP','284 regression +19 preflight','OFFLINE; live campaign preparation',T+'docs/STAGE_9_7_READINESS.md'),('Pipeline regression latest','247 PASS','Selected affected modules; skip NOT_REPORTED','DOCUMENTED_SAVED',T+'docs/AUTOMATIC_PIPELINE_EVALUATION.md'),('7A.7 baseline full regression','130 PASS/1 FAIL','Processing fixture INTERMITTENT_UNRESOLVED','HISTORICAL_FAILURE_RETAINED',E+'benchmark_7a8/benchmark_lock_readiness.json')]
    table(25,'module_test_results','Kết quả kiểm thử theo module/campaign',[{'Module/campaign':a,'Kết quả báo cáo':b,'Phạm vi':c,'Loại':d,'Nguồn':e} for a,b,c,d,e in testrows],8,notes='Không chạy pytest trong nhiệm vụ này. Test source inventory riêng không phải kết quả thực thi; các suite chồng lấn nên không cộng.',sources=[r[-1] for r in testrows])
    pipeline=read(E+'pipeline_evaluation_001/summary.json')
    table(26,'end_to_end_results','Kết quả End-to-End live local',[{'Scenario':r['scenario'],'HTTP':r['http_status'],'Detection match':r['detection_matches'],'Incident / Valid report':str(r['incident_count'])+' / '+str(r['analysis_valid']),'RCA status':r.get('analysis_status','NOT_CALLED_NORMAL'),'Order completion → report s':f"{r['completion_to_report_ms']/1000:.3f}" if 'completion_to_report_ms' in r else 'N/A','Nguồn':E+'pipeline_evaluation_001/summary.json'} for r in pipeline['cases']],8,notes='Đợt riêng LOCAL_AUTOMATIC_PIPELINE_EVALUATION: Normal0generation;4fault4reports;service-reference match2/4 chưa chấm độc lập. Replay/restart giữ4 generation. Full Stage9.7 campaign NOT_TESTED_LIVE.',sources=[E+'pipeline_evaluation_001/summary.json',E+'pipeline_evaluation_001/results.json'])
    table(27,'implementation_status','Tổng hợp trạng thái triển khai',[{'Thành phần':a,'Nguồn đóng góp':b,'Triển khai':c,'Offline/mock':d,'Live/xác minh':e,'Nguồn':f} for a,b,c,d,e,f in STATUS],9,notes='LIVE_SAVED là bằng chứng quá khứ trong workspace; không xác nhận hệ thống đang chạy ở thời điểm tạo tài nguyên.',sources=[T+'docs/PROJECT_PROGRESS.md',T+'app/hybrid_detection.py',E+'pipeline_evaluation_001/summary.json'])
    contrib=[('Kế thừa','Drain, Semantic/Parameter Embedding, GKI, RoPE, Transformer, Meta-learning, APCL, Single-Prototype','Không nhận là thuật toán do nhóm tạo mới',M+'model.py; '+M+'losses.py; '+T+'docs/MECOLOG_HANDOFF.md'),('Cải tiến','Length-Aware Multi-Prototype','Chia Anomaly support theo length; max cosine; fallback; giữ encoder/threshold',R+'pre_final_audit.py'),('Xây dựng tái lập/thực nghiệm','Preprocess adapters, development protocol, support-seed studies, locked final recovery reporting','Không gộp phần wrapper tái lập với MeCoLog paper gốc',M+'preprocess/; '+R+'thesis_results/'),('Xây dựng mới','Microservices + JSON telemetry + ELK + tracing','Đóng góp hệ thống/lab',T+'app/api.py; '+T+'logging/'),('Xây dựng mới','Rules, Hybrid routing, Monitoring, Context integration','Phát hiện live hiện dùng rule fallback',T+'app/rule_detection.py; '+T+'app/monitoring_worker.py'),('Xây dựng mới','LLM Evidence Validation, n8n orchestration, Incident/Dashboard','Đóng góp tích hợp; semantic/causal quality còn cần review',T+'app/llm_analysis.py; '+T+'app/incident_store.py'),('Xây dựng mới','Benchmark A/B/C, freeze, labels/scoring protocol, runtime evidence','Exploratory frozen ≠ formal independently labeled benchmark',T+'experiments/; '+T+'docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md')]
    table(28,'contributions','Phần kế thừa, cải tiến và xây dựng mới',[{'Phân loại':a,'Thành phần':b,'Ranh giới đóng góp':c,'Nguồn':d} for a,b,c,d in contrib],1,notes='Phân loại dựa tài liệu handoff và fingerprint 9 nguồn gốc; chưa đối chiếu authorship lịch sử upstream đầy đủ. Không suy tác giả từ tên thư mục.',sources=[T+'docs/MECOLOG_HANDOFF.md',R+'thesis_results/METHODOLOGY.md'])
    table(29,'system_limitations','Hạn chế kỹ thuật và tính hợp lệ',[{'Mã':a,'Phạm vi':b,'Hạn chế':c,'Nguồn':d} for a,b,c,d in LIMITATIONS],9,sources=[r[-1] for r in LIMITATIONS])
    dump('evidence/tables_catalog.json',TABLES)
    put('SYSTEM_STATUS_MATRIX.md','# Ma trận trạng thái hệ thống\n\n'+mdtable([{'Thành phần':a,'Đóng góp':b,'Triển khai':c,'Offline/mock':d,'Live/xác minh':e,'Nguồn':f} for a,b,c,d,e,f in STATUS])+'\nCác mốc lịch sử khác nhau; không dùng tài liệu Stage cũ để phủ nhận artifact live mới hơn, cũng không dùng campaign mới thay kết quả campaign cũ.\n')
    put('CONTRIBUTION_MATRIX.md','# Ma trận đóng góp\n\n'+mdtable([{'Loại':a,'Thành phần':b,'Ranh giới':c,'Nguồn':d} for a,b,c,d in contrib]))
    print('Created',len(TABLES),'tables; API rows',len(api),'SQL tables',len(schema))

RUNSOURCE=R+'final_recovery_seed123/final_predictions.csv'
LLMSOURCE=E+'benchmark_7a8r_v4_development_timeout_retry_run_001/results/*.json'
if __name__=='__main__':build()
