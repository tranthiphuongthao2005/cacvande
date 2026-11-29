"""Local-only packaging, readability polish, complete ERD source and verification metadata."""
from common import *
from collections import defaultdict
import shutil, zipfile, ast

def prose(s):
    # Only prose (never code fences or inline code) is touched. No source/data edits.
    replacements={
     'readonly':'read-only','phầntrăm':'phần trăm','điểmphần':'điểm phần','biểuđồ':'biểu đồ','biểu đồvà':'biểu đồ và',
     'sơđồ':'sơ đồ','ERDbổsung':'ERD bổ sung','ảnhsẵn có':'ảnh sẵn có','ảnhchụp':'ảnh chụp','thủcông':'thủ công',
     'tài nguyênnày':'tài nguyên này','sốliệu':'số liệu','yêucầu':'yêu cầu','hiệncó':'hiện có','độc lậpđã':'độc lập đã',
     'datasetđộc':'dataset độc','dữliệu':'dữ liệu','khôngchạy':'không chạy','không tựchạy':'không tự chạy','khônggọi':'không gọi',
     'sourceprotocol':'source protocol','vàsource':'và source','vàsource mapping':'và source mapping','phạmvi':'phạm vi',
     'giớihạn':'giới hạn','vàgiớihạn':'và giới hạn','chi tiếttrong':'chi tiết trong','cácràngbuộc':'các ràng buộc',
     'ràngbuộc':'ràng buộc','benchmarkSummary':'benchmark summary','BenchmarkSummary':'BENCHMARK_SUMMARY.md',
     'sourcecode':'source code','phaseSnapshot':'phase snapshot','theo thờiđiểm':'theo thời điểm','scientificreport':'scientific report',
     'sourcekhông':'source không','qualityscoređộc':'quality score độc','độc lậpđộc':'độc lập độc','bằng chứngthật':'bằng chứng thật',
     'ContextPackageMATCHED':'Context Package MATCHED','reportshợp lệ':'reports hợp lệ','reporthợp lệ':'report hợp lệ',
     'báocáo':'báo cáo','cówarningreview':'có warning review','snapshotpartial':'snapshot partial',
     'paddingvịtrí':'vị trí padding','paddingvị trí':'vị trí padding','HDFSreplay':'HDFS replay','Catalogpositional':'Catalog positional',
     'giảmkeyOOV':'giảm key OOV','keyOOV':'key OOV','input/output':'input/output','toàn model':'toàn model',
     'FinalSingle':'Final Single','SingleANALYZED':'Single ANALYZED','CrossANALYZED':'Cross ANALYZED',
     'Singleinput':'Single input','Crossinput':'Cross input','Medianlatencyattemptcuối':'Trung vị latency attempt cuối',
     'latencyattemptcuối':'latency attempt cuối','medianlatency':'median latency','LLMscoring':'LLM scoring',
     'MeCoLogscoringlive':'MeCoLog scoring live','MeCoLogscoring':'MeCoLog scoring',
     'suspectedservicekhớpnhãnscenario':'suspected service khớp nhãn scenario','suspectedservice':'suspected service',
     'Productgâychậm':'Product gây chậm','Ordercompletion':'Order completion','rootservice':'root service',
     'service-match':'service-match','scriptthuầnđọcartifact':'script thuần đọc artifact','ảnhgốcbyte-identical':'ảnh gốc byte-identical',
     'inputEvent':'inputEvent','maxoutput':'max output','maxcalls':'max calls','plannedfaults':'planned faults',
     'faultplanned':'fault planned','faultsplanned':'faults planned','fault executions':'fault executions',
     'support40':'support 40','query200':'query 200','stage9':'Stage 9','planhash':'plan hash',
     'full Stage9':'full Stage 9','Stage9':'Stage 9','isolatedcampaign':'isolated campaign','businesscases':'business cases',
     'businessca':'business ca','formalprotocolBLOCKED':'formal protocol BLOCKED','referenceDERIVED_UNVERIFIED':'reference DERIVED_UNVERIFIED',
     'providerfailure':'provider failure','clockuncalibrated':'clock chưa hiệu chuẩn','clock/API':'clock/API',
     'resource liên tục':'resource liên tục','continuouspeak':'continuous peak','snapshot đãlưu':'snapshot đã lưu',
     'đãlưu':'đã lưu','đãchọn':'đã chọn','đãcho':'đã cho','đãchạy':'đã chạy','đãđăngnhập':'đã đăng nhập',
     'đangchạy':'đang chạy','đãdừng':'đã dừng','chạylại':'chạy lại','chụplại':'chụp lại','chụplạikhi':'chụp lại khi',
     'khóaformal':'khóa formal','formalbenchmark':'formal benchmark','independently_verified0':'independently_verified 0',
     'ảnhgốcđãchọn':'ảnh gốc đã chọn','compilerXeLaTeX':'compiler XeLaTeX','vectorPDF':'vector PDF','PNG300DPI':'PNG 300 DPI',
     'cácbảnglongtable':'các bảng longtable','pseudocode,côngthức':'pseudocode, công thức','côngthức':'công thức',
     'integrityvàgiới hạn':'integrity và giới hạn','kiểmtrahash':'kiểm tra hash','Kiểmtrahashbộassetkhôngxóacácmismatchcủanguồncũ':'Kiểm tra hash bộ asset không xóa các mismatch của nguồn cũ',
     'Khôngpublish,commit,pushhoặcthayđổihệthốngtrongnhiệmvụnày':'Không publish, commit, push hoặc thay đổi hệ thống trong nhiệm vụ này',
     'khôngkhớp':'không khớp','testhệthống':'test hệ thống','nạpcheckpoint':'nạp checkpoint','checkpoint/forward':'checkpoint/forward',
     'từngfile':'từng file','có sẵntrong':'có sẵn trong','tại chỗ':'tại chỗ','hiện0':'hiện 0',
     'MởParamAwareEncoderLayer.forward vàModel.encode':'Mở ParamAwareEncoderLayer.forward và Model.encode',
     'trướcRoPE':'trước RoPE','khôngtriggeranalyze/workflow':'không trigger analyze/workflow',
     'tựđưaURLđoán':'tự đưa URL đoán','chỉkhiuser':'chỉ khi user','repositoryGitHubđúngremote':'repository GitHub đúng remote',
     'historycommits':'history commits','khôngcommit/push':'không commit/push','source mappingnếu':'source mapping nếu',
     'khônghiện':'không hiện','thờiđiểm':'thời điểm','bấtthường':'bất thường','điều kiệnđủ':'điều kiện đủ'
    }
    for a,b in sorted(replacements.items(),key=lambda v:-len(v[0])):s=s.replace(a,b)
    s=re.sub(r'(?<=[^\W\d_])(?=\d)',' ',s)
    s=re.sub(r'(?<=\d)(?=[^\W\d_])',' ',s)
    s=re.sub(r'(?<=[a-z])(?=[A-Z]{2,})',' ',s)
    for v in ['v1','v4','F1','E2E','PCG64']:
        s=re.sub(r'\b'+'\s*'.join(v)+r'\b',v,s)
    s=re.sub(r'\b([CDTASR])\s+(\d{2})\b',r'\1\2',s)
    s=re.sub(r',(?=[^\W\d_])',', ',s)
    s=s.replace('→',' → ')
    more={'giờAsia':'giờ Asia','mụcảnh':'mục ảnh','chụpthủ':'chụp thủ','cônghướngdẫn':'công hướng dẫn',
      'vàảnh':'và ảnh','vàreplay':'và replay','restartgiữ':'restart giữ','outputs':'outputs','validoutputs':'valid outputs',
      'quality RCA':'quality RCA','cóquality':'có quality','UCRđộc':'UCR độc','Xemcác':'Xem các','buộcchi':'buộc chi',
      'BENCHMARK_SUMMARY.mdvàT':'BENCHMARK_SUMMARY.md và T','cónumpy':'có numpy','cầnDocker':'cần Docker',
      'researchintegrity':'research integrity','metricskhông':'metrics không','rerunfinal':'rerun final',
      'Chi tiếtphạm':'Chi tiết phạm','viđọcở':'vi đọc ở','vàbib':'và bib','cặpseed':'cặp seed','APIattempts':'API attempts',
      'vàCross':'và Cross','billingcost':'billing cost','chọnOrder':'chọn Order','khiProduct':'khi Product',
      'GiữVALIDATION_FAILED':'Giữ VALIDATION_FAILED','n8 n':'n8n','runtimes sẵn có':'runtimes sẵn có',
      'Mởcollection':'Mở collection','CóPostman':'Có Postman','khôngSend':'không Send','dùnghistory':'dùng history',
      'khôngnhấn':'không nhấn','mởreference':'mở reference','ProviderGemini':'Provider Gemini','khôngtrigger':'không trigger',
      'Khôngtrigger':'Không trigger','đợtautomatic':'đợt automatic','khôngAPI':'không API','APIkey':'API key',
      'ProductionWebhook':'Production Webhook','n8nđã':'n8n đã','dockerđã':'docker đã','Dockerđã':'Docker đã',
      'không bấmStart':'không bấm Start','thì dùngdocsảnhlịch sử':'thì dùng ảnh/tài liệu lịch sử',
      'nhãn lab2':'nhãn lab 2','nhiệmvụ':'nhiệm vụ','tổnghợp':'tổng hợp','công bốđầyđủ':'công bố đầy đủ'}
    for a,b in more.items():s=s.replace(a,b)
    s=re.sub(r' {2,}',' ',s)
    s=s.replace('ddof 1','ddof=1').replace('ddof 1','ddof=1')
    return s

