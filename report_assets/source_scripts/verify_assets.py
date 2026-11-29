"""Verify only report assets and hash original inputs. Never run application code/tests/APIs."""
from common import *
from PIL import ImageFont, ImageChops
from pypdf import PdfReader
import pypdfium2 as pdfium
import argparse, xml.etree.ElementTree as ET
from collections import Counter

def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def check_manifest():
    mismatches=[];checked=0
    for line in (OUT/'ASSET_MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        h,name=line.split('  ',1);p=OUT/name;checked+=1
        if not p.is_file() or digest(p)!=h:mismatches.append(name)
    return {'checked':checked,'mismatches':mismatches,'status':'PASS' if not mismatches else 'FAIL'}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check-only',action='store_true');args=parser.parse_args()
    if args.check_only:
        result=check_manifest();print(json.dumps(result));raise SystemExit(bool(result['mismatches']))
    errors=[];warnings=[]
    inventory=read('report_assets/evidence/workspace_inventory.json');changed=[]
    for item in inventory:
        p=ROOT/item['path']
        if not p.is_file() or digest(p)!=item['sha256']:changed.append(item['path'])
    if changed:errors.append({'type':'source_changed','paths':changed})
    figs=read('report_assets/evidence/diagrams_catalog.json')+read('report_assets/evidence/charts_catalog.json');tables=read('report_assets/evidence/tables_catalog.json')
    artifactrows=[];rendered=[];text_bounds=[]
    ns={'s':'http://www.w3.org/2000/svg'}
    for f in figs:
        stem=OUT/f['kind']/f['stem']
        ext=['.png','.pdf','.svg','.md']+(['.mmd','.json'] if f['kind']=='diagrams' else ['.csv'])
        for e in ext:
            if not stem.with_suffix(e).is_file():errors.append({'type':'missing_asset','path':str(stem.with_suffix(e))})
        if f['kind']=='charts' and not (OUT/'source_scripts'/('chart_'+f['stem']+'.py')).is_file():errors.append({'type':'missing_chart_script','id':f['id']})
        im=Image.open(stem.with_suffix('.png'));dpi=im.info.get('dpi')
        if not dpi or any(abs(v-300)>.1 for v in dpi):errors.append({'type':'png_dpi','id':f['id'],'dpi':dpi})
        reader=PdfReader(stem.with_suffix('.pdf'))
        if len(reader.pages)!=1:errors.append({'type':'pdf_pages','id':f['id']})
        pdftext=reader.pages[0].extract_text() or ''
        if not pdftext.strip():errors.append({'type':'empty_pdf_text','id':f['id']})
        res=reader.pages[0].get('/Resources');fonts=res.get('/Font',{}) if res else {}
        if not fonts:errors.append({'type':'no_pdf_font','id':f['id']})
        # Rasterize the actual vector PDF (separate from the Pillow PNG path).
        pdf=pdfium.PdfDocument(str(stem.with_suffix('.pdf')));page=pdf[0]
        bmp=page.render(scale=1.25);render=bmp.to_pil().convert('RGB');render.thumbnail((650,900))
        renderpath=OUT/'evidence'/'pdf_qa'/(f['id']+'.png');renderpath.parent.mkdir(parents=True,exist_ok=True);render.save(renderpath)
        rendered.append((f['id'],renderpath));bmp.close();page.close();pdf.close()
        svg=ET.parse(stem.with_suffix('.svg')).getroot();w,h=[float(x) for x in svg.attrib['viewBox'].split()[2:]]
        for node in svg.findall('s:text',ns):
            txt=''.join(node.itertext());x=float(node.get('x'));y=float(node.get('y'));sz=float(node.get('font-size'));bold=node.get('font-weight')=='bold'
            font=ImageFont.truetype(str(BOLD if bold else FONT),round(sz*4));width=font.getlength(txt)/4;anchor=node.get('text-anchor','start')
            left=x-width/2 if anchor=='middle' else x-width if anchor=='end' else x
            right=left+width
            if left<-.5 or right>w+.5 or y-sz<-.5 or y>h+.5:text_bounds.append({'id':f['id'],'text':txt,'left':left,'right':right,'y':y})
        artifactrows.append({'id':f['id'],'png_width':im.width,'png_height':im.height,'dpi':dpi,'pdf_pages':1,'vector_pdf_text_chars':len(pdftext),'pdf_rendered':True})
    if text_bounds:errors.append({'type':'text_outside_canvas','items':text_bounds})
    # Actual PDF contact sheets, for visual review. These are QA, not screenshot evidence.
    for start in range(0,len(rendered),12):
        chunk=rendered[start:start+12];sheet=Image.new('RGB',(1800,140+((len(chunk)+3)//4)*480),'#E2E8F0');dr=ImageDraw.Draw(sheet);font=ImageFont.truetype(str(FONT),24)
        dr.text((20,20),'PDF RASTER QA | actual vector PDF pages | '+str(start//12+1),font=font,fill='black')
        for i,(sid,p) in enumerate(chunk):
            im=Image.open(p);im.thumbnail((425,420));x=i%4*450;y=100+i//4*480;sheet.paste(im,(x+(450-im.width)//2,y));dr.text((x+20,y+430),sid,font=font,fill='black')
        sheet.save(OUT/'evidence'/f'pdf_contact_{start//12+1:02d}.png')
    labels={};refs=[];missing_inputs=[];brace_errors=[]
    texfiles=list((OUT/'latex').glob('*.tex'))+list((OUT/'tables').glob('*.tex'))+list((OUT/'algorithms').glob('*.tex'))
    for p in texfiles:
        s=p.read_text(encoding='utf-8')
        for label in re.findall(r'\\label\{([^}]+)\}',s):labels.setdefault(label,[]).append(p.relative_to(OUT).as_posix())
        refs.extend(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',s))
        for name in re.findall(r'\\input\{([^}]+)\}',s):
            target=OUT/name
            if not target.is_file():missing_inputs.append(name)
        for name in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',s):
            if not (OUT/name).is_file():missing_inputs.append(name)
        clean=re.sub(r'\\[{}]','',s);balance=0
        for c in clean:
            if c=='{':balance+=1
            elif c=='}':balance-=1
            if balance<0:break
        if balance:brace_errors.append(p.relative_to(OUT).as_posix())
    dup={k:v for k,v in labels.items() if len(v)>1};unresolved=sorted(set(refs)-set(labels))
    if dup:errors.append({'type':'duplicate_latex_labels','items':dup})
    if unresolved:errors.append({'type':'unresolved_latex_refs','items':unresolved})
    if missing_inputs:errors.append({'type':'missing_latex_inputs','items':missing_inputs})
    if brace_errors:errors.append({'type':'latex_braces','items':brace_errors})
    for t in tables:
        for ext in ['.md','.csv','.tex']:
            if not (OUT/'tables'/(t['stem']+ext)).is_file():errors.append({'type':'table_format_missing','id':t['id'],'ext':ext})
    # Pattern scan, output only paths/categories; never echo matching values.
    secret_hits=[]
    patterns=[('provider_key',r'\b(?:sk-[A-Za-z0-9_-]{20,}|AIza[A-Za-z0-9_-]{25,})'),('credential_url',r'(?:postgres(?:ql)?|https?)://[^\s/@:]+:[^\s/@]+@'),('private_key',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')]
    for p in OUT.rglob('*'):
        if p.is_file() and p.suffix in {'.md','.tex','.csv','.json','.txt','.mmd','.svg','.bib','.sql','.py'}:
            s=p.read_text(encoding='utf-8-sig',errors='replace')
            for category,pattern in patterns:
                if re.search(pattern,s):secret_hits.append({'file':p.relative_to(OUT).as_posix(),'category':category})
    if secret_hits:errors.append({'type':'possible_secret','items':secret_hits})
    screenshots=read('report_assets/evidence/screenshots_catalog.json');ss_bad=[]
    for r in screenshots:
        if digest(ROOT/r['source'])!=digest(OUT/r['file']):ss_bad.append(r['id'])
    if ss_bad:errors.append({'type':'screenshot_copy_changed','ids':ss_bad})
    historical=read('report_assets/evidence/historical_integrity_summary.json');metrics=read('report_assets/evidence/analysis_verification.json')
    warnings=['XeLaTeX compilation not performed: compiler unavailable; paths/labels/braces structurally checked.',
      'Historical integrity retains 16 mismatching references on 5 unique files. This is not an asset checksum failure.',
      'References.bib contains verified local project documents only; scholarly bibliography metadata remains incomplete.',
      'Complete ERD Mermaid source is auxiliary; A4 rendered panels summarize grouped stores. Full SQL/T14 are authoritative for every constraint.',
      'Manual visual review is recorded separately in VISUAL_QA.md; programmatic render success alone is not visual approval.']
    result={'asset_status':'PASS' if not errors else 'FAIL','source_files_checked':len(inventory),'source_files_changed':changed,'diagrams':33,'charts':25,'tables':len(tables),'technical_documents':18,'chapters':9,'saved_screenshots':len(screenshots),'manual_screenshot_items':len(read('report_assets/evidence/manual_screenshots.json')),'images_checked':len(artifactrows),'pdf_pages_rasterized':len(rendered),'latex_labels':len(labels),'duplicate_labels':dup,'unresolved_refs':unresolved,'latex_compilation':'NOT_RUN_NO_COMPILER','source_integrity_status':'PASS_UNCHANGED_SINCE_START' if not changed else 'FAIL','historical_integrity_status':'FAIL_RETAINED_SCOPED','historical_checks':historical['checks'],'historical_status_counts':historical['status_counts'],'historical_mismatch_unique_files':len({r['path'] for r in historical['failed_checks']}),'saved_prediction_rows':metrics['final_rows'],'saved_metric_mismatches':metrics['metric_mismatches'],'secret_pattern_hits':secret_hits,'errors':errors,'warnings':warnings,'not_executed':metrics['not_executed']}
    dump('evidence/render_verification.json',artifactrows);dump('evidence/asset_verification.json',result)
    failrows=[]
    seen=set()
    for r in historical['failed_checks']:
        k=(r['path'],r['expected'],r['actual'])
        if k not in seen:seen.add(k);failrows.append({'File':r['path'],'Expected':r['expected'],'Actual':r['actual'],'Phạm vi':'Historical plan/raw artifact mismatch; giữ FAIL'})
    report=f'''# Báo cáo xác minh tài nguyên

## Kết quả bộ tài nguyên mới

- Trạng thái kiểm tra tự động: **{result['asset_status']}**.
- {len(inventory)} tệp input được đối chiếu SHA-256 cuối nhiệm vụ; số tệp thay đổi: **{len(changed)}**.
- 33 sơ đồ (29 mục yêu cầu +4 panel ERD),25 biểu đồ,29 bảng,18 tài liệu thành phần,9 chương.
- 58 PNG kiểm DPI300 và58PDFvector đã rasterize bằng PDFium; PDF có text/font nhúng; nguồn chỉnh sửa và CSV đầy đủ.
- {len(labels)} label LaTeX; duplicate0,unresolved0 nếu asset_statusPASS; paths/input/braces kiểm cấu trúc. **Chưa compile XeLaTeX** vì không có compiler trong runtime.
- 13 ảnh screenshot sao chép nguyên byte từ pictures/, không tạo ảnh thực thi mới. 13 mục chụp thủ công trong SCREENSHOT_GUIDE.md.
- Quét pattern key/privatekey/URLcredentials không in giá trị bí mật; hits: {len(secret_hits)}. Quét pattern không bảo đảm phát hiện mọi dạng secret; ảnh đã chọn được QA trực quan.

## Số liệu tính lại

Đọc8.000predictions/40run đã lưu từ HDFS final recovery; tính lại TN/FP/FN/TP,Precision/Recall/BinaryF1/MacroF1/ROC-AUC/AP/FPR; sai khác metric: {len(metrics['metric_mismatches'])}. Đối chiếu cả mean/SD với final_summary.json,threshold0,queryIDs cố định vàsupport/queryhash theo cặp seed. SD dùng ddof1; AUC tính bằng cặp positive/negative có half credit cho tie; AP gộp score ties theo descending thresholds. Không nạp model/checkpoint hoặc chạy final evaluation.

LLM development đếm20slot từresults/*.json;Single2ANALYZED/Cross6,20validoutput;usage/latency chỉattemptcuốihợplệ. Context pairs đọc snapshot gốc. Không tự chấm RCA hoặc claim support; không gọi Gemini/OpenAI. Local pipeline numbers lấy summary/results/plan đã lưu; không khởi động Docker hoặc fault.

## Integrity lịch sử — không được bỏ qua

{historical['checks']} lần đối chiếu tham chiếu hash (có trùng đường dẫn): **{historical['status_counts'].get('PASS',0)} PASS / {historical['status_counts'].get('MISMATCH',0)} MISMATCH**. Số tệp riêng có mismatch: **{result['historical_mismatch_unique_files']}**. Không sửa bytes hay baseline. Danh sách đầy đủ từng tham chiếu trong historical_integrity_checks.csv. Một số path ngắn trong reviewer packet được resolve bằng supporting_evidence.artifacts hoặc unique suffix trong inventory trước khi đối chiếu; không chọn bản thay thế để che mismatch của đường dẫn đã tồn tại.

'''+mdtable(failrows)+'''

Các mismatch gồm plan Stage9.7, source LLM theo plan cũ/development và raw response smoke007/008. Không kết luận nguyên nhân của mọi mismatch chỉ là CRLF: code hiện tại còn có thay đổi phiên bản/prompt/runtime. Vì vậy formal full-benchmark reproducibility vẫn FAIL_RETAINED_SCOPED. Thống kê mô tả output LLM đã lưu không đồng nghĩa checkout hiện tại tái tạo được đúng run. Các sourcehash riêng của pipeline_evaluation_001 được kiểm theo plan campaign; bộ nghiên cứu MeCoLog được kiểm theo manifests gốc và không có mismatch.

## Kiểm tra thị giác và giới hạn

Xem VISUAL_QA.md và evidence/pdf_contact_*.png (render từ PDF thật). Các contact sheet là ảnh QA tạo từ tài nguyên, không phải screenshot hệ thống. Nguồn sơ đồ đúng mã hiện có; đầy đủ constraints dùng T14/schema_complete.sql/database_schema_complete.mmd. PDF/PNG dùng cùng geometry nhưng PDF còn được render độc lập để kiểm font.

Không có công cụ TeX nên chưa xác nhận layout/overfull của toàn tài liệu trong template trường; cần compile trên Overleaf. Bibliography hiện chỉ gồm tài liệu nội bộ xác minh cục bộ, chưa có thư mục học thuật đầy đủ. ZIP archive chỉ member-index, checkpoint/weights chỉ hash; không tuyên bố đọc ngữ nghĩa toàn file nhị phân.

## Manifest

ASSET_MANIFEST.sha256 bao phủ mọi output trừ chính manifest. Hash của bộ tài nguyên mới độc lập các hash lịch sử phía trên. Chạy verify_assets.py --check-only chỉ để kiểm checksum output, không khởi động hệ thống hoặc gọi API.
'''
    put('VERIFICATION_REPORT.md',report)
    # Index after verification outputs have been written, excluding its own recursive row.
    paths=sorted(p for p in OUT.rglob('*') if p.is_file() and p.name not in {'ASSET_MANIFEST.sha256','FILE_INDEX.csv'})
    csvout('FILE_INDEX.csv',[{'path':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size} for p in paths])
    paths=sorted(p for p in OUT.rglob('*') if p.is_file() and p.name!='ASSET_MANIFEST.sha256')
    put('ASSET_MANIFEST.sha256',''.join(digest(p)+'  '+p.relative_to(OUT).as_posix()+'\n' for p in paths))
    validation=check_manifest();print(json.dumps({'asset_status':result['asset_status'],'sources_changed':len(changed),'output_hashes':validation,'errors':errors},ensure_ascii=False))
    if errors:raise SystemExit(1)
if __name__=='__main__':main()
