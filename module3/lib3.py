"""Helpers for Module 3 tasks. Run from anywhere: it switches to pipeline/ so gen/eq work unchanged."""
import sys,os,re
PIPE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pipeline')
sys.path.insert(0,PIPE); os.chdir(PIPE); os.makedirs('eq',exist_ok=True)
import gen
gen.HDR_R='MODULE 3 – INVERTER, CONVERTER & ELECTRIC MOTOR DIAGNOSIS'
gen.FTR_L='Module 3 · Inverter, Converter & Electric Motor Diagnosis'
from gen import *
IMG3=os.environ.get('M3_IMG','/home/claude/src/img3/')
FIGN=[0]; FIGS=[]
UND=re.compile(r'(?<![A-Za-z0-9])([A-Za-zθλωΔη])_([A-Za-z0-9]+(?:\([a-z]+\))?)')
def u(s): return UND.sub(lambda m:'<i>%s</i><sub>%s</sub>'%(m.group(1),m.group(2)),s)
def t(s): return u(s.replace('&','&amp;'))
S['body'].leading=10.9; S['bul'].leading=10.7
def need(F,w=None):
    """Measured height of a flowable list; KeepTogether groups are measured through their contents."""
    h=0
    for f in F:
        if isinstance(f,KeepTogether): h+=need(f._content,w)
        else:
            try:
                _,hh=f.wrap(w or (CW-4),10000); h+=hh+(f.getSpaceAfter() if hasattr(f,'getSpaceAfter') else 0)
            except Exception: h+=14
    return h
def p(s): return Paragraph(t(s),S['body'])
def bl(items): return [Paragraph(t(i),S['bul'],bulletText='•') for i in items]
def nl(items): return [Paragraph(t(i),S['bul'],bulletText='%d.'%(k+1)) for k,i in enumerate(items)]
def lab(s): return Paragraph(t(s),S['lab'])
def h1(n,title):
    x='%s  %s'%(n,title); h=Paragraph(esc(x),S['h1']); h._toc=(0,x); return [h,Spacer(1,3)]
def h2(s): return Paragraph(esc(s),S['h2'])
def h3(s): return Paragraph(esc(s),S['h3'])
def eq(*ls):
    parts=[]
    for l in ls: parts+=eqflow(l)
    return KeepTogether(parts)
def eqparts(*ls):
    parts=[]
    for l in ls: parts+=eqflow(l)
    return parts
def where(items):
    return [lab('Where:')]+bl(items)
def fig(name,cap,maxh=165):
    FIGN[0]+=1; FIGS.append((FIGN[0],name,cap))
    return figure(IMG3+name+'.png','<b>Figure %d.</b> %s <i>(Diagram prepared for this handbook.)</i>'%(FIGN[0],t(cap)),maxh=maxh)
def table(rows,widths=None):
    rr=[]
    for ri,r in enumerate(rows):
        rr.append([Paragraph(u(esc(c)),S['cellh'] if ri==0 else S['cell']) if isinstance(c,str) and '_' in c else c for c in r])
    f=tableflow(rr,widths)
    return ([CondPageBreak(need(f)+12)]+f if len(rows)<=14 else [CondPageBreak(80)]+f)+[Spacer(1,5)]   # spacer: two tables with no flowable between them can overlap
def mtable(header,rows,widths=None):
    """rows: (text, latex) – second column rendered as a stacked formula."""
    data=[header]+[[r[0],mathcell(r[1])] for r in rows]
    return tableflow(data,widths or [(CW-4)*0.45,(CW-4)*0.55])
def box(text,kind='note'):
    bg,line=('#FFF4E5',ORANGE) if kind=='note' else (('#FDECEA','#C0392B') if kind=='safety' else ('#E8F1EB',GREEN))
    st=ParagraphStyle('co',parent=S['body'],fontSize=7.6,leading=10,spaceAfter=0)
    tb=Table([[Paragraph(t(text),st)]],colWidths=[CW-4])
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),('LINEBEFORE',(0,0),(0,-1),2.2,colors.HexColor(line) if isinstance(line,str) else line),
        ('LEFTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
    return [tb,Spacer(1,4)]
def calc(title,given,required,formula,steps,answer,interp,where=None):
    """Worked calculation in the fixed order: given, required, formula (+ variable definitions), substitution/steps, answer, interpretation.
    Each label stays with its equation; the block may break between steps but never inside a step."""
    F=[KeepTogether([lab('Worked example – '+title),Paragraph('<b>Given:</b> '+t(given),S['body']),Paragraph('<b>Required:</b> '+t(required),S['body']),Paragraph('<b>Formula:</b>',S['body'])]+eqparts(*formula))]
    if where: F.append(KeepTogether([Paragraph('<b>Where:</b>',S['body'])]+bl(where)))
    F.append(KeepTogether([Paragraph('<b>Substitution and steps:</b>',S['body'])]+eqparts(*steps)))
    F.append(KeepTogether([Paragraph('<b>Answer:</b>',S['body'])]+eqparts(answer)))
    F.append(Paragraph('<b>Interpretation:</b> '+t(interp),S['body']))
    return F
def case(title,complaint,rows,interp_bullets,steps,conclusion):
    F=[lab('Simulated training case – '+title),Paragraph('<b>Customer complaint:</b> '+t(complaint),S['body'])]
    F+=table(rows,[(CW-4)*0.6,(CW-4)*0.4])
    F.append(Paragraph('<b>Interpretation</b>',S['lab'])); F+=bl(interp_bullets)
    F.append(Paragraph('<b>Diagnostic direction</b>',S['lab'])); F+=nl(steps)
    F+=box(conclusion,'note')
    return F

def fixbreaks(st):
    """A heading is never stranded from what follows it: before a figure, a worked example or a case it is merged into the same keep-together group;
    before a table the conditional page break is made large enough for both."""
    res=[]; skip=False
    for k,f in enumerate(st):
        if skip: skip=False; continue
        if isinstance(f,Paragraph) and f.style.name in ('h2','h3'):
            base=90 if f.style.name=='h2' else 70
            nxt=st[k+1] if k+1<len(st) else None
            if isinstance(nxt,KeepTogether):
                res.append(KeepTogether([f]+list(nxt._content))); skip=True; continue
            if isinstance(nxt,CondPageBreak): base=max(base,nxt.height+30)
            res.append(CondPageBreak(base))
        res.append(f)
    return res
