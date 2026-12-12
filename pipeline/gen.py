import json,re,os,sys
sys.path.insert(0,'.')
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,Table,TableStyle,Image,KeepTogether,PageBreak,NextPageTemplate,FrameBreak,CondPageBreak)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from xml.sax.saxutils import escape
from PIL import Image as PI
import eq as EQ, fixsym
D='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('DV',D+'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DV-B',D+'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('DV-I',D+'DejaVuSans-Oblique.ttf'))
pdfmetrics.registerFont(TTFont('DV-BI',D+'DejaVuSans-BoldOblique.ttf'))
pdfmetrics.registerFontFamily('DV',normal='DV',bold='DV-B',italic='DV-I',boldItalic='DV-BI')
HDR_R='MODULE 1 – ELECTRICAL PRINCIPLES, MEASUREMENT & DIAGNOSIS'
FTR_L='Module 1 · Electrical Principles, Measurement & Diagnosis'
GREEN=colors.HexColor('#0F4D2E'); ORANGE=colors.HexColor('#F28C1B'); LG=colors.HexColor('#E8F1EB')
W,H=landscape(A4); M=28; GUT=18; TOP=44; BOT=34
CW=(W-2*M-GUT)/2
S=dict(
 body=ParagraphStyle('body',fontName='DV',fontSize=7.6,leading=10.2,spaceAfter=3.2,textColor=colors.HexColor('#1a1a1a')),
 bul=ParagraphStyle('bul',fontName='DV',fontSize=7.6,leading=10,leftIndent=10,bulletIndent=2,spaceAfter=1.4,bulletFontName='DV',bulletFontSize=7.6),
 h1=ParagraphStyle('h1',fontName='DV-B',fontSize=15,leading=18,textColor=GREEN,spaceAfter=4),
 h2=ParagraphStyle('h2',fontName='DV-B',fontSize=10,leading=12.5,textColor=GREEN,spaceBefore=7,spaceAfter=3,keepWithNext=1),
 h3=ParagraphStyle('h3',fontName='DV-B',fontSize=8.4,leading=10.6,textColor=colors.HexColor('#1B6B40'),spaceBefore=5,spaceAfter=2,keepWithNext=1),
 cell=ParagraphStyle('cell',fontName='DV',fontSize=6.8,leading=8.6),
 cellh=ParagraphStyle('cellh',fontName='DV-B',fontSize=6.8,leading=8.6,textColor=colors.white),
 cap=ParagraphStyle('cap',fontName='DV-I',fontSize=6.6,leading=8.4,textColor=colors.HexColor('#333333'),spaceAfter=5),
 lab=ParagraphStyle('lab',fontName='DV-B',fontSize=7.6,leading=10.2,spaceAfter=2,keepWithNext=1,textColor=colors.HexColor('#333333')),
)
def esc(t):
    import re as _r
    t=_r.sub(r'\)\s+([.,])',r')\1',t)
    return escape(t)
