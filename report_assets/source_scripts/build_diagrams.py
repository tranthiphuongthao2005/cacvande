"""Academic diagrams rendered locally with Python, Pillow and ReportLab; no services."""
from common import *

def flow(num,slug,title,chapter,layers,edges,sources,note='',label=None):
    stem=f'{num:02d}_{slug}'
    specs=[];pos={};y=125;gap=54;bh=100
    for layer in layers:
        n=len(layer);bw=(900-(n-1)*26)/n
        for j,entry in enumerate(layer):
            ident,txt,*col=entry;x=50+j*(bw+26)
            specs.append({'id':ident,'text':txt,'x':x,'y':y,'width':bw,'height':bh,'color':col[0] if col else 0})
            pos[ident]=(x,y,bw,bh)
        y+=bh+gap
    height=y+40+(50 if note else 0)
    d=Drawing(height=height)
    d.text(50,43,f'D{num:02d}  |  '+title,26,bold=True)
    d.text(50,79,'Kiến trúc / quy trình theo mã nguồn đã lưu',18,color='#526574')
    mmd=['flowchart TB']
    for node in specs:
        mmd.append(f'  {node["id"]}["{node["text"].replace(chr(10),"<br/>")}"]')
    for edge in edges:
        a,b,*txt=edge;txt=txt[0] if txt else '';ax,ay,aw,ah=pos[a];bx,by,bw,bh2=pos[b]
        if by>ay:
            x1,y1=ax+aw/2,ay+ah;x2,y2=bx+bw/2,by
            if abs(x1-x2)<1:d.arrow(x1,y1+2,x2,y2-3)
            elif by-ay<160:
                mid=(y1+y2)/2;d.line(x1,y1,x1,mid);d.line(x1,mid,x2,mid);d.arrow(x2,mid,x2,y2-3)
            else:
                # Route long-range connectors in the page margin, outside node boxes.
                side=25 if x1<500 else 975;mid=y1+20
                d.line(x1,y1,x1,mid);d.line(x1,mid,side,mid);d.line(side,mid,side,y2-17);d.line(side,y2-17,x2,y2-17);d.arrow(x2,y2-17,x2,y2-3)
            if txt:
                yy=(y1+y2)/2-6; xx=(x1+x2)/2
                d.rect(xx-105,yy-18,210,27,'white','white',.1)
                d.text(xx,yy+3,txt,17,anchor='middle')
        elif by==ay:
            if bx>ax:d.arrow(ax+aw,ay+ah/2,bx-3,by+bh2/2)
            else:d.arrow(ax,ay+ah/2,bx+bw+3,by+bh2/2)
        else:
            d.line(ax+aw/2,ay,ax+aw/2,ay-20);d.line(ax+aw/2,ay-20,975,ay-20);d.line(975,ay-20,975,by-20);d.line(975,by-20,bx+bw/2,by-20);d.arrow(bx+bw/2,by-20,bx+bw/2,by)
        mmd.append(f'  {a} -->'+(f'|"{txt}"|' if txt else '')+f' {b}')
    for node in specs:d.box(node['x'],node['y'],node['width'],node['height'],node['text'],node['color'],size=20)
    if note:d.multiline(50,height-60,note,900,size=17,color='#526574')
    d.save('diagrams/'+stem)
    put('diagrams/'+stem+'.mmd','\n'.join(mmd)+'\n')
    dump('diagrams/'+stem+'.json',{'title':title,'chapter':chapter,'nodes':specs,'edges':edges,'note':note,'sources':sources})
    register_figure('diagrams',stem,title,chapter,sources,title+'. '+note,'Sơ đồ mô tả các nhánh có mã triển khai. Màu xanh lam: phần kế thừa; xanh ngọc: cải tiến; vàng: thành phần mở rộng. Tên gọi MeCoLog gốc là baseline kế thừa trong workspace, chưa phải đối chiếu toàn bộ bản phát hành của tác giả.',label,status='SOURCE_VERIFIED; LIVE_SCOPE_DEPENDS_ON_MODULE')

def seq(num,slug,title,chapter,participants,messages,sources,note):
    stem=f'{num:02d}_{slug}';h=230+len(messages)*75
    d=Drawing(height=h);d.text(40,43,f'D{num:02d}  |  '+title,26,bold=True)
    xs=[65+i*870/(len(participants)-1) for i in range(len(participants))]
    mmd=['sequenceDiagram']
    for i,(key,name) in enumerate(participants):
        d.line(xs[i],145,xs[i],h-85,'#90A1AE',1.2,True);d.box(xs[i]-60,80,120,65,name,2,18)
        mmd.append(f'  participant {key} as {name.replace(chr(10)," ")}')
    keys={k:i for i,(k,_) in enumerate(participants)}
    for j,(a,b,txt) in enumerate(messages):
        y=198+j*75;x1=xs[keys[a]];x2=xs[keys[b]]
        lines=d.wrap(f'{j+1}. {txt}',max(abs(x2-x1)-10,260),17)
        textwidth=max(abs(x2-x1)-10,260)
        textcenter=max(30+textwidth/2,min(970-textwidth/2,(x1+x2)/2))
        for k,line in enumerate(lines):d.text(textcenter,y-22-(len(lines)-1-k)*21,line,17,anchor='middle')
        if a==b:
            d.line(x1,y,x1+35,y);d.line(x1+35,y,x1+35,y+17);d.arrow(x1+35,y+17,x1,y+17)
        else:d.arrow(x1,y,x2,y)
        mmd.append(f'  {a}->>{b}: {txt}')
    d.multiline(40,h-50,note,920,17,color='#526574');d.save('diagrams/'+stem)
    put('diagrams/'+stem+'.mmd','\n'.join(mmd)+'\n')
    dump('diagrams/'+stem+'.json',{'participants':participants,'messages':messages,'note':note})
    register_figure('diagrams',stem,title,chapter,sources,title+'. '+note,'Thứ tự thể hiện các ranh giới dịch vụ và nguồn bằng chứng; đây là sơ đồ dựng từ mã và artifact, không phải ảnh chụp một phiên chạy mới.')

