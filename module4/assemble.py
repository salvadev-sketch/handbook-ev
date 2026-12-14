"""Build the complete Module 4 PDF: python3 assemble.py OUT.pdf (run from a scratch directory)."""
import os,sys,re,glob,subprocess,importlib,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
for n in range(2,9): importlib.import_module('task%d'%n)
from task1 import *
from reportlab.platypus import PageBreak
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import ParagraphStyle
from PIL import Image as PImg

# run each task build once so that it extracts its source images into the working directory
for n in range(1,9):
    subprocess.run([sys.executable,os.path.join(HERE,'task%d.py'%n),'_scratch.pdf'],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['pdfimages','-f','1524','-l','1536','-png',os.path.join(HERE,'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'),'img_m'],check=True)
big=[f for f in sorted(glob.glob('img_m-*.png')) if min(PImg.open(f).size)>100 and PImg.open(f).mode!='L']
PImg.open(big[2]).convert('RGB').save('img_motor_parts.png'); PImg.open(big[3]).convert('RGB').save('img_motor_exploded.png')

# collect lessons
lessons={}
for n in range(1,9):
    text=open(os.path.join(HERE,'task%d.txt'%n),encoding='utf-8').read()
    for block in re.split(r'(?m)^(?=# 4\.\d+ )',text):
        m=re.match(r'# 4\.(\d+) ',block)
        if m: lessons[int(m[1])]=block.rstrip()+'\n'
assert sorted(lessons)==list(range(1,33)),sorted(lessons)
# reading order: source lessons 4.1-4.24, then the four Book 2 system lessons, then diagnosis
order=list(range(1,25))+[29,30,31,32]+[25,26,27,28]
new={old:i+1 for i,old in enumerate(order)}
def renum(t):
    return re.sub(r'(?m)(^# |[Ll]essons? )4\.(\d+)',lambda m:'%s4.%d'%(m[1],new[int(m[2])]),t)
# two motor photos in the motor-generator lesson; the control diagram's figure number moves from 10 to 12
photos=('!img img_motor_exploded.png|Exploded view of a liquid-cooled motor-generator: stator, magnet rotor, bearings, resolver and housing.|170\n'
        '!img img_motor_parts.png|Stator assembly (left) and rotor with its geared output shaft (right).|140\n')
assert '\n## Motoring\n' in lessons[12]
lessons[12]=lessons[12].replace('\n## Motoring\n','\n'+photos+'## Motoring\n')
body=''.join(renum(lessons[o]) for o in order).replace('Figure 4.10','Figure 4.12')
open('module4_full.txt','w',encoding='utf-8').write(body)

class Module4(Doc):
    def __init__(s,fn):
        super().__init__(fn); s.title='EV & Hybrid Master Technician Handbook – Module 4: Hybrid Systems & Powertrain Diagnosis'
toc=TableOfContents(dotsMinLevel=0)
toc.levelStyles=[ParagraphStyle('toc0',fontName='DV',fontSize=8.4,leading=12)]
ct=ParagraphStyle('ct',fontName='DV-B',fontSize=13,leading=18,textColor=GREEN,spaceAfter=8)
front=[Paragraph('MODULE 4 – HYBRID SYSTEMS &amp; POWERTRAIN DIAGNOSIS<br/>Contents',ct),toc,PageBreak()]
T.FIG[0]=0
story=T.parse('module4_full.txt')
while story and type(story[-1]).__name__=='Spacer': story.pop()
from reportlab.platypus import CondPageBreak
while story and isinstance(story[-1],(Spacer,CondPageBreak)): story.pop()
inner=getattr(story[-1],'_content',None)   # the spacer after the last table would open a blank page
while inner and isinstance(inner[-1],Spacer): inner.pop()
Module4(sys.argv[1]).multiBuild(front+story)
print('lessons',len(order),'figures',T.FIG[0])
