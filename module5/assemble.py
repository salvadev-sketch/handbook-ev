"""Module 5 final assembly: cover, contents, lessons 5.1-5.40 running on."""
import glob,os,re,sys
from common import *
import common as C
import gen
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.platypus import NextPageTemplate,CondPageBreak
import build as B

NAME='EV_Hybrid_Handbook_Module_5_EV_Charging_Thermal_Management.pdf'
FILES=['01_05','06_09','10_14','15_20','21_25','26_30','31_35','36_40']

class Book(gen.Doc):
    def afterFlowable(s,f):
        t=getattr(f,'_toc',None)
        if not t: return
        level,text=t; key='k%d'%abs(hash(text))
        s.canv.bookmarkPage(key)
        s.canv.addOutlineEntry(text,key,level=level,closed=(level==0))
        s.notify('TOCEntry',(level,C.esc(text),s.page,key))

def walk(f):
    if isinstance(f,KeepTogether):
        for x in f._content: walk(x)
    elif isinstance(f,Paragraph) and f.style.name=='h2':
        x=f.getPlainText()
        if re.match(r'^5\.\d+\.\d+ ',x): f._toc=(1,x)

def cover():
    def st(n,size,lead,color=colors.white,after=8,font='DV-B'):
        return ParagraphStyle(n,fontName=font,fontSize=size,leading=lead,textColor=color,spaceAfter=after)
    return [Spacer(1,130),Paragraph('EV &amp; HYBRID MASTER TECHNICIAN HANDBOOK',st('c1',13,17,ORANGE,18)),
        Paragraph('MODULE 5 – EV CHARGING &amp;<br/>THERMAL MANAGEMENT',st('c2',30,38,after=22)),
        Paragraph('AC and DC charging, charging signals and communication, battery, motor and power-electronics<br/>cooling and heating, thermal diagnosis and workshop cases',st('c3',11,16,after=0,font='DV'))]

def main():
    here=os.path.dirname(os.path.abspath(__file__))
    FIG[0]=0
    body=[]; st={}
    for n in FILES:
        if body: body.append(CondPageBreak(170))
        body+=B.parse(os.path.join(here,'lessons_%s.txt'%n),st)
    for f,g in zip(body,body[1:]):
        if isinstance(f,Paragraph) and f.style.name=='body' and len(f.getPlainText())<90 and (B.is_table(g) or f.getPlainText().endswith(':')): f._lead=True
    body=glue(body)
    for f in body: walk(f)
    S['h1'].spaceBefore=12
    toc=TableOfContents(dotsMinLevel=0)
    toc.tableStyle=TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0)])
    toc.levelStyles=[ParagraphStyle('t0',fontName='DV-B',fontSize=8,leading=11,spaceBefore=4.5,textColor=GREEN,leftIndent=0,rightIndent=4),
                     ParagraphStyle('t1',fontName='DV',fontSize=7,leading=9,leftIndent=10,rightIndent=4)]
    story=cover()+[NextPageTemplate('two'),PageBreak(),Paragraph('Contents',S['h1']),toc,PageBreak()]+body
    d=Book(os.path.join(BUILD,NAME))
    d.title='EV & Hybrid Master Technician Handbook – Module 5: EV Charging & Thermal Management'
    d.pageTemplates.reverse()
    d.multiBuild(story)
    print('figures',FIG[0])
if __name__=='__main__': main()