class Doc(BaseDocTemplate):
    def __init__(s,fn,**kw):
        super().__init__(fn,pagesize=landscape(A4),leftMargin=M,rightMargin=M,topMargin=TOP,bottomMargin=BOT,
            title='EV & Hybrid Master Technician Handbook – Module 1: Electrical Principles, Measurement & Diagnosis',author='',**kw)
        fr=[Frame(M,BOT,CW,H-TOP-BOT,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='L'),
            Frame(M+CW+GUT,BOT,CW,H-TOP-BOT,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='R')]
        full=Frame(M,BOT,W-2*M,H-TOP-BOT,id='F')
        s.addPageTemplates([PageTemplate(id='two',frames=fr,onPage=s.deco),PageTemplate(id='full',frames=[full],onPage=s.deco_cover)])
    def deco(s,c,d):
        c.saveState()
        c.setFillColor(GREEN);c.rect(0,H-26,W,26,stroke=0,fill=1)
        c.setFillColor(ORANGE);p=c.beginPath();p.moveTo(0,H);p.lineTo(26,H);p.lineTo(0,H-26);p.close();c.drawPath(p,stroke=0,fill=1)
        c.setFillColor(colors.white);c.setFont('DV-B',7.5)
        c.drawString(36,H-17,'EV & HYBRID MASTER TECHNICIAN HANDBOOK')
        c.drawRightString(W-M,H-17,HDR_R)
        c.setStrokeColor(GREEN);c.setLineWidth(.6);c.line(M,BOT-8,W-M,BOT-8)
        c.setFillColor(colors.HexColor('#444444'));c.setFont('DV',7)
        c.drawString(M,BOT-19,FTR_L)
        c.drawRightString(W-M,BOT-19,'Page %d'%d.page)
        c.setFillColor(ORANGE);c.rect(W-M-3,BOT-24,3,3,stroke=0,fill=1)
        c.restoreState()
    def deco_cover(s,c,d):
        c.saveState();c.setFillColor(GREEN);c.rect(0,0,W,H,stroke=0,fill=1)
        c.setFillColor(ORANGE);p=c.beginPath();p.moveTo(W,H);p.lineTo(W-120,H);p.lineTo(W,H-120);p.close();c.drawPath(p,stroke=0,fill=1)
        c.restoreState()
    def afterFlowable(s,f):
        if getattr(f,'_toc',None):
            s.notify('TOCEntry',(f._toc[0],f._toc[1],s.page))
def P(t,st='body'): return Paragraph(t,S[st])
def eqflow(src,size=11):
    parts=[]
    for latex,boxed in EQ.split_eq2(src):
        if '=' not in latex and '\\' not in latex and re.search(r'[A-Za-z]{5,}',latex):
            parts.append(P(esc(latex),'lab')); continue
        try: path,_=EQ.render(latex,size)
        except Exception as e:
            print('EQ FAIL',latex,str(e)[:80]); path=None
        if path is None: 
            parts.append(P('<font color="red">[EQUATION RENDER ERROR]</font>')); continue
        im=PI.open(path); w,h=im.size; sc=72/300
        iw,ih=w*sc,h*sc
        if iw>CW-24: ih*= (CW-24)/iw; iw=CW-24
        img=Image(path,width=iw,height=ih)
        t=Table([[img]],colWidths=[CW-6])
        st=[('ALIGN',(0,0),(-1,-1),'LEFT'),('LEFTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]
        if boxed: st+=[('BOX',(0,0),(-1,-1),0.9,GREEN),('BACKGROUND',(0,0),(-1,-1),LG)]
        t.setStyle(TableStyle(st)); parts.append(t); parts.append(Spacer(1,2))
    return parts
def mathcell(latex): # inline stacked formula as image for table cells
    path,_=EQ.render(latex,9.5)
    im=PI.open(path); w,h=im.size; sc=72/300
    return Image(path,width=w*sc,height=h*sc,hAlign='LEFT')
def tableflow(rows,widths=None):
    if not rows: return []
    n=max(len(r) for r in rows)
    data=[]
    for ri,r in enumerate(rows):
        r=list(r)+['']*(n-len(r))
        data.append([ (c if not isinstance(c,str) else Paragraph(esc(c),S['cellh'] if ri==0 else S['cell'])) for c in r])
    if widths is None: widths=[(CW-4)/n]*n
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),GREEN),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9db8a8')),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LG]),
        ('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
    return [t,Spacer(1,5)]
def figure(path,caption,maxw=None,maxh=150):
    im=PI.open(path); w,h=im.size
    maxw=maxw or CW-4
    sc=min(maxw/w,maxh/h); iw,ih=w*sc,h*sc
    return KeepTogether([Image(path,width=iw,height=ih,hAlign='CENTER'),Spacer(1,2),Paragraph(caption,S['cap'])])
