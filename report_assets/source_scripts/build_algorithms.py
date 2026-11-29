"""Explain implemented algorithms, with source ranges and pseudocode abstractions."""
from common import *
import ast

def component(n,slug,title,purpose,inputs,outputs,steps,mathtext,sourcepairs,example,limits,contribution):
    refs=[ref(p,s) for p,s in sourcepairs]
    stem=f'{n:02d}_{slug}'
    text=f'# {title}\n\n**Đóng góp:** {contribution}.\n\n**Mục đích:** {purpose}\n\n**Input:** {inputs}\n\n**Output:** {outputs}\n\n## Quy trình triển khai\n\n'+''.join(f'{i+1}. {s}\n' for i,s in enumerate(steps))
    text+='\n## Công thức theo mã\n\n'+(mathtext or 'Không có công thức số học riêng trong thành phần này; xử lý theo schema, trạng thái và ràng buộc dữ liệu.')+'\n\n## Pseudocode\n\n```text\n'+''.join(f'{i+1:02d}  {s}\n' for i,s in enumerate(steps))+'```\n\nPseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.\n\n## Ví dụ từ bằng chứng\n\n'+example+'\n\n## Hạn chế\n\n'+limits+'\n\n## File và hàm thực tế\n\n'+''.join(f'- `{r}`\n' for r in refs)
    # Exact excerpt from the first declared function/class, preserving indentation.
    p,s=sourcepairs[0];matches=[r for r in SYMBOLS if r['path']==p and r['symbol']==s]
    if matches:
        match=matches[0];lines=source_text(p).splitlines();snippet='\n'.join(lines[match['start']-1:match['end']])
        text+='\n## Trích đoạn thực thi\n\nNguồn đối chiếu: `'+ref(p,s)+'`.\n\n```python\n'+snippet+'\n```\n'
    put('algorithms/'+stem+'.md',text)
    tex='\\begin{algorithm}[htbp]\n\\caption{'+latex(title)+r'}\label{alg:'+slug.replace('_','-')+'}\n\\begin{algorithmic}[1]\n'
    tex+=''.join(r'\State '+latex(s)+'\n' for s in steps)
    tex+='\\end{algorithmic}\n\\end{algorithm}\n% Sources: '+'; '.join(refs)+'\n'
    put('algorithms/'+stem+'.tex',tex)
    return {'id':f'A{n:02d}','stem':stem,'title':title,'sources':refs,'contribution':contribution}

