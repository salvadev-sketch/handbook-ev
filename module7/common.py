"""Shared loading, cleaning, rendering and schematic helpers for Module 7."""
import os,re,sys,json
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','pipeline'))
BUILD=os.environ.get('M7_BUILD','/home/claude/build7')
os.makedirs(os.path.join(BUILD,'eq'),exist_ok=True); os.chdir(BUILD)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import gen
gen.HDR_R='MODULE 7 – COMPLETE VEHICLE DTC ANALYSIS'
gen.FTR_L='Module 7 · Complete Vehicle DTC Analysis'
from gen import *
from blocks import build
from extract import extract

FIG=[0]
def load(first,last,tag):
    p=os.path.join(BUILD,tag+'_items.json')
    if not os.path.exists(p): json.dump(extract(first,last),open(p,'w'),ensure_ascii=False)
    return clean(build(json.load(open(p))))

def clean(B):
    out=[]
    for b in B:
        if b['t']!='table':
            s=b['text']
            if 'purpose=fullsize' in s or any(len(w)>40 and not re.search(r'[\\=/]',w) for w in s.split()): continue
            s=re.sub(r'^Battery Control(?= |$)','',s).strip() if 'Q_JJg' in s else s
            b=dict(b,text=s.replace('\\.','.') if b['t']!='eq' else s)
        prev=out[-1] if out else None
        if b['t']=='para' and b['text'].startswith('|'):   # pipe-text table rows left in the source
            rows=[[x.strip() for x in r.strip(' |').split(' | ')] for r in re.split(r'\|\s*\|',b['text']) if r.strip(' |')]
            if prev and prev['t']=='table': prev['rows']+=rows
            else: out.append(dict(t='table',rows=rows,pg=b['pg']))
            continue
        if b['t']=='para' and prev and prev['t'] in('para','bullet') and b['text'][:1].islower() and prev['text'][-1:] not in '.:?!':
            prev['text']+=' '+b['text']; continue
        if b['t']=='table' and prev and prev['t']=='table':
            rows=b['rows']
            if rows and rows[0]==prev['rows'][0]: rows=rows[1:]
            prev['rows']+=rows; continue
        out.append(dict(b,rows=list(b['rows'])) if b['t']=='table' else b)
    for b in out:
        if b['t']=='table': b['rows']=[r for r in b['rows'] if any(x.strip() for x in r)]
    return out

def find(B,start,begin=0):
    for i in range(begin,len(B)):
        if B[i].get('text','').startswith(start): return i
    raise KeyError(start)
def lesson(B,num,nxt):
    a=find(B,num+' —'); b=find(B,nxt+' —') if nxt else len(B)
    return B[a+1:b]
def replace(B,start,end,new,keep_end=False):
    """Replace blocks from the one starting with `start` up to and including the one starting with `end`."""
    a=find(B,start); b=find(B,end,a)
    return B[:a]+new+B[b if keep_end else b+1:]
def raw(*flows):
    out=[]
    for f in flows: out+=f if isinstance(f,list) else [f]
    return dict(t='raw',text='',flows=out)

