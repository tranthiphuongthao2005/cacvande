"""Read-only workspace inventory. Never import application modules or load checkpoints.
Run using the bundled Python (numpy, pandas, Pillow, reportlab).
All writes are constrained to report_assets.
"""
from pathlib import Path
import ast, csv, hashlib, json, re, zipfile, os
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'report_assets'
SKIP = {'.git', '.venv', 'venv', 'node_modules', '__pycache__', 'report_assets'}
def write_json(name, obj):
    p=OUT/name; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def secret_file(p):
    return p.name.startswith('.env') and p.name not in {'.env.example'}
def clean(s):
    s=re.sub(r'(?i)(Bearer\s+)[A-Za-z0-9._-]{10,}',r'\1[REDACTED]',str(s))
    s=re.sub(r'\b(?:sk-[A-Za-z0-9_-]{12,}|AIza[A-Za-z0-9_-]{20,})','[REDACTED]',s)
    s=re.sub(r'(https?://)[^\s/@:]+:[^\s/@]+@',r'\1[REDACTED]@',s)
    return s
def main():
    (OUT/'evidence').mkdir(parents=True,exist_ok=True)
    paths=[]
    for base,dirs,files in os.walk(ROOT):
        dirs[:]=[d for d in dirs if d not in SKIP]
        paths.extend(Path(base)/f for f in files)
    inventory=[]; symbols=[]; routes=[]; sql=[]; structured=[]; docs=[]; errors=[]; tests=[]
    text_ext={'.py','.md','.json','.jsonl','.csv','.yaml','.yml','.txt','.ps1','.js','.css','.html','.ndjson','.sha256','.ini','.example','.log'}
    for p in sorted(paths):
        rel=p.relative_to(ROOT).as_posix()
        row={'path':rel,'bytes':p.stat().st_size,'sha256':sha(p),'kind':p.suffix,'read_status':'HASHED_BINARY'}
        if secret_file(p): row['read_status']='SECRET_CONTENT_EXCLUDED'; inventory.append(row); continue
        if p.suffix in text_ext or p.name in {'Dockerfile','.gitignore','.gitattributes','.dockerignore'}:
            content=p.read_text(encoding='utf-8-sig',errors='replace'); row['lines']=len(content.splitlines()); row['read_status']='READ_COMPLETE'
            if p.suffix=='.py':
                try:
                    tree=ast.parse(content)
                    for n in ast.walk(tree):
                        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                            symbols.append({'path':rel,'symbol':n.name,'type':type(n).__name__,'start':n.lineno,'end':n.end_lineno,'doc':clean(ast.get_docstring(n) or '')[:1500]})
                            for d in getattr(n,'decorator_list',[]):
                                if isinstance(d,ast.Call) and isinstance(d.func,ast.Attribute) and d.func.attr in {'get','post','put','delete','patch','options','head','api_route'}:
                                    routes.append({'path':rel,'function':n.name,'line':n.lineno,'method':d.func.attr.upper(),'route':ast.literal_eval(d.args[0]) if d.args and isinstance(d.args[0],ast.Constant) else ast.unparse(d),'decorator':clean(ast.unparse(d))})
                        if isinstance(n,ast.Constant) and isinstance(n.value,str) and re.search(r'CREATE\s+TABLE',n.value,re.I):
                            sql.append({'path':rel,'start':n.lineno,'end':n.end_lineno,'sql':clean(n.value)})
                    if p.name.startswith('test_'):
                        tests.append({'path':rel,'test_functions':sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name.startswith('test_') for n in ast.walk(tree)),'status':'TEST_SOURCE_ONLY_NOT_EXECUTED_THIS_TASK'})
                except Exception as e: errors.append({'path':rel,'error':str(e)})
            elif p.suffix=='.json':
                try:
                    obj=json.loads(content)
                    structured.append({'path':rel,'type':type(obj).__name__,'count':len(obj) if hasattr(obj,'__len__') else None,'keys':list(obj)[:100] if isinstance(obj,dict) else [],'status':'PARSED'})
                except Exception as e: structured.append({'path':rel,'status':'PARSE_ERROR','error':str(e)})
            elif p.suffix=='.csv':
                data=list(csv.DictReader(content.splitlines()))
                structured.append({'path':rel,'rows':len(data),'columns':list(data[0]) if data else [],'status':'PARSED'})
            elif p.suffix in {'.jsonl','.ndjson'}:
                count=0; bad=0
                for line in content.splitlines():
                    if line.strip():
                        count+=1
                        try: json.loads(line)
                        except Exception: bad+=1
                structured.append({'path':rel,'rows':count,'invalid_json_lines':bad,'status':'PARSED'})
            elif p.suffix=='.md':
                docs.append({'path':rel,'headings':[clean(s) for s in content.splitlines() if s.startswith('#')],'status_lines':[clean(s) for s in content.splitlines() if re.search(r'NOT_TESTED|NOT_AVAILABLE|BLOCKED|DERIVED_UNVERIFIED|\bpassed\b|\bfailed\b|\bskipped\b|integrity|checksum',s,re.I)][:50]})
        elif p.suffix=='.npz':
            try:
                import numpy as np
                arrays=[]
                with np.load(p,allow_pickle=False) as z:
                    for key in z.files:
                        try:
                            a=z[key]; item={'key':key,'shape':list(a.shape),'dtype':str(a.dtype)}
                            if key in {'y','labels','lengths','true_lengths'}: item['counts']={str(k):int(v) for k,v in zip(*np.unique(a,return_counts=True))}
                            arrays.append(item)
                        except Exception as e: arrays.append({'key':key,'status':'NOT_LOADED','reason':str(e)})
                structured.append({'path':rel,'arrays':arrays,'status':'NPZ_READ_NO_INFERENCE'}); row['read_status']='NPZ_READ_NO_INFERENCE'
            except Exception as e: errors.append({'path':rel,'error':str(e)})
        elif p.suffix=='.zip':
            with zipfile.ZipFile(p) as z:
                structured.append({'path':rel,'members':[{'name':n.filename,'bytes':n.file_size} for n in z.infolist()],'status':'ARCHIVE_MEMBER_INDEX_ONLY'})
        inventory.append(row)
    for name,obj in [('workspace_inventory.json',inventory),('source_symbols.json',symbols),('api_routes.json',routes),('sql_schema.json',sql),('data_inventory.json',structured),('document_index.json',docs),('test_source_inventory.json',tests),('scan_errors.json',errors)]: write_json('evidence/'+name,obj)
    (OUT/'evidence'/'SOURCE_BASELINE.sha256').write_text(''.join(f"{r['sha256']}  {r['path']}\n" for r in inventory),encoding='utf-8')
    print(json.dumps({'files':len(paths),'bytes':sum(r['bytes'] for r in inventory),'symbols':len(symbols),'api_routes':len(routes),'sql_blocks':len(sql),'test_modules':len(tests),'errors':errors},ensure_ascii=False))
if __name__=='__main__': main()