def erd(num,slug,title,groups,sources,relations=[]):
    stem=f'{num:02d}_{slug}';nrows=(len(groups)+1)//2;h=130+nrows*285+85
    d=Drawing(height=h);d.text(40,45,f'D{num:02d}  |  '+title,25,bold=True);mmd=['erDiagram']
    positions={}
    for i,(name,fields) in enumerate(groups):
        x=40+(i%2)*490;y=100+(i//2)*285
        positions[name]=(x,y,450,250)
        d.rect(x,y,450,250,PALE[i%3],COLORS[i%3],1.7,7)
        d.text(x+18,y+34,name,21,bold=True);d.line(x,y+50,x+450,y+50,COLORS[i%3])
        for j,l in enumerate(fields):d.text(x+18,y+80+27*j,l,18)
        ent=re.sub('[^A-Za-z0-9_]','_',name)
        mmd.append(f'  {ent} {{')
        for f in fields:
            f=re.sub('[^A-Za-z0-9_ ]','_',f);parts=f.split();mmd.append('    text '+('_'.join(parts) or 'field'))
        mmd.append('  }')
    d.multiline(40,h-55,'PK: khóa chính; FK: khóa ngoại SQL. Quan hệ logic liên store không phải FK. Xem schema_complete.sql.',920,17)
    for a,b,relation in relations:
        mmd.append(f'  {a} ||--o{{ {b} : "{relation}"')
        if a in positions and b in positions:
            ax,ay,aw,ah=positions[a];bx,by,bw,bh=positions[b]
            if ay==by:d.arrow(ax+aw,ay+ah/2,bx-3,by+bh/2,COLORS[0],2)
            elif by>ay and ax==bx:d.arrow(ax+aw/2,ay+ah,bx+bw/2,by-3,COLORS[0],2)
            elif by>ay:
                side=20 if ax<bx else 980
                startx=ax if side==20 else ax+aw
                d.line(startx,ay+ah-20,side,ay+ah-20,COLORS[0],2);d.line(side,ay+ah-20,side,by-16,COLORS[0],2);d.line(side,by-16,bx+bw/2,by-16,COLORS[0],2);d.arrow(bx+bw/2,by-16,bx+bw/2,by-3,COLORS[0],2)
    d.save('diagrams/'+stem);put('diagrams/'+stem+'.mmd','\n'.join(mmd)+'\n');dump('diagrams/'+stem+'.json',{'groups':groups,'relations':relations,'sources':sources})
    register_figure('diagrams',stem,title,5,sources,title+'. Các nhóm bảng thuộc database riêng; thuộc tính chi tiết nằm trong bảng T14 và schema SQL trích xuất.','Nguồn xác nhận schema khai báo trong mã, không phải introspection database đang chạy. Không tồn tại foreign key xuyên PostgreSQL services.')

def build():
    flow(1,'mecolog_architecture','Kiến trúc baseline MeCoLog kế thừa',3,
      [[('raw','Raw log BGL / HDFS')],[('parse','Drain: template + tham số')],[('sem','Semantic Embedding\nSBERT 768D'),('par','Parameter Embedding\nkey + type + value')],[('enc','Encoder: GKI → RoPE → Transformer → CLS')],[('train','Meta-training\nAPCL + cập nhật encoder'),('test','Meta-testing\nSupport → prototypes → score')],[('out','Metric và predictions CSV / checkpoint')]],
      [('raw','parse'),('parse','sem'),('parse','par'),('sem','enc'),('par','enc'),('enc','train'),('enc','test'),('train','out'),('test','out')],
      [M+'model.py',M+'meta_train.py',M+'meta_test.py',M+'losses.py'],label='fig:mecolog-architecture')
    flow(2,'log_preprocessing','Quy trình tiền xử lý log',3,
      [[('input','Raw log + label sidecar')],[('sessions','BGL: window 20 / stride 20\nHDFS: session theo BlockId')],[('split','Tách train / test; kiểm tra overlap')],[('drain','Fit Drain trên training; transform với cây đã freeze')],[('templates','Template → SBERT 768D'),('params','Tham số → key / type / char / signed log1p')],[('arrays','Pad / truncate; NPZ x, y, p_key, p_type, p_val, p_num')],[('manifest','Manifest: lineage, vocabulary, class counts, SHA-256')]],
      [('input','sessions'),('sessions','split'),('split','drain'),('drain','templates'),('drain','params'),('templates','arrays'),('params','arrays'),('arrays','manifest')],[M+'preprocess/datasets.py',M+'preprocess/parsing.py',M+'preprocess/npz_io.py'],note='BGL window 20; HDFS window 50 trong pipeline tái lập. Nhãn không đưa vào feature encoder.')
    flow(3,'encoder','Encoder nhận biết tham số',2,
      [[('x','x: B × L × 768'),('p','p_key, p_type, p_val, p_num')],[('qkv','Q = Wq x; K₀ = Wk x; V = Wv x'),('pe','ParamEncoder\nEmbedding + CharCNN + numeric Linear')],[('gki','GKI: K = K₀ + sigmoid(Wg p) ⊙ LN(Wp p)')],[('rope','RoPE áp dụng lên Q và K theo từng head')],[('attention','Softmax(QKᵀ / √d) V → residual + LayerNorm')],[('ffn','FFN: Linear → GELU → Linear; residual + LayerNorm')],[('cls','Embedding CLS → L2 normalize cho prototype')]],
      [('x','qkv'),('p','pe'),('qkv','gki'),('pe','gki'),('gki','rope'),('rope','attention'),('attention','ffn'),('ffn','cls')],[ref(M+'model.py','ParamEncoder'),ref(M+'model.py','ParamAwareEncoderLayer'),ref(M+'model.py','encode')],note='Model.encode hiện không truyền padding mask. Zero padding vẫn tham gia attention.')
    flow(4,'meta_training','Quy trình Meta-training',3,
      [[('data','BGL training NPZ + nhãn')],[('episode','Episode: support Normal / Anomaly + query')],[('encoder','Encoder chung: support và query → embeddings')],[('proto','Chuẩn hóa; centroid Normal và Anomaly')],[('loss','APCL: margin chỉ tăng normal logit của anomaly query')],[('optim','Backprop → clip gradient → optimizer.step')],[('save','Lưu checkpoint + loss CSV + training audit')]],
      [('data','episode'),('episode','encoder'),('encoder','proto'),('proto','loss'),('loss','optim'),('optim','save')],[M+'meta_train.py',M+'dataloader.py',M+'losses.py',R+'baseline100.py'],note='Checkpoint đánh giá đã lưu: 100 episode, seed 123, APCL τ=0,07; khác mặc định config.py 2.000 episode.')
    flow(5,'meta_testing','Quy trình Meta-testing đã khóa',3,
      [[('lock','Protocol + checkpoint + feature hash đã khóa')],[('pool','Support pool 40; query pool 200 cố định / split')],[('sample','Mỗi seed 1000–1019: lấy 10 Normal + 10 Anomaly')],[('encode','Dùng cùng encoder và cùng support IDs cho hai phương pháp')],[('single','Một centroid Normal\nMột centroid Anomaly'),('multi','Một centroid Normal\nAnomaly theo ≤4 / >4')],[('score','Score = max cosine Anomaly − cosine Normal; anomaly nếu > 0')],[('metrics','CSV predictions → P/R/F1, Macro F1, AUC, AP, FPR')]],
      [('lock','pool'),('pool','sample'),('sample','encode'),('encode','single'),('encode','multi'),('single','score'),('multi','score'),('score','metrics')],[R+'pre_final_audit.py',R+'pre_final_audit_seed123/frozen_protocol.json',R+'final_recovery_seed123/final_runs.csv'],note='Sơ đồ protocol locked final khác vòng lặp tổng quát trong meta_test.py. Không chạy lại final.')
    flow(6,'single_prototype','Single-Prototype',2,
      [[('support','Support embeddings đã L2 normalize')],[('normal','Normal support → mean → L2 normalize'),('anomaly','Anomaly support → mean → L2 normalize')],[('q','Query embedding z đã chuẩn hóa')],[('s','s = cosine(z, cA) − cosine(z, cN)')],[('decision','s > 0 → Anomaly; còn lại Normal')]],
      [('support','normal'),('support','anomaly'),('normal','q'),('anomaly','q'),('q','s'),('s','decision')],[ref(R+'pre_final_audit.py','unit_mean'),ref(R+'pre_final_audit.py','score'),ref(M+'meta_test.py','prototype_scores')])
    flow(7,'length_aware_multi_prototype','Length-Aware Multi-Prototype',4,
      [[('support','Support: embedding + label + true length',1)],[('normal','Normal → centroid cN',1),('short','Anomaly: length ≤ 4',1),('long','Anomaly: length > 4',1)],[('gate','Cả hai nhóm Anomaly có ít nhất 2 mẫu?',1)],[('two','Có: centroid cA₁ và cA₂',1),('fallback','Không: một centroid từ toàn bộ Anomaly',1)],[('score','s = maxⱼ cosine(z, cAⱼ) − cosine(z, cN)',1)],[('label','Ngưỡng 0; query không được route theo độ dài',1)]],
      [('support','normal'),('support','short'),('support','long'),('short','gate'),('long','gate'),('gate','two','Có'),('gate','fallback','Không'),('two','score'),('fallback','score'),('normal','score'),('score','label')],[ref(R+'pre_final_audit.py','anomaly_partition'),ref(R+'pre_final_audit.py','score'),T+'app/prototypes.py'],note='Độ dài support quyết định phân nhóm; không thay encoder, checkpoint hoặc threshold.')
    flow(8,'prototype_comparison','So sánh hai cách dựng prototype',4,
      [[('shared','Cùng checkpoint, support IDs, query IDs và ngưỡng 0')],[('single','Single: 1 Normal + 1 Anomaly'),('multi','LA-MP: 1 Normal + tối đa 2 Anomaly',1)],[('cs','2 cosine / query'),('cm','Tối đa 3 cosine / query',1)],[('rs','Final: F1 0,6473; FPR 2,65%'),('rm','Final: F1 0,7897; FPR 34,15%',1)],[('conclusion','Đánh đổi Recall tăng và báo động giả tăng; không khẳng định vượt trội toàn diện')]],
      [('shared','single'),('shared','multi'),('single','cs'),('multi','cm'),('cs','rs'),('cm','rm'),('rs','conclusion'),('rm','conclusion')],[R+'pre_final_audit_seed123/frozen_protocol.json',R+'final_recovery_seed123/final_summary.json'],note='Trung bình 20 seed support; query 200 session dùng chung. Không phải 20 bộ dữ liệu độc lập.')
    flow(9,'lamp_flowchart','Lưu đồ thuật toán LA-MP',4,
      [[('start','Bắt đầu: support Normal / Anomaly + lengths',1)],[('normalize','L2 normalize embeddings; kiểm finite và norm',1)],[('split','Tách Anomaly theo ranh giới 4 event',1)],[('check','min(|Ashort|, |Along|) ≥ 2 ?',1)],[('yes','Dựng 2 centroid Anomaly',1),('no','Fallback: 1 centroid Anomaly',1)],[('score','Dựng centroid Normal; max cosine Anomaly − cosine Normal',1)],[('decision','s > 0: Anomaly; s ≤ 0: Normal → kết thúc',1)]],
      [('start','normalize'),('normalize','split'),('split','check'),('check','yes','Có'),('check','no','Không'),('yes','score'),('no','score'),('score','decision')],[R+'pre_final_audit.py',T+'app/prototypes.py'])
    flow(10,'before_after_extension','Kiến trúc trước và sau mở rộng',5,
      [[('before','Trước: raw log → MeCoLog offline → metrics')],[('method','Cải tiến: LA-MP trên inference đã khóa',1)],[('after','Sau: User / Product / Order → Filebeat → Elasticsearch',2)],[('router','Monitoring → Hybrid AUTO → Rule-based fallback',2)],[('analysis','Context Package → n8n → Gemini + validation',2)],[('incident','Incident Management → read projection → dashboard',2)]],
      [('before','method'),('method','after'),('after','router'),('router','analysis'),('analysis','incident')],[T+'docs/MECOLOG_HANDOFF.md',T+'app/hybrid_detection.py',T+'docs/AUTOMATIC_PIPELINE_EVALUATION.md'],note='Đây là quan hệ phát triển hệ thống, không phải pipeline online chạy LA-MP.',label='fig:extended-architecture')
    flow(11,'system_architecture','Kiến trúc tổng thể hệ thống',5,
      [[('services','User / Product / Order\nPostgreSQL riêng từng service',2)],[('log','JSONL → Filebeat → Elasticsearch → Kibana',2)],[('monitor','Monitoring Worker + SQLite checkpoint / dedup',2)],[('hybrid','Hybrid AUTO\nRule-based sẵn sàng',2),('blocked','MeCoLog scoring\nDOMAIN_NOT_VALIDATED',0)],[('context','Context API → Context Integration → package + hash',2)],[('workflow','Dispatcher → n8n → Gemini Package Adapter',2)],[('result','Evidence Validation → Workflow Result → Incident Handoff',2)],[('ui','Incident Management SQLite → dashboard read projection',2)]],
      [('services','log'),('log','monitor'),('monitor','hybrid'),('hybrid','context'),('context','workflow'),('workflow','result'),('result','ui')],[T+'compose.yaml',T+'compose.pipeline-gemini.yaml',T+'app/hybrid_detection.py',T+'app/gemini_package_api.py'],note='Nhánh MeCoLog được khai báo nhưng chưa đủ readiness; live local đã dùng AUTO fallback RULE_BASED.')
    flow(12,'microservices_architecture','Kiến trúc Microservices nghiệp vụ',5,
      [[('client','Client / Postman',2)],[('order','Order API :8013\nPOST /orders',2)],[('user','User API :8011\nGET /users/{key}',2),('product','Product API :8012\nGET /products/{key}',2)],[('udb','users PostgreSQL\nrecords(id, payload, created_at)',2),('pdb','products PostgreSQL\nrecords(id, payload, created_at)',2)],[('odb','orders PostgreSQL\nOrder ghi sau khi kiểm tra hai dependency',2)]],
      [('client','order'),('order','user'),('order','product'),('user','udb'),('product','pdb'),('order','odb')],[ref(T+'app/api.py','create_app'),T+'app/storage.py',T+'compose.yaml'],note='Kiểm tham chiếu bằng HTTP; không có distributed transaction hoặc FK xuyên service.')
    erd(13,'database_overview','ERD tổng quan các kho dữ liệu',[
      ('users.records',['PK id : uuid','payload : jsonb (name, email)','created_at : timestamptz','UNIQUE lower(payload.email)']),
      ('products.records',['PK id : uuid','payload : jsonb (name, price)','created_at : timestamptz']),
      ('orders.records',['PK id : uuid','payload : jsonb','user_id, product_id, quantity trong JSON','created_at : timestamptz']),
      ('SQLite monitoring / incident',['Monitoring: traces → observed, results','Context: context_jobs → packages','Workflow: jobs → attempts, results','Incident: managed_incidents → revisions'])
    ],[T+'app/storage.py',T+'app/monitoring_store.py',T+'app/incident_store.py'])
    flow(14,'log_collection','Quy trình thu thập log',6,
      [[('request','HTTP request → W3C Trace Context',2)],[('event','telemetry.py: event_id + UTC + service + span/request ID',2)],[('files','Ứng dụng ghi JSONL file và stderr',2)],[('beat','Filebeat filestream + ndjson + allowlist',2)],[('pipeline','Ingest pipeline thesis-app-v1; event_id → document ID',2)],[('es','Index thesis-logs-*; retention / mapping; Kibana',2)]],
      [('request','event'),('event','files'),('files','beat'),('beat','pipeline'),('pipeline','es')],[T+'app/telemetry.py',T+'logging/filebeat.yml',T+'logging/bootstrap.py'],note='Không suy ra đầy đủ trace từ số log; parent span không nằm trong index ứng dụng.')
    flow(15,'distributed_tracing','Distributed Tracing theo W3C',6,
      [[('incoming','Incoming traceparent / tracestate',2)],[('order','Order SERVER span; trace_id chung',2)],[('cu','CLIENT span cho mỗi lần GET User',2),('cp','CLIENT span cho mỗi lần GET Product',2)],[('su','User SERVER span từ header đã inject',2),('sp','Product SERVER span từ header đã inject',2)],[('out','Response x-trace-id; app log có span_id / request_id',2)],[('export','ConsoleSpanExporter → stdout; app JSONL → ELK',2)]],
      [('incoming','order'),('order','cu'),('order','cp'),('cu','su'),('cp','sp'),('su','out'),('sp','out'),('out','export')],[T+'app/api.py',T+'app/telemetry.py'],note='Không có Jaeger hoặc Tempo trong cấu hình đã kiểm kê; không vẽ backend tracing chưa tồn tại.')
    flow(16,'rule_based_detection','Rule-based Detection R01–R08',6,
      [[('snapshot','Snapshot cùng trace_id từ Elasticsearch',2)],[('normalize','Strict schema; dedup; loại event ID xung đột',2)],[('local','R01 HTTP 5xx; R02 timeout\nR03 database; R04 processing',2),('dep','R05 unavailable; R06 retry\nR07 chuỗi cascade; R08 error',2)],[('check','Có bất kỳ rule match nào?',2)],[('yes','Có: ANOMALY\nseverity + evidence IDs',2),('none','Không: diagnostics → INSUFFICIENT_DATA\nCòn lại: NO_ANOMALY_DETECTED',2)]],
      [('snapshot','normalize'),('normalize','local'),('normalize','dep'),('local','check'),('dep','check'),('check','yes','Có'),('check','none','Không')],[ref(T+'app/rule_detection.py','normalize'),ref(T+'app/rule_detection.py','event_rules'),ref(T+'app/rule_detection.py','cascade_evidence'),ref(T+'app/rule_detection.py','detect')],note='R07 chỉ xét khi snapshot không truncated/invalid/conflicting. ANOMALY không đồng nghĩa root cause đã xác minh.')
    flow(17,'hybrid_detection_router','Hybrid Detection Router',6,
      [[('request','POST /detect/hybrid: AUTO / RULE_BASED / MECOLOG_ONLY',2)],[('mode','RULE_BASED: chọn rules ngay\nAUTO / MECOLOG_ONLY: kiểm readiness',2)],[('ready','Model + domain + config + input có đủ điều kiện?',2)],[('score','Đủ: adapter model → kiểm evidence IDs',0),('fail','Chưa đủ / model lỗi\nGhi fallback reason',2)],[('auto','AUTO → Rule-based\nRULE_BASED → Rule-based',2),('only','MECOLOG_ONLY bị chặn\n503 NOT_READY_FOR_SCORING',2)],[('result','Kết quả: requested_mode, executed_mode, fallback_used, reason',2)]],
      [('request','mode'),('mode','ready'),('ready','score','Có'),('ready','fail','Không'),('score','fail','Model lỗi'),('fail','auto','AUTO'),('fail','only','ONLY'),('score','result'),('auto','result'),('only','result')],[ref(T+'app/hybrid_detection.py','route'),ref(T+'app/hybrid_detection.py','blocker'),ref(T+'app/hybrid_detection.py','score')],note='Live local: DOMAIN_NOT_VALIDATED → RULE_BASED. AUTO còn fallback khi model timeout, unavailable hoặc execution error.')
    flow(18,'automatic_log_monitoring','Automatic Log Monitoring',6,
      [[('poll','Poll ES: PIT + overlap window + checkpoint',2)],[('persist','SQLite accept_page: dedup event_id; version trace',2)],[('claim','Chờ quiet period; claim có token / lease / version',2)],[('detect','DetectionClient → Hybrid AUTO',2)],[('save','Finish chỉ khi claim hợp lệ; idempotency theo trace/version',2)],[('next','ANOMALY → detection_events / Context job\nPoll lỗi → DEGRADED; retry có giới hạn',2)]],
      [('poll','persist'),('persist','claim'),('claim','detect'),('detect','save'),('save','next')],[T+'app/monitoring_worker.py',T+'app/monitoring_store.py',T+'app/monitoring_client.py'],note='Cấu hình live đã lưu: polling 2 s, quiet 8 s, concurrency 1. Restart giữ checkpoint bền.')
    flow(19,'context_retrieval','Context Retrieval và Context Package',6,
      [[('trace','Detection event: trace_id + version + evidence IDs',2)],[('search','Context API: term trace_id; PIT + search_after',2)],[('project','Allowlist → dedup → timeline → dependency evidence',2)],[('reconcile','Context Integration: đối chiếu evidence Detection với Context',2)],[('package','Canonical JSON + SHA-256 + binding namespace/version',2)],[('gate','READY_FOR_ANALYSIS / NEEDS_MORE_EVIDENCE / NEEDS_REVIEW',2)]],
      [('trace','search'),('search','project'),('project','reconcile'),('reconcile','package'),('package','gate')],[T+'app/context_store.py',T+'app/incident_context.py',T+'app/context_integration_models.py'],note='Giới hạn Context tối đa 512 raw documents; COMPLETE cần proof tin cậy, không suy từ quiet period.')
    flow(20,'single_cross_context','Single-service và Cross-service Context',7,
      [[('same','Cùng trace và cùng snapshot cutoff',2)],[('single','Single-service\nES term service_name = order',2),('cross','Cross-service\nUser + Product + Order cùng trace',2)],[('sc','Caller symptoms / dependency target\nKhông fetch log target',2),('cc','Thêm quan sát service đích\nKhông tự suy quan hệ nhân quả',2)],[('sp','Thường UNKNOWN trong cohort đã lưu',2),('cp','PARTIAL trong cohort đã lưu',2)],[('paired','Cùng prompt/config → cặp output → review độc lập còn thiếu',2)]],
      [('same','single'),('same','cross'),('single','sc'),('cross','cc'),('sc','sp'),('cc','cp'),('sp','paired'),('cp','paired')],[T+'app/context_store.py',T+'app/incident_context.py',E+'benchmark_7a8r_v4_development_20_timeout_retry/evaluation_manifest.json'])
    flow(21,'llm_analysis','Quy trình phân tích bằng LLM',6,
      [[('context','Context đã projected + mode + trace binding',2)],[('prepare','prepare: scope, ID, thứ tự, budget và omit events',2)],[('prompt','Prompt rca-evidence-v4 + JSON schema strict',2)],[('provider','Provider: mock / OpenAI / Gemini\nLive artifacts được đọc, không gọi lại',2)],[('validate','validate_model: facts, citations, cause/service, abstention',2)],[('store','IncidentAnalysis: usage, latency, warnings → lưu kết quả',2)]],
      [('context','prepare'),('prepare','prompt'),('prompt','provider'),('provider','validate'),('validate','store')],[T+'app/llm_analysis.py',T+'app/llm_provider.py',T+'app/gemini_package_api.py'],note='Live tự động dùng Gemini 2400 output token; run Single/Cross phát triển dùng 1200 token.')
    flow(22,'evidence_validation','Evidence Validation',6,
      [[('pre','Preflight: trace, scope, ID, timestamp, completeness',2)],[('allow','Project allowlist; không chuyển message tự do / nhãn lab',2)],[('output','LLM output → ModelAnalysis schema strict',2)],[('facts','Observation phải khớp event_id, service, status/message/dependency',2)],[('claim','Claim trỏ event hợp lệ; cause service có event của chính service',2)],[('decision','Sai → từ chối lưu\nĐúng cấu trúc → FACTS_CHECKED; hypothesis chưa xác minh',2)]],
      [('pre','allow'),('allow','output'),('output','facts'),('facts','claim'),('claim','decision')],[ref(T+'app/llm_analysis.py','prepare'),ref(T+'app/llm_analysis.py','validate_model'),T+'app/workflow_gemini.py'],note='Citation hợp lệ không tự chứng minh supports_claim hay nguyên nhân. Giữ CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW.')
    flow(23,'n8n_workflow','Workflow n8n nhánh tự động',6,
      [[('queue','SQLite workflow_jobs → Dispatcher claim',2)],[('webhook','n8n Detection Webhook\n/webhook/detection-gemini-incident',2)],[('http','HTTP node → Gemini Adapter /analyze/package',2)],[('validate','Binding + generation budget → Gemini → validation',2)],[('respond','n8n Respond node → result envelope',2)],[('persist','Dispatcher kiểm binding/hash → workflow_results',2)],[('handoff','Incident Handoff qua outbox → Incident API',2)]],
      [('queue','webhook'),('webhook','http'),('http','validate'),('validate','respond'),('respond','persist'),('persist','handoff')],[T+'workflows/detection-gemini-incident.json',T+'app/workflow_dispatcher.py',T+'app/mock_analysis_api.py',T+'app/gemini_package_api.py'],note='Source workflow active=false; trạng thái Published live chỉ xác nhận trong runtime receipt và ảnh đã lưu.')
    flow(24,'incident_management','Incident Management',6,
      [[('d','Detection / Context / Workflow outbox',2)],[('handoff','Claim → xác minh lineage/hash → receipt idempotent',2)],[('store','Managed incident + revisions + timeline + read projection',2)],[('open','OPEN → INVESTIGATING → RESOLVED → CLOSED',2)],[('review','Analysis status riêng: PENDING, ANALYZED, NEEDS_REVIEW, ...',2)],[('api','API list/detail/evidence/history + dashboard',2)]],
      [('d','handoff'),('handoff','store'),('store','open'),('open','review'),('review','api')],[T+'app/incident_handoff.py',T+'app/incident_store.py',T+'app/incident_models.py',T+'app/incident_dashboard_projection.py'],note='OPEN cũng có thể → RESOLVED; RESOLVED có thể → OPEN. CLOSED terminal; update dùng expected_version.')
    seq(25,'system_sequence','Sequence toàn hệ thống',6,
      [('a','App / ELK'),('w','Worker'),('d','Detection'),('c','Context'),('n','n8n / LLM'),('i','Incident')],
      [('a','w','Poll log và ổn định trace'),('w','d','AUTO detect(trace_id)'),('d','w','RULE_BASED + evidence; fallback domain'),('w','c','Detection event → Context job'),('c','n','Package immutable → Dispatcher / webhook'),('w','i','Outbox Detection tạo incident sớm'),('n','n','Gemini + evidence validation'),('n','i','Workflow Result → Handoff'),('i','i','Revision + dashboard projection')],[T+'docs/AUTOMATIC_PIPELINE_EVALUATION.md',T+'app/incident_handoff.py'],note='Các worker bất đồng bộ dùng SQLite; không biểu diễn bằng một giao dịch xuyên hệ thống.')
    seq(26,'cascade_failure_sequence','Sequence Cascade Failure',6,
      [('c','Client'),('o','Order'),('u','User'),('p','Product'),('r','Rules / RCA')],
      [('c','o','POST /orders'),('o','u','GET User → 200'),('o','p','GET Product → 503'),('o','o','dependency_attempt_failed; retry'),('o','p','GET Product → 503'),('o','o','dependency_exhausted'),('o','c','502 + x-trace-id'),('o','r','Trace logs: R01 / R05 / R06 / R07'),('r','r','Context + Gemini: Product suspected')],[T+'app/api.py',T+'app/rule_detection.py',E+'pipeline_evaluation_001/summary.json'],note='R07 yêu cầu chuỗi evidence đúng thời gian và endpoint; HTTP 502 đơn lẻ không đủ để kết luận cascade.')
    flow(27,'benchmark_architecture','Kiến trúc ba nhóm Benchmark',7,
      [[('a','A. BGL → HDFS\nSingle / LA-MP',1),('b','B. LLM Single / Cross\n10 cặp development',2),('c','C. Pipeline tự động\n5 trace lab live',2)],[('ad','Frozen protocol + predictions CSV',1),('bd','Snapshot + reference + prompt + output',2),('cd','Plan + runtime receipt + results',2)],[('metric','Metrics theo mẫu số riêng; không trộn offline / mock / live',2)],[('report','Report assets + provenance + integrity + limitations',2)]],
      [('a','ad'),('b','bd'),('c','cd'),('ad','metric'),('bd','metric'),('cd','metric'),('metric','report')],[R+'pre_final_audit_seed123/frozen_protocol.json',E+'benchmark_7a8r_v4_development_timeout_retry_run_001/summary.json',E+'pipeline_evaluation_001/plan.json'],note='A là locked final recovery; B không phải blind benchmark; C là local evaluation mẫu nhỏ.',label='fig:benchmark-pipeline')
    flow(28,'benchmark_building','Quy trình xây dựng Benchmark LLM',7,
      [[('plan','Thiết kế scenario + cấu hình + repetitions + quyền chạy',2)],[('collect','Thu request / activation / receipt / snapshot đã lưu',2)],[('integrity','Reconcile ID / checksum / snapshot pairing',2)],[('label','Reference labels từ fault/runtime\nDERIVED_UNVERIFIED',2)],[('group','Review nhóm độc lập + signature overlap + eligibility',2)],[('freeze','Exploratory freeze đã có\nFormal split: BLOCKED_PROTOCOL_MISMATCH',2)],[('run','Development outputs đã có; formal scoring chờ review',2)]],
      [('plan','collect'),('collect','integrity'),('integrity','label'),('label','group'),('group','freeze'),('freeze','run')],[T+'docs/BENCHMARK_7A8R_DATASET_FREEZE.md',T+'docs/BENCHMARK_7A8R_REFERENCE_LABELS.md',E+'benchmark_7a8/benchmark_lock_readiness.json'],note='Đóng băng byte không đồng nghĩa nhãn đã được xác minh độc lập hoặc protocol formal đã đạt.')
    flow(29,'llm_paired_evaluation','Đánh giá LLM Single-service / Cross-service',7,
      [[('pair','Cùng case / trace → Single và Cross snapshots',2)],[('prompt','Cùng prompt v4 + model + cấu hình 1200 output token',2)],[('generate','20 slot đã lưu; 25 attempts, 5 retries',2)],[('validate','Schema + evidence facts; VALID_OUTPUT ≠ RCA đúng',2)],[('review','Review độc lập mechanism / root service / claim support',2)],[('score','Primary: paired exact RCA trên eligible fault pairs\nSensitivity: exact / 8 fault planned',2)],[('report','Coverage + abstention + provider failures + latency / tokens',2)]],
      [('pair','prompt'),('prompt','generate'),('generate','validate'),('validate','review'),('review','score'),('score','report')],[T+'docs/BENCHMARK_7A8R_SCORING_PROTOCOL.md',T+'docs/BENCHMARK_7A8R_V4_DEVELOPMENT_RESULTS.md'],note='Bước review/scoring độc lập chưa hoàn tất. Không vẽ accuracy, Evidence Support Rate hay Unsupported Claim Rate giả.')
    erd(30,'monitoring_context_erd','ERD Monitoring và Context',[
      ('traces',['PK trace_id','version, status, window_start','token, claimed_version, lease_until']),
      ('observed',['PK event_id; FK trace_id → traces','payload, event_time, conflicted']),
      ('results',['PK idempotency_key; FK trace_id','UNIQUE(trace_id, trace_version)','document, detected_at']),
      ('context_jobs',['PK event_id; trace_id, trace_version','UNIQUE(trace_id, trace_version)','state, attempts, token, lease_until']),
      ('context_packages',['PK package_id; UNIQUE event_id','FK event_id → context_jobs','trace_id, trace_version, document']),
      ('context_attempts',['PK id; FK event_id → context_jobs','attempted_at, attempt, code','retrieval_ms, processing_ms'])
    ],[T+'app/monitoring_store.py',T+'app/context_integration_store.py'],[('traces','observed','trace_id FK'),('traces','results','trace_id FK'),('context_jobs','context_packages','event_id FK'),('context_jobs','context_attempts','event_id FK')])
    erd(31,'workflow_erd','ERD Workflow và ngân sách generation',[
      ('workflow_jobs',['PK package_id; UNIQUE job_id','trace_id, trace_version, state','claim_token, execution_token','execution_id, timestamps']),
      ('workflow_attempts',['PK id','FK package_id → workflow_jobs','phase, code, latency_ms']),
      ('workflow_results',['PK/FK job_id → workflow_jobs.job_id','UNIQUE package_id; detection_event_id','context_payload_sha256, response_sha256','evidence_event_ids, document']),
      ('gemini_generation_attempts',['PK job_id','run_id','started_at','Không khai báo FK trong SQL'])
    ],[T+'app/workflow_store.py',T+'app/gemini_package_api.py'],[('workflow_jobs','workflow_attempts','package_id FK'),('workflow_jobs','workflow_results','job_id FK')])
    erd(32,'incident_erd','ERD Incident Management',[
      ('managed_incidents',['PK id; UNIQUE correlation','UNIQUE(namespace, trace_id)','trace_version, phase_rank, document']),
      ('incident_revisions',['FK incident_id → managed_incidents','PK(incident_id, kind, source_id)','trace_version, payload_sha256']),
      ('incident_timeline',['PK id; FK incident_id','UNIQUE(incident_id, event_key)','event, occurred_at, source']),
      ('incident_status_history',['PK id; incident_id logical reference','previous_status, new_status','actor_id, reason, changed_at','Không khai báo FK trong SQL']),
      ('incident_receipts',['PK(source_id, outbox_id)','incident_id logical; outcome','processed_at, latency_ms']),
      ('incident_metrics',['PK name','value INTEGER NOT NULL'])
    ],[T+'app/incident_store.py'],[('managed_incidents','incident_revisions','incident_id FK'),('managed_incidents','incident_timeline','incident_id FK')])
    erd(33,'auxiliary_stores_erd','Kho dữ liệu phụ trợ và điều phối',[
      ('producer accounting',['events PK(run,trace,sequence)','UNIQUE(run,trace,event_id)','seals PK(run,trace)']),
      ('scenario store',['incidents PK request_digest','UNIQUE incident_id; signature','incident_views PK incident_id']),
      ('monitoring control tables',['checkpoint PK id=1','failures FK trace_id','metrics PK name; worker_status PK id']),
      ('outbox / settings / counters',['incident_outbox PK id','incident_outbox_source PK id=1','context_settings/status PK id=1','context_counters / incident_metrics'])
    ],[T+'app/producer_accounting.py',T+'app/scenario_incident_store.py',T+'app/monitoring_store.py',T+'app/context_integration_store.py',T+'app/incident_handoff.py'],[('traces','failures','trace_id FK')])
    dump('evidence/diagrams_catalog.json',FIGURES)
    print('Created',len(FIGURES),'diagrams (29 requested + 4 ERD supplements).')
if __name__=='__main__':build()
