"""Module 7 final assembly: cover, contents, lessons 7.1-7.19 running on."""
import re
from common import *
import common as C
import gen
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.platypus import NextPageTemplate,CondPageBreak
from task1 import build_task1
from task2 import build_task2
from task3 import build_task3
from task4 import build_task4
from task5 import build_task5
from task6 import build_task6

NAME='EV_Hybrid_Handbook_Module_7_Complete_Vehicle_DTC_Analysis.pdf'

class Book(gen.Doc):
    def afterFlowable(s,f):
        t=getattr(f,'_toc',None)
        if not t: return
        level,text=t; key='k%d'%abs(hash(text))
        s.canv.bookmarkPage(key)
        s.canv.addOutlineEntry(text,key,level=level,closed=(level==0))
        s.notify('TOCEntry',(level,esc(text),s.page,key))

def walk(f):
    if isinstance(f,KeepTogether):
        for x in f._content: walk(x)
    elif isinstance(f,Paragraph) and f.style.name=='h2':
        x=f.getPlainText()
        if re.match(r'^7\.\d+\.\d+ ',x): f._toc=(1,x)

def cover():
    def st(n,size,lead,color=colors.white,after=8,font='DV-B'):
        return ParagraphStyle(n,fontName=font,fontSize=size,leading=lead,textColor=color,spaceAfter=after)
    return [Spacer(1,130),Paragraph('EV &amp; HYBRID MASTER TECHNICIAN HANDBOOK',st('c1',13,17,ORANGE,18)),
        Paragraph('MODULE 7 – COMPLETE VEHICLE<br/>DTC ANALYSIS',st('c2',30,38,after=22)),
        Paragraph('Diagnostic trouble codes, status and recorded data, system-by-system fault analysis,<br/>multi-fault diagnosis and complete workshop cases',st('c3',11,16,after=0,font='DV'))]

def main():
    FIG[0]=0
    body=[]
    for b in (build_task1,build_task2,build_task3,build_task4,build_task5,build_task6):
        if body: body.append(CondPageBreak(170))
        body+=[CondPageBreak(170) if isinstance(f,PageBreak) else f for f in b()]
    def is_table(f):
        if isinstance(f,KeepTogether): return bool(f._content) and is_table(f._content[0])
        return isinstance(f,Table)
    n=0
    for f,g in zip(body,body[1:]):
        if isinstance(f,Paragraph) and f.style.name=='body' and len(f.getPlainText())<90 and (is_table(g) or f.getPlainText().rstrip().endswith(':')): f._lead=True; n+=1
    print('lead-ins kept with tables',n)
    body=glue(body)
    for f in body: walk(f)
    S['h1'].spaceBefore=12
    toc=TableOfContents(dotsMinLevel=0)
    toc.levelStyles=[ParagraphStyle('t0',fontName='DV-B',fontSize=8,leading=11,spaceBefore=4.5,textColor=GREEN,leftIndent=0,rightIndent=4),
                     ParagraphStyle('t1',fontName='DV',fontSize=7,leading=9,leftIndent=10,rightIndent=4)]
    story=cover()+[NextPageTemplate('two'),PageBreak(),Paragraph('Contents',S['h1']),toc,PageBreak()]+body
    d=Book(os.path.join(BUILD,NAME))
    d.title='EV & Hybrid Master Technician Handbook – Module 7: Complete Vehicle DTC Analysis'
    # cover is the first template
    d.pageTemplates.reverse()
    d.multiBuild(story)
    print('figures',FIG[0])
if __name__=='__main__': main()
