"""Module 6 renderer: compact chapter markup -> two-column pages (reuses pipeline/gen.py, eq.py)."""
import sys,os,re
sys.path.insert(0,'.')
import gen
gen.HDR_R='MODULE 6 – ELECTRONICS, NETWORKS, PROGRAMMING, SECURITY & ADAS'
gen.FTR_L='Module 6 · Electronics, Networks, Programming, Security & ADAS'
from gen import *
from reportlab.graphics.shapes import Drawing,Rect,Line,String,Polygon,Circle,PolyLine
FIG=[0]
def md(t):
    t=esc(t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    return re.sub(r'\b([VTDP])_(on|in|ref|period|out|loss|service)\b',r'<i>\1</i><sub>\2</sub>',t)
def eqn(src):
    path,_=EQ.render(src,10)
    w,h=PI.open(path).size; w*=.24;h*=.24
    if w>CW-24: h*=(CW-24)/w; w=CW-24
    t=Table([[Image(path,width=w,height=h)]],colWidths=[CW-6])
    t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),.8,GREEN),('BACKGROUND',(0,0),(-1,-1),LG),('LEFTPADDING',(0,0),(-1,-1),10)]))
    return [t,Spacer(1,4)]
def box(d,x,y,w,h,label):
    d.add(Rect(x,y,w,h,fillColor=LG,strokeColor=GREEN))
    d.add(String(x+w/2,y+h/2-2.5,label,fontName='DV',fontSize=6.5,textAnchor='middle'))
def ln(d,*p):
    for i in range(0,len(p)-2,2): d.add(Line(*p[i:i+4],strokeColor=colors.black,strokeWidth=.9))
def tx(d,x,y,s,a='start'): d.add(String(x,y,s,fontName='DV',fontSize=6.5,textAnchor=a))
def gnd(d,x,y):
    for i,w in enumerate((8,5,2)): ln(d,x-w,y-3*i,x+w,y-3*i)