def polish_markdown():
    targets=[OUT/'README.md',OUT/'SCREENSHOT_GUIDE.md',OUT/'BENCHMARK_SUMMARY.md',OUT/'FIGURE_INDEX.md',OUT/'MISSING_EVIDENCE.md']
    targets+=list((OUT/'chapters').glob('*.md'))+list((OUT/'algorithms').glob('*.md'))
    for p in targets:
        content=p.read_text(encoding='utf-8');result=[];fence=False;math=False
        for line in content.splitlines():
            if line.startswith('```'):fence=not fence;result.append(line);continue
            if fence or '$$' in line or line.startswith('|'):result.append(line);continue
            pieces=re.split(r'(`[^`]+`)',line)
            result.append(''.join(piece if piece.startswith('`') else prose(piece) for piece in pieces))
        p.write_text('\n'.join(result)+'\n',encoding='utf-8')
    # Regenerate collected prose after the individual chapter files are polished.
    chapters=sorted((OUT/'chapters').glob('chapter*.md'))
    put('REPORT_CONTENT.md','# Bộ nội dung phục vụ báo cáo\n\n'+''.join(f'- [Chương {i+1}](chapters/{p.name})\n' for i,p in enumerate(chapters))+'\n'+('\n\n---\n\n'.join(p.read_text(encoding='utf-8') for p in chapters)))

