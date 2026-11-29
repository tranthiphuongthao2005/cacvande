"""Offline scientific figures; real saved observations only. Vector PDF/SVG + 300 DPI PNG.
No matplotlib is installed in the available local runtimes: this script uses the same
explicit geometry for ReportLab vector graphics and Pillow raster output.
"""
from common import *
from collections import Counter, defaultdict
import numpy as np

METHOD={'single':'Single-Prototype','length_two':'LA-MP'}
FINAL=R+'final_recovery_seed123/final_predictions.csv'
RUNS=R+'final_recovery_seed123/final_runs.csv'
LLM=E+'benchmark_7a8r_v4_development_timeout_retry_run_001/'

def frame(title,subtitle,ylabel,ymax=1.,yticks=5,height=670):
    d=Drawing(height=height);d.text(50,43,title,26,bold=True);d.text(50,79,subtitle,18,color='#526574');d.text(95,139,ylabel,19)
    x0,x1,y0,y1=105,950,180,height-140
    for i in range(yticks+1):
        v=ymax*i/yticks;y=y1-(y1-y0)*v/ymax
        d.line(x0,y,x1,y,'#DDE4EA',1)
        lab=f'{v:.2f}' if ymax<=1.2 else f'{v:,.0f}' if ymax>100 else f'{v:.1f}'
        d.text(x0-15,y+6,lab,17,anchor='right')
    d.line(x0,y0,x0,y1);d.line(x0,y1,x1,y1)
    return d,(x0,x1,y0,y1),lambda v:y1-(y1-y0)*float(v)/ymax

def legend(d,names):
    xx=115
    for i,name in enumerate(names):
        d.rect(xx,105,17,17,COLORS[i],COLORS[i]);d.text(xx+26,120,name,18);xx+=max(180,35+len(name)*10)

def bars(title,subtitle,labels,series,ylabel,ymax=None,errors=None,foot=''):
    vals=[float(x) for _,values in series for x in values if x is not None]
    if ymax is None:ymax=max(vals)*1.23 or 1
    d,axis,Y=frame(title,subtitle,ylabel,ymax);x0,x1,y0,y1=axis
    legend(d,[a for a,_ in series]);group=(x1-x0)/len(labels);width=min(75,group*.7/len(series))
    for i,label in enumerate(labels):
        center=x0+group*(i+.5)
        for j,(name,values) in enumerate(series):
            x=center+(j-(len(series)-1)/2)*width
            if values[i] is None:
                d.text(x,y1-12,'N/R',16,anchor='middle');continue
            v=float(values[i])
            d.rect(x-width*.43,Y(v),width*.86,y1-Y(v),COLORS[j],COLORS[j],1)
            if errors:
                sd=float(errors[j][i]);low,high=Y(max(0,v-sd)),Y(v+sd)
                d.line(x,high,x,low,'#253848',1.5);d.line(x-8,high,x+8,high);d.line(x-8,low,x+8,low)
            if len(labels)*len(series)<=14:
                fmt=f'{v:.3f}' if ymax<=1.2 else f'{v:.1f}' if ymax<100 else f'{v:,.0f}'
                label_y=Y(v+float(errors[j][i]))-12 if errors else Y(v)-12
                d.text(x,label_y,fmt,17,anchor='middle')
        for k,l in enumerate(d.wrap(label,group-8,18)):d.text(center,y1+28+k*22,l,18,anchor='middle')
    if foot:d.multiline(70,d.h-44,foot,870,16,color='#526574')
    return d

