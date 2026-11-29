from pathlib import Path
import csv, json, re, math, hashlib, statistics, html
from xml.sax.saxutils import escape as xml_escape
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'report_assets'
M='tuanmartin-MeCoLog-8c446ac/'
R=M+'real_smoke_cpu/'
T='thesis-log-anomaly/'
E=T+'experiments/'
FONT=Path('C:/Windows/Fonts/arial.ttf')
BOLD=Path('C:/Windows/Fonts/arialbd.ttf')
pdfmetrics.registerFont(TTFont('ReportArial',str(FONT)))
pdfmetrics.registerFont(TTFont('ReportArialBold',str(BOLD)))
COLORS=['#24577B','#16847C','#B57B28','#7E618E','#637381']
PALE=['#EAF1F7','#E5F3EF','#FCF2DC','#F0EAF6','#F2F4F6']
SYMBOLS=json.loads((OUT/'evidence/source_symbols.json').read_text(encoding='utf-8'))
def read(path): return json.loads((ROOT/path).read_text(encoding='utf-8-sig'))
def source_text(path): return (ROOT/path).read_text(encoding='utf-8-sig',errors='replace')
def put(path,text):
    p=(OUT/path).resolve()
    if not p.is_relative_to(OUT): raise ValueError('Output path escaped report_assets')
    p.parent.mkdir(parents=True,exist_ok=True); p.write_text(text,encoding='utf-8',newline='\n')
def dump(path,obj): put(path,json.dumps(obj,ensure_ascii=False,indent=2,default=str)+'\n')
def rows(path):
    with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def csvout(path,data,columns=None):
    p=OUT/path; p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=columns or list(data[0]),extrasaction='ignore'); w.writeheader(); w.writerows(data)
def ref(path,symbol=None):
    found=[r for r in SYMBOLS if r['path']==path and (symbol is None or r['symbol']==symbol)]
    if found and symbol: return f"{path}:{found[0]['start']}-{found[0]['end']} ({symbol})"
    return path