# ---------- flowables ----------
def callout(text):
    st=ParagraphStyle('co',parent=S['body'],spaceAfter=0)
    lab,sep,rest=text.partition(': ')
    html='<b>%s:</b> %s'%(esc(lab),esc(rest)) if sep and len(lab)<45 else esc(text)
    t=Table([[Paragraph(html,st)]],colWidths=[CW-4])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FFF4E5')),('LINEBEFORE',(0,0),(0,-1),2.2,ORANGE),
        ('LEFTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
    return [t,Spacer(1,4)]
def table(rows,fr=None):
    n=max(len(r) for r in rows)
    rows=[list(r)+['']*(n-len(r)) for r in rows]
    if fr is None:
        w=[min(max(len(r[k]) for r in rows),60)**0.7+3 for k in range(n)]
        fr=[x/sum(w) for x in w]
    out=tableflow(rows,[(CW-4)*f for f in fr])
    if len(rows)<=14: out=[KeepTogether(out)]
    return out
def T(*rows,fr=None): return raw(table([list(r) for r in rows],fr))
def H3(t): return dict(t='h3',text=t)
def PA(t): return dict(t='para',text=t)
def BU(t): return dict(t='bullet',text=t)
def NOTE(t): return raw(callout(t))
def SRC(t): return raw(Paragraph('<i>%s</i>'%t,S['cap']))
def equation(latex,where=(),lead=None):
    g=[]
    if lead: g.append(P(lead,'lab'))
    for l in latex: g+=eqflow(l)
    if where:
        g.append(P('Where:','lab'))
        g+=[Paragraph(w,S['bul'],bulletText='•') for w in where]
    return raw(KeepTogether(g))
def worked(title,given,required,formula,steps,answer,interp):
    g=[P(esc(title),'h3'),P('Given:','lab')]+[Paragraph(x,S['bul'],bulletText='•') for x in given]
    g+=[P('<b>Required:</b> '+required),P('Formula:','lab')]+eqflow(formula)
    g.append(P('Substitution and steps:','lab'))
    for l in steps: g+=eqflow(l,10)
    g.append(P('Answer:','lab')); g+=eqflow('\\boxed{'+answer+'}')
    head=g; return raw(KeepTogether(head),P('<b>Interpretation:</b> '+interp))

CALL=('Diagnostic rule','Final professional rule','Engineering principle','Important:','Important diagnostic','Diagnostic caution','Technician rule','Technician principle','Key principle','Workshop example','Engineering conclusion','Do not','Professional rule','Diagnostic principle')
LABELS={'Cell-related causes','System-related causes','Passive balancing','Active balancing','Possible causes','Examples','Interpretation','Simulated readings','Scanner findings','Initial scan','Diagnostic reasoning','Diagnostic approach','Diagnostic procedure','Investigate','Electrical causes','Network causes','Controller causes','Gateway causes','Correct method','Simulated data'}
def render(B,num,new):
    F=[]
    for b in B:
        t=b['t']
        if t=='raw': F+=b['flows']; continue
        if t=='table': F+=table([[re.sub(r'\b9\.(\d+\.\d+)',r'7.\1',c) for c in r] for r in b['rows']]); continue
        s=b['text']
        if t=='h2': F.append(P(esc(re.sub(r'^'+re.escape(num)+r'(?=\.)',new,s)),'h2'))
        elif t=='h3': F.append(P(esc(re.sub(r'^([A-E]|\d)\.\s+','',s)),'h3'))
        elif t=='bullet': F.append(Paragraph(esc(s),S['bul'],bulletText='•'))
        elif t=='para':
            if re.match(r'^\d\.\s+\D',s) and len(s)<60: F.append(P(esc(s[3:]),'h3'))
            elif s.startswith(CALL): F+=callout(s)
            elif s.rstrip(':') in LABELS or (len(s)<50 and s.endswith(':')): F.append(P(esc(s),'lab'))
            elif re.match(r'^(Simulated|Illustrative)\b.{0,60}(case|data|chain|architecture|sequence)',s): F.append(P('<i>%s</i>'%esc(s)))
            else: F.append(P(esc(s)))
        elif t=='eq': raise ValueError('unhandled equation: '+s)
    return F

def glue(F):
    """Keep headings and lead-in labels with the content that follows them."""
    def items(f): return list(f._content) if isinstance(f,KeepTogether) else [f]
    def is_head(f): return isinstance(f,Paragraph) and (f.style.name in('h2','h3','lab') or getattr(f,'_lead',False))
    out=[];hold=[]
    for f in F:
        parts=items(f)
        if all(is_head(x) for x in parts): hold+=parts; continue
        if hold: out.append(KeepTogether(hold+parts)); hold=[]
        else: out.append(f)
    return out+hold

def tidy(L):
    """Common clean-up: drop lesson front matter and teasers, rename the end-of-lesson reference table."""
    a=find(L,'Official lesson structure'); b=next(i for i,x in enumerate(L) if x['t']=='h2')
    L=L[:a]+L[b:]
    L=[x for x in L if not x.get('text','').startswith(('Next lesson','Next official lesson','Professional EV & Hybrid','EV & Hybrid Master Technician Training'))]
    ref=False
    for x in L:
        if x.get('text','').startswith('Master Technician'): x.update(t='h3',text='Diagnostic focus by section'); ref=True
        elif ref and x['t']=='table' and x['rows'][0][0]=='Official section': x['rows'][0][0]='Section'
    return L

def h1(n,title):
    x='Lesson %s — %s'%(n,title); h=Paragraph(esc(x),S['h1']); h._toc=(0,x)
    return [h,Spacer(1,3)]

# ---------- schematics (all prepared for this handbook) ----------
G='#0F4D2E'; LGm='#E8F1EB'; O='#F28C1B'
plt.rcParams['font.family']='DejaVu Sans'
W_IN=(CW-4)/72
def _canvas(h_in):
    fig=plt.figure(figsize=(W_IN,h_in)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis('off')
    return fig,ax
def box(ax,x,y,w,h,text,fill=LGm,fs=7,bold=False,color='#111111',edge=G):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=1.6',fc=fill,ec=edge,lw=0.9))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,fontweight='bold' if bold else 'normal',color=color,linespacing=1.25)
def arrow(ax,a,b,color=G,ls='-'):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',color=color,lw=1,linestyle=ls,shrinkA=0,shrinkB=0,mutation_scale=8))
def chain(name,steps,h_in,note=None):
    """Vertical chain of boxes. steps = [(title, detail or None)]"""
    fig,ax=_canvas(h_in); n=len(steps); gap=4.5; bh=(98-gap*(n-1))/n; y=99-bh
    for i,(a,b) in enumerate(steps):
        box(ax,8,y,84,bh,'',fill=LGm)
        ax.text(50,y+bh*(0.68 if b else 0.5),a,ha='center',va='center',fontsize=7.4,fontweight='bold',color=G)
        if b: ax.text(50,y+bh*0.28,b,ha='center',va='center',fontsize=6.6)
        if i<n-1: arrow(ax,(50,y),(50,y-gap))
        y-=bh+gap
    return _save(fig,name)
def _save(fig,name):
    p=os.path.join(BUILD,'fig_%s.png'%name); fig.savefig(p,dpi=300,facecolor='white'); plt.close(fig); return p
def FIGURE(path,caption):
    FIG[0]+=1
    w,h=PI.open(path).size; sc=(CW-4)/w
    return raw(KeepTogether([Image(path,width=w*sc,height=h*sc),Spacer(1,2),
        Paragraph('<b>Figure %d.</b> %s <i>Schematic prepared for this handbook.</i>'%(FIG[0],caption),S['cap'])]))
def write(flows,out):
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 7: Complete Vehicle DTC Analysis'
    d.build(glue(flows))
