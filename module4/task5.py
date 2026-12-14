import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
import task2
from task1 import *
class Ramp(Flowable):
    DATA=[(0,0),(0.2,35),(0.4,75),(0.6,115),(0.8,150)]
    def __init__(s): super().__init__(); s.width=CW-4; s.height=130
    def draw(s):
        c=s.canv; x0,y0,w,h=42,24,s.width-60,92
        c.setFont('DV',6.5); c.setStrokeColor(colors.HexColor('#cccccc')); c.setLineWidth(.4)
        for v in (0,50,100,150):
            y=y0+h*v/150; c.line(x0,y,x0+w,y); c.setFillColor(colors.black); c.drawRightString(x0-4,y-2,str(v))
        pts=[(x0+w*t/0.8,y0+h*v/150) for t,v in s.DATA]
        c.setStrokeColor(GREEN); c.setLineWidth(1.6)
        for a,b in zip(pts,pts[1:]): c.line(*a,*b)
        for (t,v),(x,y) in zip(s.DATA,pts):
            c.setFillColor(ORANGE); c.circle(x,y,2.5,stroke=0,fill=1)
            c.setFillColor(colors.black); c.drawCentredString(x,y0-10,'%.1f s'%t)
            if v: c.drawRightString(x-3,y+4,'%d N·m'%v)
        c.setFont('DV-B',6.8); c.drawString(0,s.height-6,'Motor torque (N·m)'); c.drawRightString(x0+w,2,'Time after launch request')
T.DIAG.update(ramp=Ramp,
 ev=[('ELECTRIC PROPULSION (battery discharges)',['HV battery','Inverter','Traction/motor','Reduction gear/and differential','Wheels'],'>>>>'),
     ('REGENERATION (battery charges)',['Wheels','Motor as/generator','Inverter','HV battery'],'>>>')])
if __name__=='__main__':
    T.FIG[0]=12
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task5.txt')))
    print('figures',T.FIG[0])