def complete_erd_source():
    blocks=read('report_assets/evidence/sql_schema.json');mmd=['erDiagram'];rel=[];entities=[]
    for b in blocks:
        src=Path(b['path']).stem
        for match in re.finditer(r'CREATE\s+TABLE\s+IF\s+NOT\s+EXISTS\s+(\w+)\s*\(',b['sql'],re.I):
            name=match.group(1);start=match.end();i=start;depth=1
            while depth and i<len(b['sql']):
                if b['sql'][i]=='(':depth+=1
                elif b['sql'][i]==')':depth-=1
                i+=1
            body=b['sql'][start:i-1];cols=[];piece='';dep=0
            for ch in body+',':
                if ch=='(':dep+=1
                elif ch==')':dep-=1
                if ch==',' and dep==0:cols.append(piece.strip());piece=''
                else:piece+=ch
            for db in ['users','products','orders'] if name=='records' and src=='storage' else ['pg' if src=='storage' else 'incident' if src in {'incident_store','scenario_incident_store'} else 'producer' if src=='producer_accounting' else 'monitoring']:
                entity=f'{db}_{name}';mmd.append('  '+entity+' {')
                for col in cols:
                    tok=col.split()
                    if not tok or tok[0].upper() in {'PRIMARY','UNIQUE','CHECK','FOREIGN','CONSTRAINT'}:continue
                    typename=re.sub('[^A-Za-z0-9_]','',tok[1]) if len(tok)>1 else 'text'
                    flags=' PK' if 'PRIMARY KEY' in col.upper() else ' FK' if 'REFERENCES' in col.upper() else ''
                    mmd.append(f'    {typename} {tok[0]}{flags}')
                    target=re.search(r'REFERENCES\s+(\w+)',col,re.I)
                    if target:rel.append((f'{db}_{target[1]}',entity,tok[0]))
                mmd.append('  }');entities.append({'entity':entity,'source':b['path'],'range':f'{b["start"]}-{b["end"]}'})
    for a,b,k in rel:mmd.append(f'  {a} ||--o{{ {b} : "{k} FK"')
    put('diagrams/database_schema_complete.mmd','\n'.join(mmd)+'\n')
    dump('evidence/database_entities.json',entities)
    put('diagrams/database_schema_complete.md','# ERD nguồn đầy đủ\n\nMermaid source liệt kê '+str(len(entities))+' entity vật lý từ 31 CREATE TABLE declaration, trong đó records được dùng ở ba PostgreSQL database. Các cạnh chỉ là REFERENCES có trong SQL; trường tham chiếu logic không tự chuyển thành FK.\n\nKhóa composite/UNIQUE/CHECK và view/trigger được giữ đầy đủ trong evidence/schema_complete.sql và T14. Không thực thi file SQL này vì chứa schema của database riêng và placeholder trigger. Diagram D13 là overview; D30–D33 là các panel đọc trên A4. database_schema_complete.mmd là nguồn chỉnh sửa phụ trợ, chưa render PNG/PDF vì toàn schema trên một trang A4 sẽ không đọc được.\n')

