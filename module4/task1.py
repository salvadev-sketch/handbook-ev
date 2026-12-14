import os,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','pipeline'))
os.makedirs('eq',exist_ok=True)
import gen
from gen import *
from reportlab.platypus import Flowable
from reportlab.platypus.tableofcontents import TableOfContents
gen.HDR_R='MODULE 4 – HYBRID SYSTEMS & POWERTRAIN DIAGNOSIS'
gen.FTR_L='Module 4 · Hybrid Systems & Powertrain Diagnosis'
FIG=[0]
def rich(t):
    # text may carry <super>/<sub> tags and **bold**; escape the rest
    t=escape(t)
    t=re.sub(r'&lt;(/?(?:super|sub))&gt;',r'<\1>',t)
    return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
def equation(latex,boxed):
    path,_=EQ.render(latex,10.5)
    w,h=PI.open(path).size; k=72/300; iw,ih=w*k,h*k
    if iw>CW-24: ih*=(CW-24)/iw; iw=CW-24
    t=Table([[Image(path,width=iw,height=ih)]],colWidths=[CW-4])
    st=[('LEFTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]
    if boxed: st+=[('BOX',(0,0),(-1,-1),.9,GREEN),('BACKGROUND',(0,0),(-1,-1),LG)]
    t.setStyle(TableStyle(st)); return [t,Spacer(1,3)]
class Diagram(Flowable):
    """rows: list of (label, [box texts]) drawn as left-to-right chains; links: '>' one way, '=' two way"""
    def __init__(s,rows): super().__init__(); s.rows=rows; s.width=CW-4; s.height=len(rows)*44
    def draw(s):
        c=s.canv
        for r,(lab,boxes,link) in enumerate(s.rows):
            y=s.height-(r+1)*44+6
            c.setFillColor(GREEN);c.setFont('DV-B',6.8);c.drawString(0,y+29,lab)
            n=len(boxes);gap=14;bw=(s.width-gap*(n-1))/n
            for i,txt in enumerate(boxes):
                x=i*(bw+gap)
                c.setStrokeColor(GREEN);c.setFillColor(LG);c.roundRect(x,y,bw,24,3,stroke=1,fill=1)
                c.setFillColor(colors.black);c.setFont('DV',6.2)
                ls=txt.split('/')
                for k,l in enumerate(ls):
                    assert pdfmetrics.stringWidth(l,'DV',6.2)<=bw-3,(l,bw)
                    c.drawCentredString(x+bw/2,y+12+(len(ls)-1)*3.6-k*7.2-2,l)
                if i<n-1:
                    a,b,m=x+bw+1,x+bw+gap-1,y+12
                    c.setStrokeColor(ORANGE);c.setFillColor(ORANGE);c.setLineWidth(1);c.line(a,m,b,m)
                    for tip,d in ([(b,-1)]+([(a,1)] if link[i]=='=' else [])):
                        p=c.beginPath();p.moveTo(tip,m);p.lineTo(tip+d*4,m+2.6);p.lineTo(tip+d*4,m-2.6);p.close();c.drawPath(p,stroke=0,fill=1)
DIAG=dict(
 paths=[('SERIES',['Engine','Generator','Inverters and/HV battery','Traction/motor','Wheels'],'>>=='),
        ('PARALLEL (one arrangement; battery and inverter not shown)',['Engine','Coupling','Motor-/generator','Transmission','Wheels'],'>>>>'),
        ('SERIES-PARALLEL: mechanical path',['Engine','Power-split/unit','Wheels'],'>>'),
        ('SERIES-PARALLEL: electrical path',['Power-split/unit','Generator','Inverter and/battery','Traction/motor','Wheels'],'>=='+'=')],
 mhev=[('TORQUE PATH',['Engine/crankshaft','Belt and/tensioner','BSG'],'=='),
       ('48 V NETWORK',['BSG','Inverter','48 V battery'],'=='),
       ('12 V SUPPLY',['48 V battery','DC-DC/converter','12 V battery/and loads'],'>>')],
 phev=[('EXTERNAL AC CHARGING',['AC supply/and EVSE','Charging/inlet','Onboard/charger','HV battery'],'>>>')])
def figure_block(flow,cap):
    FIG[0]+=1
    return KeepTogether([flow,Spacer(1,2),Paragraph(rich('Figure 4.%d. %s'%(FIG[0],cap)),S['cap'])])
def parse(path):
    F=[];rows=[];pend=[];lines=open(path,encoding='utf-8').read().split('\n')
    def flush():
        nonlocal rows
        if rows:
            n=len(rows[0]); w=CW-4
            widths={2:[w*.36,w*.64],3:[w*.30,w*.35,w*.35],4:[w*.28,w*.22,w*.26,w*.24]}[n]
            data=[[Paragraph(rich(c),S['cellh' if i==0 else 'cell']) for c in r] for i,r in enumerate(rows)]
            tf=tableflow(data,widths)
            if len(rows)<=12: F.append(KeepTogether(pend+tf))
            else: F.extend(pend+tf)
            pend.clear(); rows=[]
    def add(*x):
        F.extend(pend); pend.clear(); F.extend(x)
    for l in lines:
        if l.startswith('|'): rows.append(l[1:].split('|')); continue
        flush()
        if not l.strip(): continue
        if l.startswith('# '):
            num,title=l[2:].split(' ',1)
            h=Paragraph(rich('%s  %s'%(num,title)),S['h1']); h._toc=(0,'%s  %s'%(num,title))
            if F: add(CondPageBreak(200))
            add(h)
        elif l.startswith('### '): pend.append(Paragraph(rich(l[4:]),S['h3']))
        elif l.startswith('## '): pend.append(CondPageBreak(75)) or pend.append(Paragraph(rich(l[3:]),S['h2']))
        elif l.startswith('$$ '): add(KeepTogether(equation(l[3:],True)))
        elif l.startswith('$ '): add(KeepTogether(equation(l[2:],False)))
        elif l.startswith('!fig '):
            k,cap=l[5:].split('|'); d=DIAG[k]; add(figure_block(d() if callable(d) else Diagram(d),cap))
        elif l.startswith('!img '):
            p,cap,h=l[5:].split('|'); p=os.path.join(os.environ.get('IMGROOT','.'),p)
            w0,h0=PI.open(p).size; sc=min((CW-4)/w0,float(h)/h0)
            add(figure_block(Image(p,width=w0*sc,height=h0*sc),cap))
        elif l.startswith('- '): add(Paragraph(rich(l[2:]),S['bul'],bulletText='•'))
        elif re.match(r'\d+\. ',l):
            n,t=l.split(' ',1); add(Paragraph(rich(t),S['bul'],bulletText=n))
        else: add(P(rich(l)))
    flush();F.extend(pend)
    return F
if __name__=='__main__':
    out=sys.argv[1]
    import subprocess
    subprocess.run(['pdfimages','-f','1311','-l','1311','-png',os.path.join(HERE,'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'),'img_p1311'],check=True)
    Doc(out).build(parse(os.path.join(HERE,'task1.txt')))
    print('figures',FIG[0])