def draw(name):
    d=Drawing(CW-4,112)
    if name=='ntc':
        tx(d,100,104,'ECU 5 V reference','middle');ln(d,100,100,100,92);box(d,70,70,60,22,'Pull-up resistor')
        ln(d,100,70,100,42);d.add(Circle(100,56,2,fillColor=colors.black));ln(d,100,56,190,56);box(d,190,45,70,22,'ECU ADC input');tx(d,145,60,'Signal','middle')
        box(d,70,20,60,22,'NTC sensor');ln(d,100,20,100,12);gnd(d,100,12)
    elif name=='drivers':
        for x,title in ((70,'Low-side'),(260,'High-side')):
            tx(d,x,106,title+' switching','middle');tx(d,x,95,'Battery +','middle')
            low=title=='Low-side'
            ln(d,x,93,x,85);box(d,x-35,63,70,22,'Load' if low else 'ECU switch');ln(d,x,63,x,48)
            box(d,x-35,26,70,22,'ECU switch' if low else 'Load');ln(d,x,26,x,12);gnd(d,x,12)
    elif name=='ecucomm':
        d.height=150
        box(d,120,62,140,30,'ECU microcontroller (MCU)')
        for x,a,b in((60,'SPI','Fast peripherals'),(190,'I2C','Two-wire peripherals'),(320,'UART','Serial / service')):
            box(d,x-52,124,104,22,a+': '+b); ln(d,x,124,x,108,190,108,190,92)
        ln(d,190,62,190,46,95,46,95,32);ln(d,190,46,285,46,285,32)
        box(d,45,10,100,22,'CAN / LIN transceiver');box(d,235,10,100,22,'Ethernet PHY')
        tx(d,95,0,'to vehicle networks','middle');tx(d,285,0,'to vehicle network','middle')
    elif name=='canwave':
        d.height=136
        Y=lambda v:8+(v-1.0)*40
        for v,l in((3.5,'3.5 V'),(2.5,'2.5 V'),(1.5,'1.5 V')):
            d.add(Line(34,Y(v),330,Y(v),strokeColor=colors.grey,strokeDashArray=[2,2],strokeWidth=.5));tx(d,6,Y(v)-2,l)
        H=[];L=[];x=34
        for w,dom in((50,0),(40,1),(30,0),(60,1),(36,0),(30,1),(50,0)):
            H+=[x,Y(3.5 if dom else 2.5),x+w,Y(3.5 if dom else 2.5)];L+=[x,Y(1.5 if dom else 2.5),x+w,Y(1.5 if dom else 2.5)];x+=w
        d.add(PolyLine(H,strokeColor=ORANGE,strokeWidth=1.6));d.add(PolyLine(L,strokeColor=GREEN,strokeWidth=1.6))
        tx(d,335,Y(3.0),'CAN-H (orange)');tx(d,335,Y(2.0),'CAN-L (green)')
        tx(d,59,Y(3.8),'recessive','middle');tx(d,104,Y(3.8),'dominant','middle')
    elif name=='term':
        d.height=100
        ln(d,40,80,340,80);ln(d,40,30,340,30);tx(d,190,86,'CAN-H','middle');tx(d,190,18,'CAN-L','middle')
        for x in(40,340): ln(d,x,80,x,68);box(d,x-24,42,48,26,'120 Ω');ln(d,x,42,x,30)
        for x in(130,250): ln(d,x,80,x,66);box(d,x-30,44,60,22,'ECU');ln(d,x,44,x,30)
        tx(d,190,4,'Power off, between CAN-H and CAN-L: about 60 Ω','middle')
    elif name in('linframe','flexcycle'):
        d.height=62
        parts=[('Break',52),('Sync 0x55',62),('PID',52),('Data (up to 8 bytes)',132),('Checksum',62)] if name=='linframe' else [('Static segment',150),('Dynamic segment',115),('Symbol window',62),('NIT',34)]
        x=8
        for a,w in parts: box(d,x,20,w,24,a);x+=w
        if name=='linframe':
            tx(d,91,50,'Header (sent by master)','middle');tx(d,297,50,'Response (publishing node)','middle');ln(d,8,47,174,47);ln(d,176,8,176,47)
        else:
            tx(d,191,50,'One communication cycle, then it repeats','middle');tx(d,83,8,'fixed slots','middle');tx(d,215,8,'mini-slots','middle')
    elif name=='gateway':
        d.height=132
        box(d,130,54,120,28,'Central gateway')
        for x,y,a in((8,104,'Powertrain CAN'),(132,104,'Body CAN'),(256,104,'Diagnostic network'),(8,8,'Chassis network'),(132,8,'Automotive Ethernet'),(256,8,'LIN via body ECU')):
            box(d,x,y,116,24,a); ln(d,x+58,y if y>50 else y+24,190,82 if y>50 else 54)
    elif name=='errstate':
        d.height=112
        for x,a in((6,'Error active'),(146,'Error passive'),(286,'Bus-off')): box(d,x,48,92,26,a)
        ln(d,98,61,146,61);ln(d,140,65,146,61,140,57);ln(d,238,61,286,61);ln(d,280,65,286,61,280,57)
        tx(d,122,80,'TEC or REC ≥ 128','middle');tx(d,262,80,'TEC ≥ 256','middle')
        ln(d,332,48,332,20,52,20,52,48);ln(d,48,42,52,48,56,42)
        tx(d,192,9,'Recovery: 128 × 11 recessive bits (classical CAN), subject to ECU strategy','middle')
    elif name=='fdframe':
        d.height=70
        x=6
        for a,w,fast in(('SOF',28,0),('Arbitration',66,0),('Control',52,0),('Data (0–64 bytes)',116,1),('CRC',44,1),('ACK',32,0),('EOF',32,0)):
            d.add(Rect(x,26,w,24,fillColor=colors.HexColor('#FFE0BD') if fast else LG,strokeColor=GREEN));tx(d,x+w/2,35.5,a,'middle');x+=w
        tx(d,79,57,'Nominal bit rate','middle');tx(d,232,57,'Faster data phase (if BRS set)','middle');tx(d,344,57,'Nominal','middle')
        tx(d,190,10,'Simplified; field widths and switching points are not to scale','middle')
    elif name=='torque':
        d.height=170
        for i,(a) in enumerate(('Accelerator pedal sensor: driver demand','VCU: calculates requested torque','BMS: discharge power limit','Inverter: controls phase currents','Traction motor: actual torque')):
            y=146-i*34; box(d,80,y,230,22,a)
            if i: ln(d,195,y+34,195,y+22)
    elif name in('regen','daq'):
        steps=('Vehicle kinetic energy','Traction motor acts as generator','Inverter: AC to DC bus','HV battery, within charge limits') if name=='regen' else ('Physical quantity and sensor','Signal conditioning: protect, filter, scale','ADC: sample, quantise, encode','ECU software: calibrate, validate','Control decision and output')
        n=len(steps); d.height=n*32
        for i,a in enumerate(steps):
            y=d.height-24-i*32; box(d,70,y,240,22,a)
            if i: ln(d,190,y+32,190,y+22); ln(d,186,y+26,190,y+22,194,y+26)
    elif name=='expfilter':
        d.height=130
        X=lambda i:40+i*55; Y=lambda v:14+(v-8)*8
        ln(d,40,120,40,14,330,14)
        for v in(10,15,20): tx(d,24,Y(v)-2,'%d A'%v)
        d.add(PolyLine([X(0),Y(10),X(0),Y(20),X(5),Y(20)],strokeColor=ORANGE,strokeWidth=1.4))
        y=10.0;P=[]
        for i in range(6):
            if i: y=.25*20+.75*y
            P+=[X(i),Y(y)];d.add(Circle(X(i),Y(y),2.5,fillColor=GREEN));tx(d,X(i),Y(y)-11,'%.1f'%y,'middle');tx(d,X(i),4,'n = %d'%i,'middle')
        d.add(PolyLine(P,strokeColor=GREEN,strokeWidth=1.4));tx(d,335,Y(20)-2,'raw input');tx(d,335,Y(y)-2,'filtered')
    elif name=='errors':
        d.height=132
        X=lambda v:40+v*.8; Y=lambda v:14+v*.34
        ln(d,40,128,40,14,310,14);tx(d,175,2,'Actual value (V)','middle');tx(d,4,122,'Measured')
        for f,c,l,dy in((lambda v:v,colors.grey,'ideal',-10),(lambda v:v+25,ORANGE,'offset: constant shift',0),(lambda v:v*1.15,GREEN,'gain: grows with value',8)):
            d.add(Line(X(0),Y(f(0)),X(300),Y(f(300)),strokeColor=c,strokeWidth=1.4));tx(d,X(300)+4,Y(f(300))+dy*.3-2,l)
    elif name=='loop':
        d.height=96
        for x,a in((8,'Setpoint'),(104,'Controller'),(200,'Actuator'),(296,'Process')): box(d,x,56,72,26,a)
        for x in(80,176,272): ln(d,x,69,x+24,69); ln(d,x+19,73,x+24,69,x+19,65)
        box(d,200,8,72,24,'Sensor');ln(d,332,56,332,20,272,20);ln(d,200,20,140,20,140,56);ln(d,136,50,140,56,144,50)
        tx(d,92,40,'feedback','middle');tx(d,92,74,'','middle')
    elif name=='states':
        d.height=206
        for i,a in enumerate(('Sleep','Wake-up','Self-check','Ready','Active')):
            y=180-i*40; box(d,40,y,130,22,a)
            if i: ln(d,105,y+40,105,y+22); ln(d,101,y+27,105,y+22,109,y+27)
        for i,a in enumerate(('wake request','initialisation successful','safety conditions valid','drive authorisation')): tx(d,112,168-i*40,a)
        box(d,240,20,128,22,'Fault / protection');ln(d,170,31,240,31);ln(d,234,35,240,31,234,27);tx(d,205,35,'critical fault','middle')
        ln(d,304,42,304,71,170,71);ln(d,176,75,170,71,176,67);tx(d,240,75,'recovery conditions met','middle')
    elif name=='chain':
        d.height=50
        for x,a in((10,'Fault: damaged sensor wire'),(136,'Error: wrong computed value'),(262,'Failure: function lost')):
            box(d,x,10,108,28,'');tx(d,x+54,27,a.split(':')[0],'middle');tx(d,x+54,17,a.split(': ')[1],'middle')
        for x in(118,244): ln(d,x,24,x+18,24);ln(d,x+13,28,x+18,24,x+13,20)
    elif name=='power':
        d.height=196
        box(d,100,172,190,20,'Vehicle 12 V / 24 V: battery, ignition, wake-up')
        box(d,100,136,190,20,'Input protection: polarity, transients, overvoltage')
        box(d,100,100,190,20,'Regulation: switching, linear, filtering')
        for y in(172,136): ln(d,195,y,195,y-16)
        ln(d,195,100,195,84);ln(d,47,84,337,84)
        for x,a,b in((47,'5 V rail','Sensor references'),(144,'3.3 V rail','MCU, digital logic'),(240,'Core rail','Processor core'),(337,'Other rails','Drivers, comms')):
            ln(d,x,84,x,64);box(d,x-45,44,90,20,a);tx(d,x,32,b,'middle')
    elif name=='vdrop':
        box(d,30,62,80,26,'Battery');tx(d,100,92,'+','middle');tx(d,40,92,'−','middle')
        box(d,240,62,80,26,'Load (operating)');ln(d,100,88,100,104,310,104,310,88)
        ln(d,250,62,250,48,40,48,40,62);tx(d,165,52,'Ground path under test','middle')
        ln(d,250,48,250,20,185,20);ln(d,40,48,40,20,105,20);d.add(Circle(145,20,14,fillColor=LG,strokeColor=GREEN));tx(d,145,18,'V DC','middle')
        ln(d,105,20,131,20);ln(d,159,20,185,20);tx(d,45,8,'Black probe: battery −');tx(d,245,8,'Red probe: load ground side')
    elif name=='brownout':
        d.height=150
        Y=lambda v:14+v*8.6
        ln(d,40,140,40,14,370,14)
        for v,l in((13.8,'13.8 V normal'),(9.0,'9.0 V undervoltage'),(8.0,'8.0 V restart'),(6.5,'6.5 V reset')):
            d.add(Line(40,Y(v),300,Y(v),strokeColor=colors.grey,strokeDashArray=[3,2],strokeWidth=.6));tx(d,304,Y(v)-2,l)
        d.add(PolyLine([40,Y(13.8),80,Y(13.8),120,Y(6.0),165,Y(6.0),200,Y(7.2),235,Y(7.2),265,Y(8.6),300,Y(13.8)],strokeColor=ORANGE,strokeWidth=1.8))
        tx(d,142,Y(6.0)-11,'6.0 V: reset','middle');tx(d,218,Y(5.2),'7.2 V: held','middle');tx(d,355,4,'time','middle');tx(d,4,142,'Supply')
    elif name=='watchdog':
        d.height=110
        X=lambda t:20+t*2.4
        for y,l,ts in((80,'Normal: refreshed every 30 ms',(0,30,60,90,120)),(32,'Fault: software stuck at 40 ms',(0,30))):
            tx(d,20,y+18,l);ln(d,X(0),y,X(140),y)
            for t in ts: d.add(Circle(X(t),y,3,fillColor=GREEN));tx(d,X(t),y-11,'%d ms'%t,'middle')
        d.add(Circle(X(40),32,3,fillColor=ORANGE));d.add(Circle(X(130),32,4,fillColor=colors.red));tx(d,X(130),21,'130 ms timeout','middle')
    elif name=='duty':
        d.height=112
        X=lambda t:40+t*14; lo,hi=26,84
        ln(d,40,100,40,lo-8,X(20)+10,lo-8)
        tx(d,34,hi-2,'5 V','end');tx(d,34,lo-2,'0 V','end')
        P=[]
        for k in (0,10):
            P+=[X(k),lo,X(k),hi,X(k+6),hi,X(k+6),lo,X(k+10),lo]
        d.add(PolyLine(P,strokeColor=GREEN,strokeWidth=1.8))
        ln(d,X(0),96,X(10),96);tx(d,X(5),101,'Period T = 10 ms','middle')
        ln(d,X(0),hi+6,X(6),hi+6);tx(d,X(3),hi-12,'ON 6 ms','middle')
        tx(d,X(18),lo+18,'D = 60 %','middle');tx(d,X(10),6,'time (schematic)','middle')
    elif name=='hbridge':
        d.height=136
        for x in(110,270):
            ln(d,x,122,x,100);ln(d,x,78,x,60,x,42);ln(d,x,20,x,14)
        ln(d,110,122,270,122);ln(d,110,14,270,14)
        for x,y,a in((75,78,'Upper-left'),(235,78,'Upper-right'),(75,20,'Lower-left'),(235,20,'Lower-right')): box(d,x,y,70,22,a)
        ln(d,110,60,150,60);box(d,150,48,80,24,'DC motor');ln(d,230,60,270,60)
        tx(d,190,126,'Supply +','middle');tx(d,190,2,'Ground','middle')
    elif name=='sharedref':
        d.height=118
        box(d,6,52,72,32,'ECU 5 V reference');ln(d,78,68,360,68);tx(d,220,98,'Shared 5 V reference line','middle')
        for x,a in((130,'Sensor A'),(230,'Sensor B'),(330,'Sensor C')):
            ln(d,x,68,x,50);box(d,x-35,28,70,22,a)
        d.add(Line(330,28,330,18,strokeColor=ORANGE,strokeWidth=1.6));gnd(d,330,18)
        tx(d,330,4,'wire shorted to ground','middle')
        tx(d,180,10,'A and B read wrongly too','middle')
    elif name=='emipath':
        d.height=118
        box(d,6,10,100,98,'Switching source');box(d,274,10,100,98,'Victim circuit')
        for y,a in((92,'Conducted: shared supply or ground'),(58,'Capacitive: fast dV/dt'),(24,'Inductive: fast di/dt')):
            ln(d,106,y,274,y);ln(d,268,y+4,274,y,268,y-4);tx(d,190,y+4,a,'middle')
    elif name=='eventline':
        d.height=92
        X=lambda t:30+t*.78
        ln(d,24,46,360,46)
        for i,(t,a,b) in enumerate(((0,'12 V supply drop','0 ms'),(80,'VCU reset','+80 ms'),(140,'CAN timeout','+140 ms'),(220,'Torque limit','+220 ms'),(400,'Warnings','+400 ms'))):
            d.add(Circle(X(t),46,3.5,fillColor=ORANGE if i==0 else GREEN,strokeColor=colors.black))
            up=i%2==0
            tx(d,X(t),64 if up else 32,a,'middle');tx(d,X(t),55 if up else 23,b,'middle')
        tx(d,190,6,'Relative time from the first event (example values)','middle')
    elif name=='dectree':
        d.height=124
        box(d,110,98,160,22,'Complaint: ECU communication lost');box(d,110,62,160,22,'Check ECU supply and ground')
        ln(d,190,98,190,84);ln(d,190,62,190,48,81,48,81,36);ln(d,190,48,299,48,299,36)
        box(d,6,12,150,24,'PASS: test the communication circuit');box(d,224,12,150,24,'FAIL: investigate supply or ground')
    elif name=='prepost':
        d.height=70
        box(d,20,30,120,24,'Pre-trigger: 5 s');box(d,140,30,56,24,'Event');box(d,196,30,170,24,'Post-trigger: 10 s')
        tx(d,80,16,'what led up to the fault','middle');tx(d,281,16,'what followed: reset, recovery, degraded mode','middle')
    else:
        tx(d,140,104,'Battery +','middle');ln(d,140,101,140,88,95,88,95,75);ln(d,140,88,200,88,200,66)
        box(d,65,53,60,22,'Coil');ln(d,95,53,95,40,140,40,140,30);ln(d,140,40,200,40,200,54)
        d.add(Polygon([193,54,207,54,200,66],fillColor=colors.black));ln(d,193,66,207,66);tx(d,212,58,'Flyback diode')
        box(d,105,14,70,18,'ECU switch');ln(d,140,32,140,30);ln(d,140,14,140,9);gnd(d,140,9)
        pass
    return d