def add_test_sources():
    # Per-file evidence, explicitly source presence rather than inferred test PASS.
    tests=read('report_assets/evidence/test_source_inventory.json')
    put('evidence/TEST_MODULE_STATUS.md','# Bằng chứng theo file test\n\nTồn tại test source không xác nhận test đã chạy. Các báo cáo campaign đã lưu ở T25; khi thiếu breakdown theo file thì giữ NOT_AVAILABLE_PER_FILE, không phân bổ tổng PASS cho từng module.\n\n'+mdtable([{'File test':r['path'],'Số function test (AST)':r['test_functions'],'Kết quả từng file':'NOT_AVAILABLE_PER_FILE','Lượt này':'NOT_EXECUTED'} for r in tests]))

def package_overleaf():
    dest=OUT/'OVERLEAF_PACKAGE.zip'
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for folder in ['diagrams','charts','tables','algorithms','latex','screenshots']:
            for p in sorted((OUT/folder).glob('*')):
                if p.is_file() and (p.suffix in {'.pdf','.tex','.bib'} or (folder=='screenshots' and p.suffix in {'.jpg','.png'})):
                    z.write(p,p.relative_to(OUT).as_posix())
        z.writestr('README_OVERLEAF.txt','Compile latex/example_main.tex with XeLaTeX. Paths assume this ZIP content at project root. No system code, datasets or secrets included. Check latex/README.md in the full asset folder for integration guidance.\n')
    print('Packaged OVERLEAF_PACKAGE.zip',dest.stat().st_size,'bytes')

def main():
    polish_markdown();complete_erd_source();add_test_sources();package_overleaf()
if __name__=='__main__':main()