def linechart(title,subtitle,xvalues,series,ylabel,ymax=1.,xtitle='Random seed'):
    d,axis,Y=frame(title,subtitle,ylabel,ymax);x0,x1,y0,y1=axis;legend(d,[a for a,_ in series])
    X=lambda i:x0+(x1-x0)*(i+.25)/(len(xvalues)-.5)
    for j,(name,values) in enumerate(series):
        for i in range(len(values)-1):d.line(X(i),Y(values[i]),X(i+1),Y(values[i+1]),COLORS[j],2.8)
        for i,v in enumerate(values):d.circle(X(i),Y(v),4.2,COLORS[j])
    step=max(1,len(xvalues)//7)
    for i,label in enumerate(xvalues):
        if i%step==0 or i==len(xvalues)-1:d.text(X(i),y1+29,str(label),17,anchor='middle')
    d.text(530,d.h-68,xtitle,19,anchor='middle');return d

def save(num,slug,title,chapter,data,drawing,sources,caption,analysis,label=None,status='VERIFIED_SAVED_DATA'):
    stem=f'{num:02d}_{slug}';csvout('charts/'+stem+'.csv',data)
    drawing.save('charts/'+stem)
    register_figure('charts',stem,title,chapter,sources,caption,analysis,label,status)
    put('source_scripts/chart_'+stem+'.py',f'"""Recreate chart C{num:02d} from saved data only."""\nfrom build_charts import build\nif __name__ == "__main__": build(only={num})\n')

def build(only=None):
    ver=read('report_assets/evidence/analysis_verification.json')
    if ver['metric_mismatches']:raise RuntimeError('Do not bypass metric verification')
    # Research hash failures block use of the affected frozen results.
    integ=read('report_assets/evidence/historical_integrity_summary.json')
    if any(r['path'].startswith(M) for r in integ['failed_checks']):raise RuntimeError('Research integrity failed')
    allowed=lambda n:only is None or n==only
    runs=rows(RUNS);pred=rows(FINAL);mean=rows('report_assets/evidence/final_mean_sd.csv')
    mm=lambda method,metric:float(next(r['mean'] for r in mean if r['method']==method and r['metric']==metric))
    sd=lambda method,metric:float(next(r['std_ddof1'] for r in mean if r['method']==method and r['metric']==metric))
    methods=['single','length_two']
    hist=read(R+'preprocessed_data/manifest.json')
    if allowed(1):
        data=[{'dataset':domain,'split':split,**counts,'source':R+'preprocessed_data/manifest.json'} for domain,splits in hist['class_counts'].items() for split,counts in splits.items()]
        draw=bars('Phân bố Normal và Anomaly','Subset tái lập, không phải toàn bộ dataset gốc',[r['dataset']+' '+r['split'].replace('training','train').replace('testing','test') for r in data],[(name,[r[name] for r in data]) for name in ['Normal','Anomaly']],'Số session',ymax=125)
        save(1,'normal_anomaly_distribution','Phân bố Normal và Anomaly',3,data,draw,[R+'preprocessed_data/manifest.json'],'Phân bố lớp trên các tập con BGL và HDFS dùng trong tái lập.','BGL training có 104 Normal và 100 Anomaly; HDFS training cân bằng 102/102. Các con số phản ánh subset đã chọn và không đại diện prevalence tự nhiên của toàn dataset.')
    if allowed(2):
        unique=[r for r in pred if r['seed']=='1000' and r['method']=='single']; bins=[(2,4),(5,19),(20,29),(30,50)]
        data=[{'length_bin':f'{lo}-{hi}','label':label,'count':sum(lo<=int(r['length'])<=hi and int(r['label'])==label for r in unique),'source':FINAL} for lo,hi in bins for label in [0,1]]
        draw=bars('Độ dài session HDFS final','Mỗi session chỉ đếm một lần; n=200',[f'{lo}-{hi}' for lo,hi in bins],[(name,[r['count'] for r in data if r['label']==lab]) for lab,name in [(0,'Normal'),(1,'Anomaly')]],'Số session')
        save(2,'session_length_distribution','Phân bố độ dài session',4,data,draw,[FINAL],'Phân bố độ dài thực tế của 200 query session HDFS final.','Phân bố theo độ dài khác nhau giữa hai lớp. Không nhân số session lên 20 lần do các seed dùng chung query pool.')
    spec=[(3,'precision_recall_f1','Precision, Recall và F1',['binary_precision','binary_recall','binary_f1'],['Precision','Recall','F1']),(4,'macro_f1','Macro F1',['macro_f1'],['Macro F1']),(5,'roc_auc_ap','ROC-AUC và Average Precision',['roc_auc','average_precision'],['ROC-AUC','AP']),(6,'false_positive_rate','False Positive Rate',['fpr'],['FPR'])]
    for num,slug,title,metrics_,labels in spec:
        if not allowed(num):continue
        data=[r for r in mean if r['metric'] in metrics_]
        draw=bars(title,'HDFS final; mean ± SD mẫu trên 20 seed support',labels,[(METHOD[m],[mm(m,k) for k in metrics_]) for m in methods],'Giá trị chỉ số',ymax=1.15 if num==3 else 1.,errors=[[sd(m,k) for k in metrics_] for m in methods],foot='Thanh sai số là SD (ddof=1), không phải khoảng tin cậy.')
        analysis={3:'LA-MP tăng Recall từ 0,4900 lên 0,8675 và F1 từ 0,6473 lên 0,7897, nhưng Precision giảm từ 0,9603 xuống 0,7347.',4:'Macro F1 trung bình tăng từ 0,7152 lên 0,7566; LA-MP thấp hơn Single ở 9/20 seed. SD lớn hơn cho thấy kết quả phụ thuộc lựa chọn support.',5:'ROC-AUC tăng 0,6104 → 0,9116 và AP tăng 0,7479 → 0,9363. Biểu đồ thể hiện các chỉ số tổng hợp; không suy đường cong ROC từ một AUC.',6:'FPR tăng 0,0265 → 0,3415, tương đương 31,50 điểm phần trăm. Đây là chi phí báo động giả đáng kể tại threshold 0.'}[num]
        save(num,slug,title,8,data,draw,[FINAL,RUNS],title+' trên HDFS final với 20 seed support; thanh sai số là độ lệch chuẩn mẫu.',analysis)
    for num,m in [(7,'single'),(8,'length_two')]:
        if not allowed(num):continue
        d=Drawing(height=650);d.text(70,45,'Confusion Matrix: '+METHOD[m],27,bold=True);d.text(70,83,'Trung bình mỗi seed; 100 Normal + 100 Anomaly',18)
        data=[]
        for i,truth in enumerate(['Normal','Anomaly']):
            for j,predicted in enumerate(['Normal','Anomaly']):
                metric=[['tn','fp'],['fn','tp']][i][j];value=mm(m,metric)
                data.append({'method':m,'true_label':truth,'predicted_label':predicted,'mean_count_per_seed':value,'source':FINAL})
                intensity=value/100;fill='#'+''.join(f'{round(a+(b-a)*intensity):02x}' for a,b in zip((239,245,250),(43,93,128)))
                d.rect(270+j*240,180+i*180,240,180,fill,'white',3);d.text(390+j*240,278+i*180,f'{value:.2f}',34,color='white' if intensity>.6 else '#172B3A',anchor='middle',bold=True)
        for j,name in enumerate(['Normal','Anomaly']):d.text(390+j*240,156,name,23,anchor='middle')
        for i,name in enumerate(['Normal','Anomaly']):d.text(245,278+i*180,name,23,anchor='right')
        d.text(510,119,'Dự đoán',21,anchor='middle');d.text(95,130,'Thực tế',21);d.text(500,595,'Các ô là mean count; không phải số mẫu nguyên của một run.',17,anchor='middle')
        save(num,'confusion_'+m,'Confusion Matrix '+METHOD[m],8,data,d,[FINAL],'Ma trận nhầm lẫn trung bình trên 20 seed của '+METHOD[m]+'.','Mỗi seed đánh giá cùng 200 query; các ô thập phân là trung bình trên seed. Không coi tổng 4.000 lượt dự đoán/phương pháp là 4.000 session độc lập.')
    lens=rows('report_assets/evidence/final_length_metrics.csv')
    for num,metric,slug in [(9,'Recall','recall_by_length'),(10,'FPR','fpr_by_length')]:
        if not allowed(num):continue
        data=[r for r in lens if r['metric']==metric and r['mean'] not in {'','None'}];labels=list(dict.fromkeys(r['length_bin'] for r in data))
        if not data:continue
        draw=bars(metric+' theo độ dài session','HDFS final; nhóm có mẫu số dương; trung bình 20 seed',labels,[(METHOD[m],[float(next(r['mean'] for r in data if r['method']==m and r['length_bin']==l)) for l in labels]) for m in methods],metric,ymax=1.05,foot='Nhóm không có query của lớp liên quan được bỏ, không gán giá trị 0.')
        save(num,slug,metric+' theo độ dài session',8,data,draw,[FINAL],metric+' của từng nhóm độ dài session trên HDFS final.','Phân tích theo nhóm là hậu kiểm, không được dùng để điều chỉnh ranh giới 4 hoặc threshold trên final. Mẫu số của từng nhóm được lưu trong CSV; nhóm rỗng không được gán metric bằng 0.')
    for num,metric,slug,title in [(11,'binary_f1','f1_by_seed','F1 theo random seed'),(12,'roc_auc','auc_by_seed','ROC-AUC theo random seed')]:
        if not allowed(num):continue
        data=[{'seed':int(r['seed']),'method':r['method'],metric:float(r[metric]),'source':RUNS} for r in runs]
        draw=linechart(title,'20 seed thay support; query và checkpoint dùng chung',list(range(1000,1020)),[(METHOD[m],[float(next(r[metric] for r in runs if r['method']==m and int(r['seed'])==s)) for s in range(1000,1020)]) for m in methods],metric)
        save(num,slug,title,8,data,draw,[RUNS],title+' trên cùng query HDFS final.','LA-MP cải thiện chỉ số này ở 20/20 cặp seed. Các seed khảo sát biến thiên support, không phải biến thiên do retraining encoder.')
    if allowed(13):
        d,axis,Y=frame('Độ ổn định Binary F1','Boxplot trên 20 seed support; whisker 1,5 × IQR','Binary F1',1.)
        x0,x1,y0,y1=axis;data=[]
        for j,m in enumerate(methods):
            values=np.array([float(r['binary_f1']) for r in runs if r['method']==m]);q1,med,q3=np.quantile(values,[.25,.5,.75]);iqr=q3-q1
            lo=float(min(v for v in values if v>=q1-1.5*iqr));hi=float(max(v for v in values if v<=q3+1.5*iqr));x=340+j*330
            d.line(x,Y(lo),x,Y(hi),COLORS[j],2);d.line(x-30,Y(lo),x+30,Y(lo));d.line(x-30,Y(hi),x+30,Y(hi));d.rect(x-75,Y(q3),150,Y(q1)-Y(q3),PALE[j],COLORS[j],2);d.line(x-75,Y(med),x+75,Y(med),COLORS[j],3)
            for i,v in enumerate(values):d.circle(x+(i%5-2)*10,Y(v),3.4,COLORS[j]);data.append({'method':m,'seed':1000+i,'binary_f1':float(v),'source':RUNS})
            d.text(x,y1+37,METHOD[m],22,anchor='middle')
        save(13,'stability_boxplot','Boxplot độ ổn định F1',8,data,d,[RUNS],'Phân bố Binary F1 qua 20 seed support của hai phương pháp.','LA-MP có F1 trung bình cao hơn nhưng SD cũng lớn hơn (0,0891 so với 0,0256). Cải thiện chất lượng trung bình không đồng nghĩa độ ổn định tốt hơn.')
    if allowed(14):
        ex=rows(R+'prototype_experiments_seed123/experiment_runs.csv');selected=[r for r in ex if r['selection']=='random' and r['method'] in methods];shots=sorted({int(r['shots']) for r in selected});data=[]
        for m in methods:
            for shot in shots:
                values=[float(r['f1']) for r in selected if r['method']==m and int(r['shots'])==shot]
                data.append({'method':m,'shots_per_class':shot,'n_seeds':len(values),'mean_f1':statistics.mean(values),'std_f1':statistics.stdev(values) if len(values)>1 else 0,'source':R+'prototype_experiments_seed123/experiment_runs.csv'})
        d=linechart('Ảnh hưởng số support samples','Development; selection=random; không trộn với final',shots,[(METHOD[m],[r['mean_f1'] for r in data if r['method']==m]) for m in methods],'Mean Binary F1',xtitle='Support samples / lớp')
        save(14,'support_samples','Ảnh hưởng số lượng support',4,data,d,[R+'prototype_experiments_seed123/experiment_runs.csv'],'Binary F1 theo số support samples mỗi lớp trên development.','Chỉ so sánh selection=random và hai phương pháp chính. Đây là development sweep phục vụ chọn protocol trước final, không phải chạy thêm trên HDFS final.')
    compat=read(E+'micro_compatibility_seed123.json')
    if allowed(15):
        data=[{'pool':pool,'normal':c['normal'],'anomaly':c['anomaly'],'source':E+'micro_compatibility_seed123.json'} for pool,c in compat['draft_counts'].items()]
        d=bars('Domain shift: tính khả thi của split pilot','Microservices pilot; phân nhóm độc lập; split chưa khóa',[r['pool'] for r in data],[(name,[r[key] for r in data]) for key,name in [('normal','Normal'),('anomaly','Anomaly')]],'Số trace')
        save(15,'domain_shift_split','Domain shift và thiếu lớp trong split',8,data,d,[E+'micro_compatibility_seed123.json'],'Phân bố lớp của bản chia thử pilot Microservices.','Development và evaluation thiếu Normal; support chỉ chứa anomaly database và không có Anomaly dài. Tensor đúng schema chưa chứng minh domain compatibility hoặc hiệu năng phát hiện.')
    if allowed(16):
        data=[]
        for variant,value in compat['tensor_variants'].items():
            c=value['counts'];data.append({'variant':variant,'key_oov_rate':c['key_oov']/c['key_total'],'template_fallback_rate':c['unseen_templates_events']/c['encoded_events'],'padding_rate':c['padding_events']/(compat['observations']*50),'char_oov_rate':'NOT_AVAILABLE_DENOMINATOR_ZERO','source':E+'micro_compatibility_seed123.json'})
        d=bars('OOV, padding và template fallback','14 trace / 62 event; tỷ lệ có mẫu số rõ ràng',[r['variant'].replace('catalog_','catalog ').replace('_',' ') for r in data],[(name,[r[key] for r in data]) for key,name in [('key_oov_rate','Key OOV'),('template_fallback_rate','Fallback'),('padding_rate','Padding')]],'Tỷ lệ',ymax=1.08)
        save(16,'oov_padding_fallback','Tỷ lệ OOV, padding và fallback',8,data,d,[E+'micro_compatibility_seed123.json'],'Tỷ lệ OOV key, template fallback và padding của ba biểu diễn pilot.','Catalog positional giảm key OOV từ 58/58 xuống 0/58; 638/700 vị trí vẫn là padding. Không có mẫu số character OOV. Giảm OOV chưa đủ để mở MeCoLog scoring.')
    if allowed(17):
        counts=read(E+'elk_verification.json')['service_counts'];data=[{'service':k,'log_count':v,'source':E+'elk_verification.json'} for k,v in counts.items()]
        d=bars('Phân bố log theo Microservice','Snapshot kiểm chứng ELK đã lưu; n='+str(sum(counts.values())),list(counts),[('Log',[counts[k] for k in counts])],'Số log')
        save(17,'logs_by_microservice','Phân bố log theo Microservice',6,data,d,[E+'elk_verification.json'],'Số log User, Product và Order trong snapshot kiểm chứng ELK.','Snapshot có 178 User, 49 Product và 43 Order log. Đây là phạm vi phép kiểm chứng đã lưu, không mô tả lưu lượng sản xuất hoặc toàn bộ workspace.')
    llm=rows('report_assets/evidence/llm_development_results.csv');llms=rows('report_assets/evidence/llm_development_summary.csv')
    contexts=read('report_assets/evidence/context_pair_stats.json')
    if allowed(18):
        caseids=sorted({r['case_id'] for r in contexts});data=[{'case_id':r['case_id'],'mode':r['mode'],'event_count':r['event_count'],'source':r['source']} for r in contexts]
        d=linechart('Single-service và Cross-service Context','Số event đầu vào cho 10 cặp case; cùng cutoff',list(range(1,11)),[(name,[next(r['event_count'] for r in data if r['case_id']==case and r['mode']==mode) for case in caseids]) for mode,name in [('single_service','Single'),('cross_service','Cross')]],'Số event',ymax=max(r['event_count'] for r in data)+1,xtitle='Case ID (01–10)')
        save(18,'context_coverage','Độ bao phủ Single / Cross context',7,data,d,[r['source'] for r in data],'Số event trong từng cặp context Single-service và Cross-service.','Cross bổ sung log các service cùng trace; việc có nhiều event hơn không tự chứng minh RCA đúng. Completeness trong cohort vẫn là Single UNKNOWN và Cross PARTIAL.')
    if allowed(19):
        data=[{'mode':r['mode'],'analyzed':int(r['analyzed']),'insufficient':int(r['insufficient']),'n':int(r['n']),'source':LLM+'results/*.json'} for r in llms]
        d=bars('Trạng thái đầu ra LLM Single / Cross','Development v4; VALID_OUTPUT 20/20; chưa chấm RCA',['Single','Cross'],[('ANALYZED',[r['analyzed'] for r in data]),('INSUFFICIENT',[r['insufficient'] for r in data])],'Số output',ymax=10)
        save(19,'llm_analysis_status','Trạng thái phân tích LLM',8,data,d,[r['source'] for r in llm],'Số đầu ra ANALYZED và INSUFFICIENT_EVIDENCE của 10 cặp development.','Cross ANALYZED 6/10, Single 2/10; đây là tỷ lệ model đưa ra phân tích. Nhãn vẫn DERIVED_UNVERIFIED nên không được gọi là Root Cause Accuracy.',status='LIVE_OUTPUT_SAVED; DEVELOPMENT_NOT_BLIND; NOT_INDEPENDENTLY_SCORED')
    if allowed(20):
        data=[{'suite':'Stage 9.6','pass':284,'skip':10,'source':T+'docs/STAGE_9_6_INCIDENT_MANAGEMENT.md'},{'suite':'Stage 9.7 offline','pass':303,'skip':10,'source':T+'docs/STAGE_9_7_READINESS.md'},{'suite':'Pipeline regression','pass':247,'skip':None,'source':T+'docs/AUTOMATIC_PIPELINE_EVALUATION.md'}]
        d=bars('Kết quả kiểm thử được tài liệu ghi nhận','Các suite chồng lấn; không cộng tổng; không chạy lại',['9.6','9.7 offline','Pipeline'],[('PASS',[r['pass'] for r in data]),('SKIP',[r['skip'] for r in data])],'Số test',foot='Pipeline: skip không được báo cáo riêng; biểu đồ chỉ ghi PASS cho suite này.')
        # Avoid turning an unreported skip count into a measured zero.
        data[-1]['skip']='NOT_REPORTED'
        save(20,'documented_tests','Thống kê kiểm thử theo campaign',8,data,d,[r['source'] for r in data],'Số test PASS và SKIP theo các báo cáo lịch sử có phạm vi chồng lấn.','Stage 9.6 ghi 284 PASS/10 SKIP; Stage 9.7 thêm 19 preflight PASS; pipeline ghi 247 PASS. Không cộng các campaign thành số test duy nhất. Skip của pipeline không được báo cáo riêng.',status='DOCUMENTED_HISTORICAL_RESULTS; NOT_RERUN')
    if allowed(21):
        data=[{'mode':r['mode'],'median_final_attempt_latency_ms':float(r['median_final_attempt_ms']),'source':LLM+'results/*.json'} for r in llms]
        d=bars('Latency LLM của lần gọi cuối hợp lệ','Median của 10 slot / mode; không bao gồm retry và chờ',['Single','Cross'],[('Median ms',[r['median_final_attempt_latency_ms'] for r in data])],'ms')
        save(21,'llm_latency','Latency LLM Single / Cross',8,data,d,[r['source'] for r in llm],'Trung vị latency của attempt cuối hợp lệ trong 10 cặp development.','Single 3.212,57 ms và Cross 3.681,42 ms. Kết quả bỏ thời gian retry nên không dùng làm latency toàn slot hoặc E2E; run có 25 attempts và 5 retries.')
    if allowed(22):
        data=[{'mode':r['mode'],'input_tokens':int(r['input_tokens']),'output_tokens':int(r['output_tokens']),'coverage':'final valid outputs only','source':LLM+'results/*.json'} for r in llms]
        d=bars('Token của các đầu ra hợp lệ','Tổng 10 slot / mode; tách input và output',['Single','Cross'],[('Input',[r['input_tokens'] for r in data]),('Output',[r['output_tokens'] for r in data])],'Số token')
        save(22,'llm_tokens','Token LLM Single / Cross',8,data,d,[r['source'] for r in llm],'Tổng input/output token của 20 output hợp lệ trong run development.','Cross dùng 10.152 input và 9.256 output token; Single dùng 7.656 và 7.270. Phạm vi này không khẳng định tổng billing của mọi attempt. estimated_cost không được lưu nên chi phí là NOT_AVAILABLE.')
    pipeline=read(E+'pipeline_evaluation_001/summary.json');faults=[r for r in pipeline['cases'] if r['scenario']!='normal']
    if allowed(23):
        data=[{'scenario':r['scenario'],'detection_match':int(r['detection_matches']),'incident_count':r['incident_count'],'valid_report':int(r['analysis_valid']),'source':E+'pipeline_evaluation_001/summary.json'} for r in pipeline['cases']]
        d=bars('Kết quả pipeline tự động theo ca','Local live: 1 Normal + 4 fault; một trace cho mỗi ca',[r['scenario'] for r in data],[('Detection match',[r['detection_match'] for r in data]),('Incident',[r['incident_count'] for r in data]),('Valid report',[r['valid_report'] for r in data])],'Count / case',ymax=1.2)
        save(23,'system_e2e_outcomes','Kết quả hệ thống tổng thể',8,data,d,[E+'pipeline_evaluation_001/summary.json',E+'pipeline_evaluation_001/results.json'],'Kết quả Detection, Incident và báo cáo hợp lệ theo năm ca live local.','Detection khớp kỳ vọng 5/5 trace; bốn fault có bốn incident và bốn báo cáo hợp lệ, Normal không tạo incident. Đây là kiểm chứng kỹ thuật mẫu nhỏ; chưa phải ước lượng accuracy tổng quát.')
    if allowed(24):
        keys=['completion_to_detection_ms','completion_to_incident_ms','completion_to_report_ms']
        data=[{'scenario':r['scenario'],**{k:r[k]/1000 for k in keys},'source':E+'pipeline_evaluation_001/summary.json'} for r in faults]
        d=bars('Các chặng latency của pipeline','Từ log Order hoàn tất tới bản ghi được lưu',[r['scenario'] for r in data],[(name,[r[key] for r in data]) for key,name in zip(keys,['Detection','Incident','Report'])],'Giây',ymax=55)
        save(24,'pipeline_latency','Latency hệ thống tổng thể',8,data,d,[E+'pipeline_evaluation_001/summary.json'],'Thời gian từ Order completion đến Detection, Incident và Workflow Result trong bốn ca fault.','Report được lưu sau khoảng 28,87–45,49 s. Thời gian bao gồm ingestion, polling, quiet period và hàng đợi; clock chưa được hiệu chuẩn riêng. Mỗi scenario chỉ có một quan sát.')
    if allowed(25):
        selected=['elasticsearch','n8n','gemini-analysis','detection-service','monitoring-worker'];data=[]
        for key in selected:
            full=next(k for k in pipeline['resource_samples'] if k==f'thesis-log-anomaly-{key}-1');row=pipeline['resource_samples'][full]
            data.append({'container':key,'max_sampled_mib':row['max_sampled_mib'],'max_sampled_cpu_percent':row['max_sampled_cpu_percent'],'source':E+'pipeline_evaluation_001/summary.json'})
        d=bars('Tài nguyên pipeline lấy mẫu','Giá trị RAM lớn nhất trong 6 snapshot docker stats',[r['container'].replace('-',' ') for r in data],[('RAM MiB',[r['max_sampled_mib'] for r in data])],'MiB',ymax=1400,foot='Không phải peak RAM liên tục; Kibana tạm dừng trong đợt đo.')
        save(25,'sampled_resource_usage','Tài nguyên hệ thống lấy mẫu',8,data,d,[E+'pipeline_evaluation_001/summary.json'],'RAM lớn nhất trong các mẫu tài nguyên đã lưu của năm container được chọn.','Elasticsearch và n8n chiếm phần lớn RAM lấy mẫu. Các snapshot rời rạc có thể bỏ lỡ peak CPU/RAM; số đo không phải giới hạn tối đa của hệ thống.')
    if only is None:
        dump('evidence/charts_catalog.json',FIGURES)
        missing=[{'requested':'Root Cause Accuracy LLM Single/Cross','status':'NOT_AVAILABLE','reason':'Reference labels DERIVED_UNVERIFIED; chưa có independent review/scoring.'},{'requested':'Evidence Support Rate','status':'NOT_AVAILABLE','reason':'Chưa có claim-level human scoring.'},{'requested':'Unsupported Claim Rate','status':'NOT_AVAILABLE','reason':'Chưa có claim-level human scoring.'},{'requested':'Chi phí LLM thực trả','status':'NOT_AVAILABLE','reason':'estimated_cost=null; thiếu billing receipt/pricing snapshot cho mọi attempt.'},{'requested':'Stage 9.7 campaign đầy đủ','status':'NOT_TESTED_LIVE','reason':'Campaign cũ PREPARATION_ONLY; đợt pipeline_evaluation_001 là campaign riêng.'},{'requested':'ROC curve từ AUC tổng hợp','status':'NOT_GENERATED','reason':'Không suy ROC curve từ một AUC; C05 chỉ vẽ AUC/AP.'}]
        dump('charts/NOT_AVAILABLE.json',missing)
        put('charts/NOT_AVAILABLE.md','# Biểu đồ không đủ bằng chứng\n\n'+mdtable(missing))
    print('Created',len(FIGURES),'charts.')
if __name__=='__main__':build()