def build():
    all=[]
    def add(*a):all.append(component(*a))
    add(1,'mecolog','MeCoLog kế thừa','Mã hóa ngữ nghĩa và tham số log để phát hiện bất thường theo prototype ở bài toán cross-system few-shot.','Raw log BGL/HDFS, nhãn dataset, cấu hình và checkpoint.','Embedding session CLS; anomaly score; metric/predictions CSV; checkpoint khi training.',[
      'Tách session và label sidecar theo dataset; kiểm train/test không trùng line hoặc session.',
      'Drain sinh template; SBERT sinh semantic vector; encode typed parameters.',
      'Model.encode prepend CLS; ParamEncoder → GKI → RoPE → Transformer.',
      'Meta-training nguồn BGL cập nhật encoder bằng APCL trên episode.',
      'Meta-testing HDFS dựng Normal/Anomaly prototypes từ support và chấm query.'],
      r'$$z_i=\operatorname{L2Norm}(f_\theta(x_i,p_i)).$$'+'\nModel trả CLS; phép L2Norm thực hiện trong scorer/training loss, không nằm cuối Model.encode.',
      [(M+'model.py','Model'),(M+'meta_train.py','sample_episode'),(M+'meta_test.py','compute_prototypes')],
      'Checkpoint baseline100 có 1 layer, 8 heads, 768 chiều, 32 tensor; training audit ghi 100 episode BGL, seed 123. Nguồn: `'+R+'baseline100_seed123/training_audit.json`.',
      'Baseline ở workspace là bản kế thừa có fingerprint, chưa chứng minh toàn bộ file giống phát hành upstream. README nhắc một số script không tồn tại. Không có bằng chứng scoring MeCoLog live trên Microservices.','Kế thừa; wrapper tái lập là phần bổ sung riêng')
    add(2,'drain','Drain và DrainAdapter','Tách phần cố định và phần biến đổi của thông điệp log bằng cây prefix độ sâu cố định.','Log line theo format BGL/HDFS; mask regex; tập training để fit cây.','Event(line_id,event_id,template,parameters); event_id là 8 ký tự MD5 của template.',[
      'Parse header bằng regex của domain và lấy Content; sai format hoặc Content rỗng thì dừng.',
      'Mask explicit assignments, token có kiểu và regex domain; tokenize.',
      'Fit: treeSearch; nếu chưa match thì tạo Logcluster và thêm prefix tree; nếu match thì getTemplate merge wildcard.',
      'Transform: dùng training cluster hoặc treeSearch trên cây freeze; không cập nhật tree.',
      'Nếu không match: dùng chuỗi tokens làm fallback template; extract parameters từ Content/template.'],
      'Code cấu hình `depth=4`, `st=0.5`. Drain gốc so tỉ lệ token giống nhau trong `seqDist` và dùng `fastMatch`; không coi fallback là match học được.',
      [(M+'preprocess/parsing.py','DrainAdapter'),(M+'Drain.py','LogParser')],
      'Pilot Microservices ghi 62/62 event fallback khi replay cây HDFS đã khớp 3.962 raw training line. Nguồn: `'+E+'micro_compatibility_seed123.json`.',
      'Cú pháp raw HDFS không phù hợp JSON Microservices. Fit và transform phải tách; MD5 template rút gọn là định danh nội bộ, không phải primitive bảo mật.','Drain là kế thừa; DrainAdapter là wrapper tái lập')
    add(3,'semantic_embedding','Semantic Embedding','Biểu diễn template bằng vector ngữ nghĩa cố định.','Tập template unique và local snapshot SBERT đã lưu.','Mapping template → float32 vector 768 chiều.',[
      'Yêu cầu local model_dir; tạo SentenceTransformer device=cpu, local_files_only=True.',
      'Đặt eval và requires_grad_(False); kiểm backbone DistilBERT, mean pooling, dimension 768.',
      'Sắp template unique theo thứ tự xác định rồi encode theo batch.',
      'Kiểm shape và finite; cache vector trong lần gọi.'],
      r'$$x_t=\operatorname{SBERT}_{\rm frozen}(\operatorname{template}_t)\in\mathbb{R}^{768}.$$'+'\nĐây là ký hiệu cho lời gọi model, không bổ sung bước fine-tuning.',
      [(M+'preprocess/embeddings.py','embed_templates'),(T+'app/mecolog_runtime.py','verified_sbert')],
      'MODEL_ID=`sentence-transformers/distilbert-base-nli-mean-tokens`; frozen revision `b404353e5a0ef9cdf6a4500baa81aaec875d4db0` trong protocol.',
      'Cache theo lần chạy, không phải embedding service online. Không tự cập nhật SBERT hoặc tải model trong nhiệm vụ này. Khác domain template vẫn có thể làm score không đáng tin.','Kế thừa biểu diễn; wrapper kiểm local snapshot là tái lập')
    add(4,'parameter_embedding','Parameter Embedding','Giữ thông tin có kiểu của tham số song song semantic template.','Explicit key=value hoặc wildcard span; vocabulary frozen từ BGL training.','p_key,p_type,p_val,p_num với P=8/C=16; param vector 768D mỗi event.',[
      'Extract explicit assignments; phần wildcard không overlap dùng key pos:index; lấy tối đa 8 tham số.',
      'Phân loại theo thứ tự IP → HEX → NUM → PATH → STR; PAD=0 và UNK=1 cho key/char.',
      'NUM dùng signed log1p; PATH chuẩn hóa volatile segment; STR/PATH cắt 16 ký tự.',
      'ParamEncoder cộng key embedding, type embedding, Linear số và CharCNN value theo mask kiểu.',
      'Sum trên trục parameter để nhận một vector mỗi event.'],
      r'$$g(v)=\operatorname{sign}(v)\log(1+|v|).$$'+'\n'+r'$$p_t=\sum_j[e_k(k_{tj})+e_{type}(r_{tj})+\mathbf1_{r=NUM}W_n g(v_{tj})+\mathbf1_{r\in\{STR,PATH\}}\operatorname{CharCNN}(v_{tj})].$$',
      [(M+'model.py','ParamEncoder'),(M+'preprocess/parameters.py','encode_parameters'),(M+'preprocess/parameters.py','extract_parameters')],
      'HTTP status trong pilot: named key `key:status` có OOV 58/58; positional có OOV 0/58. Nguồn: `'+E+'micro_compatibility_seed123.json`. Đây là cùng số đo tensor candidate, chưa có forward.',
      'IP/HEX không dùng value CNN hoặc numeric branch trong ParamEncoder hiện tại, chỉ key/type. Embedding không khai padding_idx; zero ID không bảo đảm vector zero. NUM type ID cũng bằng 0.','Kế thừa ParamEncoder; wrapper typed preprocessing thuộc tái lập')
    add(5,'gki','Gated Key Injection (GKI)','Đưa thông tin tham số vào attention keys bằng cổng học được.','Semantic states src và param vectors cùng event.','K đã cộng parameter signal; Q/V giữ projection semantic.',[
      'Tính q=q_proj(src), k_base=k_proj(src), v=v_proj(src).',
      'Tính p_proj=LayerNorm(p_proj(params)); gate=sigmoid(gate_proj(params)).',
      'Cộng k=k_base+gate*p_proj.',
      'Chia heads và áp RoPE lên Q/K trước attention.'],
      r'$$Q=W_Qx+b_Q,\quad K_0=W_Kx+b_K,\quad V=W_Vx+b_V.$$'+'\n'+r'$$\widetilde p=\operatorname{LN}(W_pp+b_p),\quad g=\sigma(W_gp+b_g),\quad K=K_0+g\odot\widetilde p.$$'+'\nCác Linear có bias theo mặc định PyTorch trong constructor.',
      [(M+'model.py','ParamAwareEncoderLayer')],
      'Checkpoint khóa dùng dim=768, nhead=8 nên mỗi head có 96 chiều. Không có run ablation GKI mới trong nhiệm vụ này.',
      'GKI không tự loại padding; biểu diễn tham số OOV có thể đổi distribution keys. Không khẳng định mức đóng góp riêng khi không có ablation tương ứng.','Kế thừa MeCoLog')
    add(6,'transformer_rope','Transformer và RoPE','Mã hóa thứ tự tương đối và quan hệ trong chuỗi event.','Q/K đã GKI, V, tần số RoPE theo head dimension; semantic sequence có CLS.','Hidden states sau attention, residual/LayerNorm, FFN; CLS cuối.',[
      'RoPE tạo inverse frequencies theo base 10000 và vị trí sequence; head_dim phải chẵn.',
      'rotate_half chia đôi vector rồi ghép [-x2,x1]; Q và K xoay bằng cos/sin cache.',
      'Attention dùng softmax(QKᵀ/sqrt(head_dim)); dropout rồi nhân V và out_proj.',
      'Residual + LayerNorm; FFN Linear → GELU → Linear, dropout, residual + LayerNorm.',
      'Model.encode lặp layers và trả x[:,0,:].'],
      r'$$R(q)=q\odot\cos\phi+\operatorname{rotateHalf}(q)\odot\sin\phi,$$'+'\n'+r'$$\phi_{t,j}=t\cdot 10000^{-2j/d_h},\qquad H=\operatorname{softmax}\!\left(\frac{R(Q)R(K)^\top}{\sqrt{d_h}}\right)V.$$'+'\nCos/sin được nhân bản hai nửa theo layout code; không thay bằng xoay cặp liền kề.',
      [(M+'model.py','RotaryEmbedding'),(M+'model.py','apply_rotary_pos_emb'),(M+'model.py','ParamAwareEncoderLayer'),(M+'model.py','Model')],
      'Cấu hình khóa: 1 layer, 8 heads, feedforward=3072, dropout=0.1; window HDFS50. Model constructor mặc định 4 layers nhưng không dùng cho checkpoint đánh giá.',
      'Layer có khả năng nhận padding mask nhưng Model.encode không truyền. RoPE max_len hữu hạn và throw nếu vượt; log session bị truncate theo preprocessing.','Kế thừa MeCoLog')
    add(7,'meta_learning','Meta-learning theo episode trong mã nguồn','Học encoder dùng support/query để chuyển miền với ít support có nhãn.','BGL train; k_norm,k_anom,m_query; typed parameter arrays.','Encoder cập nhật sau từng episode và checkpoint.',[
      'sample_episode chọn support của mỗi lớp; query lấy từ pool không trùng support khi đủ mẫu.',
      'Encode support và query với cùng model.',
      'Chọn loss APCL/proto/supcon; baseline100 dùng APCL.',
      'optimizer.zero_grad; loss.backward; clip_grad_norm_(0.5); Adam.step.',
      'Lặp số episode đã cấu hình và lưu state_dict net/optimizer.'],
      r'$$\theta\leftarrow\operatorname{Adam}(\theta,\nabla_\theta\mathcal L_{episode}).$$'+'\nKý hiệu này mô tả lời gọi optimizer; mã không triển khai inner-loop MAML hay cập nhật task-specific riêng.',
      [(M+'meta_train.py','sample_episode'),(R+'baseline100.py','main')],
      'Training audit argv: k_norm=2,k_anom=2,m_query=1; mỗi episode có 4 support và 2 query; 100 episode; lr1e-5, seed123.',
      'Sampler có thể lấy có hoàn lại khi pool nhỏ; phải kiểm điều kiện dữ liệu. Một checkpoint/seed train chưa đánh giá độ ổn định do huấn luyện lại.','Kế thừa episodic learning; baseline100 wrapper tái lập')
    add(8,'apcl','Asymmetric Prototype Contrastive Loss (APCL)','Phạt query Anomaly giống prototype Normal qua margin bất đối xứng.','Support/query embeddings và labels0/1; temperature; adaptive hoặc fixed margin.','Scalar loss mean trên query; zero differentiable loss nếu episode thiếu support class/empty query.',[
      'L2 normalize support và query; tạo normalized class means.',
      'Tính cosine sim_norm và sim_anom cho từng query.',
      'Adaptive: delta=margin_scale*1[y=1]*ReLU(sim_norm); fixed: delta=fixed_margin*1[y=1].',
      'Denominator logsumexp chứa (sim_norm+delta)/tau và sim_anom/tau.',
      'Target logit dùng cosine của lớp đúng chưa cộng delta; trả mean negative log likelihood.'],
      r'$$\delta_q=\lambda\mathbf1[y_q=1]\max(0,a_q),\quad a_q=z_q^\top c_N,\ b_q=z_q^\top c_A.$$'+'\n'+r'$$\mathcal L=-\frac1{|Q|}\sum_{q\in Q}\left[\frac{\mathbf1[y_q=0]a_q+\mathbf1[y_q=1]b_q}{\tau}-\log\left(e^{(a_q+\delta_q)/\tau}+e^{b_q/\tau}\right)\right].$$',
      [(M+'losses.py','asymmetric_prototype_contrastive_loss')],
      'Baseline100 τ=0.07, margin_mode=adaptive, margin_scale=1.0. Config mặc định τ=0.2 nên phải trích argv thực chạy.',
      'Loss chỉ điều chỉnh training baseline. LA-MP hiện cải tiến inference, không thay APCL và không retrain. Không suy tiêu chuẩn tuning khác từ chữ asymmetric.','Kế thừa MeCoLog')
    add(9,'single_prototype','Single-Prototype','Tạo một đại diện mỗi lớp support.','Unit support embeddings; labels; unit query embedding.','Hai centroids; anomaly score; prediction threshold0.',[
      'Lấy embeddings Normal và Anomaly theo support label.',
      'Mỗi lớp lấy mean rồi L2 normalize; từ chối centroid rỗng/norm quá nhỏ.',
      'Tính cosine query với hai centroids.',
      'Score=cosine_anomaly−cosine_normal; prediction=(score>0).'],
      r'$$c(S)=\operatorname{L2Norm}\left(\frac1{|S|}\sum_{i\in S}z_i\right),\quad s(z)=z^\top c(A)-z^\top c(N).$$',
      [(R+'pre_final_audit.py','unit_mean'),(R+'pre_final_audit.py','score'),(M+'meta_test.py','compute_prototypes')],
      'Final Single mean F1=0.647263, ROC-AUC=0.610388, FPR=0.0265; seed1000 TN100/FP0/FN51/TP49. Nguồn: `'+R+'final_recovery_seed123/final_runs.csv`.',
      'Một centroid Anomaly có thể không bao phủ các nhóm khác nhau. Kết quả hiện có chỉ trên query subset khóa; không diễn giải thành benchmark công bố.','Kế thừa baseline; locked scorer tái lập')
    add(10,'length_aware_multi_prototype','Length-Aware Multi-Prototype (LA-MP)','Mở rộng đại diện Anomaly theo hai nhóm độ dài support, giữ baseline encoder.','Unit support embeddings, Normal/Anomaly labels, true lengths từ manifest; unit query embedding.','Một Normal và tối đa hai Anomaly centroids; score max cosine; fallback flag.',[
      'Chọn support10 mẫu mỗi lớp theo PCG64 seed1000–1019; hai phương pháp dùng cùng IDs.',
      'Chia Anomaly thành short(length≤4) và long(length>4); boundary đã chọn trên development.',
      'Nếu một nhóm có <2 mẫu, fallback một nhóm toàn Anomaly; nếu không giữ hai nhóm.',
      'Tạo normalized means cho Normal và các nhóm Anomaly.',
      'Score=max cosine tới Anomaly centroids−cosine tới Normal; query không được route bằng length/label.',
      'Anomaly nếu score>0; chấm metric bằng label sau inference, không dùng label query tạo prototype.'],
      r'$$A_s=\{i\in A:\ell_i\le4\},\quad A_l=\{i\in A:\ell_i>4\},$$'+'\n'+r'$$\mathcal G=\begin{cases}\{A_s,A_l\},&\min(|A_s|,|A_l|)\ge2,\\\{A\},&\text{ngược lại},\end{cases}$$'+'\n'+r'$$s(z)=\max_{G\in\mathcal G}z^\top c(G)-z^\top c(N),\qquad\hat y=\mathbf1[s(z)>0].$$',
      [(R+'pre_final_audit.py','anomaly_partition'),(R+'pre_final_audit.py','score'),(T+'app/prototypes.py','PrototypeScorer')],
      'Seed1000 có5 short/5 long Anomaly support; LA-MP TN78/FP22/FN2/TP98. Final20seed không có fallback. F1 tăng nhưng FPR mean34.15%.',
      'Không phải k-means hay dynamic query routing. Boundary4 chưa được xác minh cho Microservices. Trên final, MacroF1 giảm ở9/20seed; FPR tăng31.50 điểm phần trăm.','Cải tiến phương pháp của nhóm ở inference')
    add(11,'rule_based_detection','Rule-based Detection','Nhận diện tín hiệu lỗi có cấu trúc từ log Microservices.','Snapshot rows của một trace; trạng thái truncated/timed_out.','DetectionResult gồm status, rules, severity, observed/affected services, evidence IDs, diagnostics.',[
      'normalize strict schema; kiểm trace, event_id; dedup và loại conflicting IDs.',
      'event_rules áp dụng R01–R06 cho từng event.',
      'cascade_evidence áp dụng R07 nếu dữ liệu không truncated/invalid/conflicting; yêu cầu chuỗi và endpoint cụ thể.',
      'R08 lấy ERROR/CRITICAL chưa có evidence cụ thể.',
      'Có match → ANOMALY; không match và diagnostics → INSUFFICIENT_DATA; còn lại → NO_ANOMALY_DETECTED.'],
      '',[(T+'app/rule_detection.py','detect'),(T+'app/rule_detection.py','cascade_evidence')],
      'Pipeline cascade khớp R01/R05/R06/R07, Processing khớpR01/R04; tất cả có event IDs trong summary/results đã lưu.',
      'Rule phụ thuộc allowlist/event contract và topology User/Product/Order; match là tín hiệu telemetry, không causal diagnosis. Lỗi lấy snapshot phải giữ trạng thái error riêng.','Xây dựng mới')
    add(12,'hybrid_detection','Hybrid Detection','Chọn model hoặc rules dựa readiness và mode với lý do fallback rõ.','Mode AUTO/RULE_BASED/MECOLOG_ONLY; trace_id; store; model adapter và ModelReadiness.','HybridResult: requested/executed mode, fallback, readiness, status/error.',[
      'RULE_BASED bỏ model gate; AUTO/MECOLOG_ONLY kiểm domain, approved runtime, runtime, checkpoint/config.',
      'MECOLOG_ONLY bị chặn trả503 NOT_READY_FOR_SCORING trước fetch snapshot.',
      'Đọc một snapshot; nếu chọn model thì normalize input, kiểm compatible và evidence IDs.',
      'AUTO model thành công giữ cả normal/anomaly; input/model lỗi thì chạy rules cùng snapshot.',
      'Ghi fallback reason, executed_mode; snapshot failure không giả thành normal.'],
      '',[(T+'app/hybrid_detection.py','route'),(T+'app/hybrid_detection.py','ModelReadiness'),(T+'app/hybrid_detection.py','score')],
      'Năm ca pipeline saved: requested=AUTO, executed=RULE_BASED, reason=DOMAIN_NOT_VALIDATED; MECOLOG_ONLY chưa được dùng live scoring.',
      'Model-ready path được kiểm qua test double; không đồng nghĩa MeCoLog inference live. Snapshot PIT không tự bảo đảm đủ input của PreparedScoring.','Xây dựng mới; nối phần nghiên cứu qua readiness gate')
    add(13,'monitoring_worker','Monitoring Worker','Tự phát hiện trace log mới và phát Detection Event bền vững.','ES polling settings, checkpoint SQLite, event pages, Detection API.','Versioned trace state, saved detection, retry/failure, metrics và context queue trigger.',[
      'Lấy cửa sổ lower/cursor từ store và upper clock; poll PIT pages với overlap.',
      'accept_page lưu observed event với dedup/conflict và tăng trace version; advance cursor sau poll hoàn tất.',
      'Chờ quiet period; claims dùng token, version và lease để xử lý concurrency/stale completion.',
      'Gọi Hybrid AUTO; make_event kiểm eligibility và giữ worker evidence IDs.',
      'finish commit result idempotent theo trace/version hoặc failure/retry; trigger context/outbox xử lý tiếp.',
      'Restart dùng checkpoint và SQLite đã lưu; lỗi poll đánh dấu DEGRADED, không xóa dữ liệu.'],
      '',[(T+'app/monitoring_worker.py','Worker'),(T+'app/monitoring_store.py','MonitoringStore'),(T+'app/monitoring_models.py','make_event')],
      'Live config poll2s/quiet8s/concurrency1. Pipeline replay/restart giữ generation count4 và4 workflow COMPLETED.',
      'Quiet period không chứng minh TRACE_COMPLETE. Polling/queue góp vào latency. Clock wall-time giữa log và API chưa hiệu chuẩn.','Xây dựng mới')
    add(14,'context_retrieval','Context Retrieval','Thu bằng chứng có scope, timeline và dấu hiệu dependency cho phân tích.','trace_id; mode single/cross; selected service; ES snapshot; optional trusted proof.','IncidentContext; ContextPackage gồm hash, lineage và analysis_readiness.',[
      'ContextStore dùng term trace_id và optional term service; PIT/search_after theo timestamp,event_id,shard_doc.',
      'Đọc tối đa513hit để trả tối đa512rawdocuments và phát hiện truncation; project trường công khai.',
      'build_context kiểm event contract/IDs; dedup; loại conflict; sort timestamp+event_id; lập timeline.',
      'Dependency chỉ là caller failure_reported có event evidence, không suy parent-child từ timestamp.',
      'Completeness COMPLETE chỉ khi trusted proof/watermark đủ và không damaged; Single thêm scope warning.',
      'Context Integration reconcile evidence IDs; canonical/hash package; đánh dấu ready/more evidence/review.'],
      r'$$h=\operatorname{SHA256}(\operatorname{CanonicalJSON}(\text{context payload})).$$'+'\nCanonicalJSON sort_keys=True, separators=(",",":"), ensure_ascii=False, allow_nan=False theo context_integration_models.py.',
      [(T+'app/incident_context.py','build_context'),(T+'app/context_store.py','ContextStore'),(T+'app/context_integration_models.py','build_package')],
      'Trong10cặpcohort: SingleUNKNOWN/CrossPARTIAL. Pipeline4fault có evidence_reconciliation_status=MATCHED, không tự nâng completeness.',
      'ES application index thiếu parent span; PIT/quiet period/capture seal chưa chứng minh transport coverage. Giới hạn512docs, time window và input budget có thể lược evidence.','Xây dựng mới')
    add(15,'llm_analysis','LLM Analysis','Sinh nhận định có dẫn chứng và cho phép từ chối kết luận.','Prepared context projected, mode, promptv4, ModelAnalysis JSON schema, provider configuration.','IncidentAnalysis có facts/hypotheses/evidence, cause/service nullable, usage, latency, warnings.',[
      'prepare validate trace/scope/event IDs/timestamps/completeness; tạo JSON evidence theo allowlist và byte budget.',
      'Provider gửi PROMPT riêng khỏi evidence; Gemini JSON schema, candidate_count1, thinkingMINIMAL, không auto function call.',
      'validate_model kiểm strict schema và fact references; rejected output không được lưu như thành công.',
      'Tạo analysis metadata gồm model/prompt/config, input/omitted IDs, processing time và token usage.',
      'Trace API lưu bounded memory; package adapter dùng durable workflow result và generation budget riêng.'],
      '',[(T+'app/llm_analysis.py','prepare'),(T+'app/llm_provider.py','GeminiProvider'),(T+'app/gemini_package_api.py','create_gemini_app')],
      'Run development 20/20VALID_OUTPUT; SingleANALYZED2/10, Cross6/10, 19/20có CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW. PipelineGemini4báocáo:3ANALYZED/1INSUFFICIENT.',
      'ANALYZED không phải RCA correct; cause là hypothesis. OpenAI chưa có live evidence. Token/latency final attempt không gồm retry cost. Giá thực trả NOT_AVAILABLE.','Xây dựng mới; sử dụng model bên ngoài qua adapter')
    add(16,'evidence_validation','Evidence Validation','Chặn output trái bằng chứng cấu trúc và giữ giới hạn suy luận.','ModelAnalysis và Prepared events; binding context/job/trace/version/hash cho workflow.','Report hợp lệ + warnings hoặc ValueError/typed error; không commit report sai.',[
      'Parse strict ModelAnalysis; từ chối nội dung cấm và unknown/out-of-scope evidence IDs.',
      'Observation event/service khớp; message bằng event.message; status là digits chính xác; dependency_failure đúng trường.',
      'Hypotheses và suspected cause phải có grounded references; affected service cần observation của chính service.',
      'Nếu INSUFFICIENT_EVIDENCE thì cause/service phải null; ANALYZED cần cause/service và event của service đó.',
      'Giữ CLAIM_SUPPORT_REQUIRES_HUMAN_REVIEW và completeness warning; validate workflow binding/hash trước khi persist.'],
      '',[(T+'app/llm_analysis.py','validate_model'),(T+'app/workflow_gemini.py','validate_gemini_result')],
      'Database pipeline có database_connection_failed vàOrder503 được dẫn event; giả thuyết database thật ngừng hoạt động chưa được xác minh vì runner thay DSN ởOrder.',
      'FactsChecked không xác minh ngữ nghĩa supports_claim/causality. Không gán EvidenceSupportRate=100% chỉ vì report qua validator.','Xây dựng mới')
    add(17,'n8n_workflow','Workflow n8n và Dispatcher','Điều phối package analysis có binding/idempotency từ queue bền.','READY_FOR_ANALYSIS package; request binding; webhook token; worker settings.','Workflow state/result, execution ID và incident handoff.',[
      'Trigger SQLite enqueue_workflow_package tạo job theo package_id unique.',
      'Dispatcher claim job/lease và gửi production webhook với binding/hash/context payload.',
      'n8n Webhook → HTTP Request /analyze/package → Respond; adapter kiểm token và idempotency/replay.',
      'Gemini adapter claim generation budget theo job_id và run_id; expiry/maxcalls tồn tại qua restart.',
      'Dispatcher parse/validate envelope và commit workflow_results; handoff chỉ đọc committed results.',
      'Timeout có thể là outcome unknown; không tự gọi lại model khi không biết lần trước đã thực thi.'],
      '',[(T+'app/workflow_dispatcher.py','Dispatcher'),(T+'app/gemini_package_api.py','GenerationBudget'),(T+'app/workflow_models.py','validate_result')],
      'Pipeline source workflow active=false nhưng runtime receipt/ảnh ghi Published workflow;4 execution25–28. Replay webhook giữ cùng report và4generation.',
      'Không có transaction xuyên n8n/source/destination DB. Source workflow exported inactive không tự chứng minh Published; phải dẫn receipt. Provider generation lỗi/unknown có thể cần review thủ công.','Xây dựng mới')
    add(18,'incident_management','Incident Management','Quản lý sự cố, revisions, evidence và lifecycle độc lập khỏi RCA state.','Eligible detection/context/workflow outbox; operator status update với expected_version.','Managed incident, revisions, timeline, status history, receipts và dashboard projection.',[
      'Outbox capture eligible anomaly mới; Normal/recovered/insufficient/error không tự mở incident.',
      'Handoff claim FIFO/lease; xác minh binding/hash/provider/mock/evidence; gửi destination.',
      'Destination transaction ghi receipt cùng incident/revision/projection; source ACK sau commit; replay bị receipt chặn trùng.',
      'Correlation theo canonical(namespace,trace_id); latest state ưu tiên trace_version, không tự thay lifecycle.',
      'PATCH lifecycle theo transition map và expected_version; ghi actor/reason/history nguyên tử.',
      'Read API/dashboard lấy current projection và lịch sử; không auto-remediation hoặc human-verification giả.'],
      r'$$k=\operatorname{SHA256}(\operatorname{CanonicalJSON}([\text{namespace},\text{trace\_id}])).$$',
      [(T+'app/incident_store.py','IncidentStore'),(T+'app/incident_handoff.py','Worker'),(T+'app/incident_models.py','StatusChange')],
      'Local pipeline có4managedincidents; Normal0; incidents tạo trước analysis; dashboardanalysisIDkhớp workflowresult. Replay/restart giữ4report.',
      'Một operator nội bộ, chưa có quản lý identity nhiều user. Revision cũ không tự reopen; CLOSED terminal. Source/destination không chung transaction; retry failures cần đối chiếu receipt.','Xây dựng mới')
    # Exact current prompt and typed output declarations, no credentials.
    tree=ast.parse(source_text(T+'app/llm_analysis.py'));prompt=''
    for n in tree.body:
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='PROMPT' for t in n.targets):prompt=ast.literal_eval(n.value)
    put('algorithms/15_llm_prompt_exact.txt',prompt+'\n')
    put('latex/algorithms.tex','% Pseudocode abstractions tied to actual source; requires algorithm + algpseudocode.\n'+''.join('\\input{algorithms/'+x['stem']+'.tex}\n' for x in all))
    dump('evidence/algorithms_catalog.json',all)
    put('algorithms/README.md','# Tài liệu thuật toán\n\n18 thành phần, mỗi file gồm mục đích, input/output, bước xử lý, công thức khi có, pseudocode, nguồn/hàm/phạm vi dòng, ví dụ và hạn chế. Pseudocode không thêm thuật toán chưa có.\n\n'+mdtable([{'Mã':x['id'],'Nội dung':x['title'],'File':x['stem']+'.md'} for x in all]))
    print('Created',len(all),'technical component documents.')
if __name__=='__main__':build()
