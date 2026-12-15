"""Shared loading, cleaning, rendering and schematic helpers for Module 3."""
import os,re,sys,json
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','pipeline'))
BUILD=os.environ.get('M3_BUILD','/home/claude/build3')
os.makedirs(os.path.join(BUILD,'eq'),exist_ok=True); os.chdir(BUILD)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import gen
gen.HDR_R='MODULE 3 – INVERTER, CONVERTER & MOTOR DIAGNOSIS'
gen.FTR_L='Module 3 · Inverter, Converter & Motor Diagnosis'
from gen import *
from blocks import build

FIG=[0]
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
    fig,ax=_canvas(h_in); n=len(steps); gap=min(4.5,28/n); bh=(98-gap*(n-1))/n; y=99-bh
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
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 5: EV Charging & Thermal Management'
    d.build(glue(flows))