def latex(s):
    s=str(s)
    trans={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_\allowbreak{}','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(trans.get(c,c) for c in s).replace('\n',r'\newline ').replace('/',r'/\allowbreak{}')
def mdtable(data,columns=None):
    if not data:return '_NOT_AVAILABLE_\n'
    cols=columns or list(data[0]); cell=lambda s:str(s).replace('|','\\|').replace('\n','<br>')
    return '| '+' | '.join(cols)+' |\n| '+' | '.join('---' for _ in cols)+' |\n'+''.join('| '+' | '.join(cell(r.get(c,'')) for c in cols)+' |\n' for r in data)
TABLES=[]; FIGURES=[]
def table(num,slug,title,data,chapter,notes='',sources=None):
    ident=f'T{num:02d}'; stem=f'{num:02d}_{slug}'; label='tab:'+slug.replace('_','-')
    if not data: data=[{'Trạng thái':'NOT_AVAILABLE','Giới hạn':notes}]
    cols=list(data[0]); csvout(f'tables/{stem}.csv',data,cols)
    body=f'# {ident}. {title}\n\nChương {chapter}; label `{label}`.\n\n'+mdtable(data,cols)+'\n'+notes+'\n\nNguồn: '+ '; '.join(sources or [])+'\n'
    put(f'tables/{stem}.md',body)
    width=.90/len(cols)
    tex='\\begingroup\n\\footnotesize\n\\setlength{\\tabcolsep}{3pt}\n\\renewcommand{\\arraystretch}{1.18}\n'
    tex+='\\begin{longtable}{'+''.join(r'>{\RaggedRight\arraybackslash}p{'+f'{width:.4f}'+r'\linewidth}' for _ in cols)+'}\n'
    tex+='\\caption{'+latex(title)+r'}\label{'+label+'}\\\\\n\\toprule\n'
    head=' & '.join(latex(c) for c in cols)+r' \\'+'\n\\midrule\n'
    tex+=head+'\\endfirsthead\n\\toprule\n'+head+'\\endhead\n\\bottomrule\n\\endfoot\n'
    tex+=''.join(' & '.join(latex(r.get(c,'')) for c in cols)+r' \\'+'\n' for r in data)
    tex+='\\end{longtable}\n\\endgroup\n'
    tex+='% '+notes.replace('\n',' ')+'\n% Sources: '+'; '.join(sources or [])+'\n'
    put(f'tables/{stem}.tex',tex)
    item={'id':ident,'stem':stem,'title':title,'chapter':chapter,'label':label,'rows':len(data),'sources':sources or [],'notes':notes}
    TABLES.append(item); return item

class Drawing:
    """One geometry shared by Pillow PNG, PDF paths, and editable SVG vectors.
    Coordinate width 1000 units corresponds to 170 mm; PNG is exactly 300 DPI.
    """
    def __init__(self,width=1000,height=650):
        self.w=width; self.h=height; self.scale=2008/width; self.ops=[]
    def line(self,x1,y1,x2,y2,color='#475569',width=1.7,dash=False):self.ops.append(('line',x1,y1,x2,y2,color,width,dash))
    def rect(self,x,y,w,h,fill='white',stroke='#CBD5E1',width=1.4,radius=0):self.ops.append(('rect',x,y,w,h,fill,stroke,width,radius))
    def circle(self,x,y,r,fill,stroke=None):self.ops.append(('circle',x,y,r,fill,stroke or fill))
    def text(self,x,y,text,size=20,color='#172B3A',anchor='left',bold=False):self.ops.append(('text',x,y,str(text),size,color,anchor,bold))
    def arrow(self,x1,y1,x2,y2,color='#475569',width=1.7,dash=False):
        self.line(x1,y1,x2,y2,color,width,dash)
        a=math.atan2(y2-y1,x2-x1)
        for d in [-.5,.5]:self.line(x2,y2,x2-9*math.cos(a+d),y2-9*math.sin(a+d),color,width)
    def wrap(self,text,width,size=20):
        font=ImageFont.truetype(str(FONT),round(size*2)); lines=[]
        for para in str(text).split('\n'):
            line=''
            for word in para.split(' '):
                new=(line+' '+word).strip()
                if font.getlength(new)/2>width and line: lines.append(line); line=word
                else: line=new
            lines.append(line)
        return lines
    def multiline(self,x,y,text,width,size=20,anchor='left',bold=False,color='#172B3A',gap=1.35):
        lines=self.wrap(text,width,size)
        for i,l in enumerate(lines): self.text(x,y+i*size*gap,l,size,color,anchor,bold)
        return len(lines)*size*gap
    def box(self,x,y,w,h,text,color=0,size=21):
        self.rect(x,y,w,h,PALE[color],COLORS[color],1.7,9)
        lines=self.wrap(text,w-25,size)
        if len(lines)*size*1.25>h-12:raise ValueError(f'Text overflows box: {text}')
        first=y+(h-len(lines)*size*1.25)/2+size*.95
        for i,l in enumerate(lines):self.text(x+w/2,first+i*size*1.25,l,size,anchor='middle')
    def save(self,stem):
        stem=OUT/stem; stem.parent.mkdir(parents=True,exist_ok=True)
        s=self.scale
        im=Image.new('RGB',(round(self.w*s),round(self.h*s)),'white'); dr=ImageDraw.Draw(im)
        unit=170*72/25.4/self.w
        pdf=pdfcanvas.Canvas(str(stem.with_suffix('.pdf')),pagesize=(self.w*unit,self.h*unit),pageCompression=1)
        svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="170mm" height="{self.h/self.w*170:.2f}mm" viewBox="0 0 {self.w} {self.h}">','<rect width="100%" height="100%" fill="white"/>']
        def xy(x,y):return x*unit,(self.h-y)*unit
        for op in self.ops:
            kind,*a=op
            if kind=='line':
                x1,y1,x2,y2,c,w,dash=a
                if not dash:dr.line((x1*s,y1*s,x2*s,y2*s),fill=c,width=max(1,round(w*s)))
                else:
                    distance=math.hypot(x2-x1,y2-y1)
                    for t in range(0,max(1,round(distance)),12):
                        q=min(t+6,distance); dr.line(((x1+(x2-x1)*t/max(1,distance))*s,(y1+(y2-y1)*t/max(1,distance))*s,(x1+(x2-x1)*q/max(1,distance))*s,(y1+(y2-y1)*q/max(1,distance))*s),fill=c,width=max(1,round(w*s)))
                pdf.setStrokeColor(c);pdf.setLineWidth(w*unit);pdf.setDash([5*unit,4*unit] if dash else []);pdf.line(*xy(x1,y1),*xy(x2,y2))
                svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"'+(' stroke-dasharray="6,5"' if dash else '')+'/>')
            elif kind=='rect':
                x,y,w,h,fill,stroke,lw,r=a
                dr.rounded_rectangle((x*s,y*s,(x+w)*s,(y+h)*s),radius=r*s,fill=fill,outline=stroke,width=max(1,round(lw*s)))
                pdf.setFillColor(fill);pdf.setStrokeColor(stroke);pdf.setLineWidth(lw*unit);pdf.setDash([])
                pdf.roundRect(x*unit,(self.h-y-h)*unit,w*unit,h*unit,r*unit,stroke=1,fill=1)
                svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{lw}"/>')
            elif kind=='circle':
                x,y,r,fill,stroke=a;dr.ellipse(((x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s),fill=fill,outline=stroke)
                pdf.setFillColor(fill);pdf.setStrokeColor(stroke);pdf.circle(*xy(x,y),r*unit,fill=1,stroke=1)
                svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}"/>')
            elif kind=='text':
                x,y,txt,size,c,anchor,bold=a
                font=ImageFont.truetype(str(BOLD if bold else FONT),round(size*s))
                dr.text((x*s,y*s),txt,fill=c,font=font,anchor={'left':'ls','middle':'ms','right':'rs'}[anchor])
                pdf.setFillColor(c);pdf.setFont('ReportArialBold' if bold else 'ReportArial',size*unit)
                getattr(pdf,{'left':'drawString','middle':'drawCentredString','right':'drawRightString'}[anchor])(*xy(x,y),txt)
                svg.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" fill="{c}" text-anchor="'+{'left':'start','middle':'middle','right':'end'}[anchor]+'"'+(' font-weight="bold"' if bold else '')+'>'+xml_escape(txt)+'</text>')
        im.save(stem.with_suffix('.png'),dpi=(300,300));pdf.showPage();pdf.save()
        stem.with_suffix('.svg').write_text('\n'.join(svg+['</svg>']),encoding='utf-8')

def register_figure(kind,stem,title,chapter,sources,caption,analysis,label=None,status='VERIFIED_FROM_SAVED_ARTIFACTS'):
    item={'id':('D' if kind=='diagrams' else 'C')+stem[:2],'kind':kind,'stem':stem,'title':title,'chapter':chapter,'sources':sources,'caption':caption,'analysis':analysis,'label':label or 'fig:'+stem[3:].replace('_','-'),'status':status}
    FIGURES.append(item)
    put(f'{kind}/{stem}.md',f'# {item["id"]}. {title}\n\n**Chú thích hình:** {caption}\n\n**Nhận xét:** {analysis}\n\n**Phạm vi:** {status}. Chương {chapter}. Label `{item["label"]}`.\n\n**Nguồn:**\n\n'+''.join(f'- `{s}`\n' for s in sources)+'\n**Tái tạo:** Python trong `source_scripts`; đọc artifact tĩnh, không chạy hệ thống.\n')
    return item