def build(path):
    F=[];rows=[];L=open(path,encoding='utf-8').read().split('\n')+['']
    n=0
    for line in L:
        if line.startswith('|'):
            rows.append([re.sub(r'\*\*','',c) for c in line[1:].split('|')]);continue
        if rows:
            k=len(rows[0]); wd=[CW-4] if k==1 else None
            if k==2: wd=[(CW-4)*.36,(CW-4)*.64]
            if k==3: wd=[(CW-4)*.26,(CW-4)*.40,(CW-4)*.34]
            tb=tableflow([[re.sub(r'\b([VT])_(on|in|ref|period)\b',r'\1_\2',c) for c in r] for r in rows],wd)
            if len(rows)<=12: tb=[KeepTogether(tb)]
            F+=tb;rows=[];n=0
        if not line: continue
        if line.startswith('# '):
            h=Paragraph(md(line[2:]),S['h1']);h._toc=(0,line[2:]);F+=[CondPageBreak(130),h]
        elif line.startswith('## '): F+=[CondPageBreak(48),Paragraph(md(line[3:]),S['h2'])];n=0
        elif line.startswith('### '): F+=[CondPageBreak(40),Paragraph(md(line[4:]),S['h3'])];n=0
        elif line.startswith('$$'): F+=eqn(line[2:])
        elif line.startswith('+ '): n+=1;F.append(Paragraph(md(line[2:]),S['bul'],bulletText='%d.'%n))
        elif line.startswith('- '): F.append(Paragraph(md(line[2:]),S['bul'],bulletText='•'))
        elif line.startswith('> '):
            t=Table([[Paragraph(md(line[2:]),ParagraphStyle('co',parent=S['body'],spaceAfter=0))]],colWidths=[CW-4])
            t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FFF4E5')),('LINEBEFORE',(0,0),(0,-1),2.2,ORANGE)]))
            F+=[t,Spacer(1,4)]
        elif line.startswith('!'):
            spec,cap=line[1:].split(' ',1);FIG[0]+=1;cap='<b>Figure %d.</b> %s'%(FIG[0],md(cap))
            if spec.startswith('img:'): F.append(figure('img/%s.png'%spec[4:],cap,maxh=255 if spec in('img:p2121_1','img:p602_c','img:p381_0','img:p522_0') else 165))
            else: F.append(KeepTogether([draw(spec),Paragraph(cap,S['cap'])]))
        else: F.append(Paragraph(md(line),S['body']))
    for st in('h2','h3'): S[st].keepWithNext=0
    def ht(f):
        if isinstance(f,KeepTogether): return sum(ht(x) for x in f._content)
        if isinstance(f,CondPageBreak): return 0
        if isinstance(f,Paragraph): return min(f.wrap(CW,1000)[1],34)+f.style.spaceBefore
        return f.wrap(CW,1000)[1]
    G=[]
    for k,f in enumerate(F):
        if isinstance(f,Paragraph) and f.style.name in('h2','h3') and not(k and isinstance(F[k-1],Paragraph) and F[k-1].style.name=='h2'):
            need=70 if f.style.name=='h2' and isinstance(F[k+1],Paragraph) and F[k+1].style.name=='h3' else 26
            for nx in F[k+1:]:
                if isinstance(nx,CondPageBreak): continue
                need+=ht(nx)
                if not(isinstance(nx,Paragraph) and nx.style.name=='h3'): break
            G.append(CondPageBreak(min(need,420)))
        if isinstance(f,CondPageBreak) and f.height<130: continue
        G.append(f)
    return G
