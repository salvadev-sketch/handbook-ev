import os,sys,math
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
from task1 import *
class Planet(Flowable):
    def __init__(s): super().__init__(); s.width=CW-4; s.height=170
    def draw(s):
        c=s.canv; cx,cy=105,85; R=72; rs=R*30/78; rp=(R-rs)/2; d=rs+rp
        c.setStrokeColor(GREEN); c.setLineWidth(5); c.circle(cx,cy,R+3,stroke=1,fill=0)
        c.setLineWidth(1); c.circle(cx,cy,R,stroke=1,fill=0)
        pts=[(cx+d*math.cos(math.radians(a)),cy+d*math.sin(math.radians(a))) for a in (90,210,330)]
        c.setStrokeColor(GREEN); c.setLineWidth(1); c.setFillColor(LG)
        c.circle(cx,cy,rs,stroke=1,fill=1)
        for x,y in pts: c.circle(x,y,rp,stroke=1,fill=1)
        c.setStrokeColor(ORANGE); c.setLineWidth(3)
        for x,y in pts: c.line(cx,cy,x,y)
        c.setFillColor(ORANGE)
        for x,y in pts+[(cx,cy)]: c.circle(x,y,3,stroke=0,fill=1)
        c.setFont('DV-B',6.8); c.setStrokeColor(colors.HexColor('#555555')); c.setLineWidth(.5)
        def lab(y,text,px,py):
            c.line(px,py,210,y+2); c.setFillColor(colors.black); c.drawString(213,y,text)
        lab(150,'Ring gear (MG2 and final drive)',cx+R*math.cos(math.radians(50)),cy+R*math.sin(math.radians(50)))
        lab(112,'Planet gear',pts[0][0]+rp*.6,pts[0][1])
        lab(80,'Sun gear (MG1)',cx+8,cy-4)
        lab(38,'Planet carrier (engine)',(cx+pts[2][0])/2,(cy+pts[2][1])/2)
T.DIAG.update(
 series=[('ENGINE-GENERATOR TO WHEELS',['Engine','Generator','DC link and/inverter','Traction/motor','Final drive/and wheels'],'>>=='),
         ('BATTERY AT THE DC LINK',['HV battery','DC link and/inverter'],'=')],
 parallel=[('ENGINE PATH',['Engine','Clutch or/coupling','Transmission','Differential/and wheels'],'>>>'),
           ('ELECTRIC PATH',['HV battery','Inverter','Motor-/generator','Coupling point/above'],'===')],
 split=[('MECHANICAL PATH',['Engine','Planetary/power split','Final drive','Wheels'],'>>>'),
        ('ELECTRICAL PATH',['Planetary/power split','MG1','Inverter','MG2','Final drive'],'>>>>'),
        ('BATTERY BUFFER',['HV battery','Inverter'],'=')],
 planet=Planet)
if __name__=='__main__':
    T.FIG[0]=4
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task2.txt')))
    print('figures',T.FIG[0])
