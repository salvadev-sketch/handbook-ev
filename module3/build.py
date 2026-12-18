"""Module 3 builder: lesson text files -> flowables -> PDF. Usage: python3 build.py TASK FIRSTFILE..."""
import sys,os,re
from common import *
from common import _canvas,_save
import numpy as np
from reportlab.platypus import CondPageBreak
def fig_wave():
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.1,0.18,0.87,0.70])
    t=np.linspace(0,40,800); v=325*np.sin(2*np.pi*50*t/1000)
    ax.plot(t,v,color=G,lw=1.3)
    for y,l,c,ls in [(325,'±325 V peak',O,'--'),(230,'230 V RMS','#444444',':'),(-325,None,O,'--')]:
        ax.axhline(y,color=c,lw=0.8,ls=ls,label=l)
    ax.legend(fontsize=6,loc='lower center',bbox_to_anchor=(0.5,1.0),ncol=2,frameon=False)
    ax.axhline(0,color='#888888',lw=0.6); ax.set_ylim(-430,430); ax.set_xlim(0,40)
    ax.set_xlabel('Time (ms)',fontsize=6.5); ax.set_ylabel('Voltage (V)',fontsize=6.5); ax.tick_params(labelsize=6)
    return _save(fig,'wave')
import xml.sax.saxutils as X
def subs(t): return re.sub(r'\b([A-Za-z])_(\{?)([A-Za-z]+)',r'\1<sub>\3</sub>',X.escape(t))
esc=subs; gen.esc=subs
import common; common.esc=subs
def fig_curve():
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.1,0.19,0.87,0.77])
    x=[10,20,30,40,50,60,70,80,90,100]; y=[130,150,150,145,135,120,100,75,45,18]
    ax.plot(x,y,color=G,lw=1.4,marker='o',ms=3,mfc=O,mec=O)
    for a,b in zip(x,y): ax.text(a,b+8,str(b),ha='center',fontsize=5.8)
    ax.set_ylim(0,180); ax.set_xlim(5,105); ax.set_xticks(x); ax.grid(alpha=.3)
    ax.set_xlabel('State of charge (%)',fontsize=6.5); ax.set_ylabel('Charging power (kW)',fontsize=6.5); ax.tick_params(labelsize=6)
    return _save(fig,'curve')
def lbl(ax,x,y,t,fs=6.4,**k): ax.text(x,y,t,fontsize=fs,ha=k.pop('ha','center'),va=k.pop('va','center'),**k)
def ln(ax,pts,c='#222222',lw=1,**k): ax.plot([p[0] for p in pts],[p[1] for p in pts],color=c,lw=lw,**k)
def res(ax,x,y,h,w=5):
    ax.add_patch(plt.Rectangle((x-w/2,y),w,h,fc='white',ec='#222222',lw=1))
def earth(ax,x,y):
    ln(ax,[(x,y),(x,y-4)])
    for i,d in enumerate((5,3.2,1.5)): ln(ax,[(x-d,y-4-i*3),(x+d,y-4-i*3)])
def switch(ax,a,b,y):
    ln(ax,[(a,y),(b-1,y+9)]); ax.plot([a,b],[y,y],'o',ms=3,mfc='white',mec='#222222')
def cpcircuit():
    fig,ax=_canvas(2.3)
    box(ax,1,30,31,66,'',fill='white'); lbl(ax,16.5,90,'EVSE',7.5,fontweight='bold',color=G)
    box(ax,4,54,13,22,'±12 V\n1 kHz\nPWM',fs=6.4); ln(ax,[(17,65),(20,65)]); ax.add_patch(plt.Rectangle((20,61.5),8,7,fc='white',ec='#222222',lw=1)); lbl(ax,24,55,'series\nresistor',5.8)
    ln(ax,[(28,65),(72,65)],G,1.6); lbl(ax,50,71,'CP conductor',6.6,color=G,fontweight='bold'); lbl(ax,50,59,'connector and inlet',6)
    box(ax,60,30,39,66,'',fill='white'); lbl(ax,79.5,90,'Vehicle',7.5,fontweight='bold',color=G)
    ax.add_patch(plt.Polygon([(72,69),(72,61),(78,65)],fc='#222222')); ln(ax,[(78,60.5),(78,69.5)]); lbl(ax,75,75,'diode',6)
    ln(ax,[(78,65),(93,65)]); ln(ax,[(83,65),(83,55)]); res(ax,83,40,15); lbl(ax,77,47,'R1',6.2)
    ln(ax,[(93,65),(93,56)]); res(ax,93,41,15); lbl(ax,87.8,48,'R2',6.2); ln(ax,[(93,41),(93,38)]); ax.plot([93,93],[38,34],'o',ms=3,mfc='white',mec='#222222'); ln(ax,[(93,34),(97,37.5)])
    ln(ax,[(83,40),(83,20)]); ln(ax,[(93,34),(93,20),(16,20),(16,54)]); lbl(ax,50,24,'Protective earth (PE) return',6.2)
    earth(ax,50,20); lbl(ax,79,10,'Switch closed by the vehicle\nadds R2: State B to State C',5.8)
    return _save(fig,'cpcircuit')
def pwm():
    fig,axs=plt.subplots(2,1,figsize=(W_IN,2.3),sharex=True)
    for ax,d in zip(axs,(0.25,0.5)):
        t=np.linspace(0,3,3000,endpoint=False); v=np.where((t%1)<d,12,-12)
        ax.plot(t,v,color=G,lw=1.2); ax.set_ylim(-16,16); ax.set_yticks([-12,0,12]); ax.tick_params(labelsize=6); ax.grid(alpha=.3); ax.set_ylabel('V',fontsize=6.5)
        ax.set_title('D = %d %%  (high %.2f ms of 1 ms)'%(d*100,d),fontsize=6.5)
    axs[1].set_xlabel('Time (ms)',fontsize=6.5); fig.tight_layout(pad=0.4)
    return _save(fig,'pwm')
def duty():
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.11,0.19,0.86,0.76])
    a=np.linspace(10,85,50); b=np.linspace(85.01,96,30)
    ax.plot(a,0.6*a,color=G,lw=1.5,label='0.6 × D'); ax.plot(b,2.5*(b-64),color=O,lw=1.5,label='2.5 × (D − 64)')
    for x,y,dx in [(10,6,0),(25,15,0),(50,30,0),(80,48,-3),(96,80,-4)]:
        ax.plot(x,y,'o',ms=3,color='#222222'); ax.text(x+dx,y+4,'%g A'%y,fontsize=5.8,ha='center')
    ax.set_xlim(0,100); ax.set_ylim(0,92); ax.set_xticks([10,25,50,85,96]); ax.grid(alpha=.3); ax.legend(fontsize=6,frameon=False)
    ax.set_xlabel('Duty cycle D (%)',fontsize=6.5); ax.set_ylabel('Advertised current (A)',fontsize=6.5); ax.tick_params(labelsize=6)
    return _save(fig,'duty')
def states():
    fig=plt.figure(figsize=(W_IN,1.8)); ax=fig.add_axes([0.11,0.06,0.86,0.9])
    ax.step([0,1,2,3],[12,9,6,6],where='post',color=G,lw=1.6)
    for x,y,t in [(0.5,12,'State A: +12 V\nnot connected'),(1.5,9,'State B: +9 V\nconnected'),(2.5,6,'State C: +6 V\nready')]:
        ax.text(x,y+0.6,t,ha='center',fontsize=6.2)
    ax.set_xlim(0,3); ax.set_ylim(0,16); ax.set_yticks([0,3,6,9,12]); ax.set_xticks([]); ax.grid(axis='y',alpha=.3)
    ax.set_ylabel('Positive CP level (V)',fontsize=6.5); ax.tick_params(labelsize=6)
    return _save(fig,'states')
def ppcircuit():
    fig,ax=_canvas(1.7)
    box(ax,2,20,36,70,'',fill='white'); lbl(ax,20,82,'EVSE or vehicle',7,fontweight='bold',color=G); box(ax,6,45,26,24,'Controller reads\nresistance',fs=6.4)
    box(ax,60,8,38,84,'',fill='white'); lbl(ax,79,84,'Cable connector',7,fontweight='bold',color=G)
    ln(ax,[(32,62),(80,62)],G,1.6); lbl(ax,49,68,'PP contact',6.6,color=G,fontweight='bold')
    ln(ax,[(80,62),(80,54)]); res(ax,80,32,22); lbl(ax,90,43,'coding\nresistor',6)
    ln(ax,[(80,32),(80,24),(19,24),(19,45)]); lbl(ax,49,29,'PE reference',6.4); earth(ax,49,24)
    return _save(fig,'ppcircuit')
def commarch():
    fig,ax=_canvas(2.9)
    box(ax,8,74,84,24,'DC charging station\nstation controller (SECC) · power modules\nvoltage and current control',fs=6.8)
    box(ax,8,45,84,16,'Vehicle communication controller (EVCC)',fs=7,bold=True)
    box(ax,8,4,84,28,'Vehicle control systems\nBMS · charging ECU · HV control\nthermal management',fs=6.8)
    arrow(ax,(44,74),(44,61)); arrow(ax,(56,61),(56,74)); lbl(ax,73,67.5,'charging cable:\nCP / PLC',6.2)
    arrow(ax,(44,45),(44,32)); arrow(ax,(56,32),(56,45)); lbl(ax,73,38.5,'vehicle\nnetwork',6.2)
    return _save(fig,'commarch')
def logic():
    fig,ax=_canvas(2.7); qs=['Connector detected?','Lock confirmed?','Communication valid?','Safety conditions valid?']
    y=84
    for i,q in enumerate(qs):
        box(ax,6,y,52,12,q,fs=6.8); arrow(ax,(58,y+6),(68,y+6),O); lbl(ax,63,y+9,'No',6); box(ax,68,y,30,12,'Charging disabled',fill='#FFF4E5',edge=O,fs=6.4)
        arrow(ax,(32,y),(32,y-7)); lbl(ax,36,y-3.5,'Yes',6); y-=19
    box(ax,6,y+2,52,10,'Charging permitted',fill=G,color='white',fs=7,bold=True)
    return _save(fig,'logic')
def feedback():
    fig,ax=_canvas(1.6)
    box(ax,2,35,26,32,'Charging ECU',fs=7,bold=True); box(ax,38,66,26,28,'Lock actuator',fs=7); box(ax,72,35,26,32,'Locking pin',fs=7); box(ax,38,6,26,28,'Position sensor',fs=7)
    arrow(ax,(20,67),(38,80)); lbl(ax,19,82,'command',6.2); arrow(ax,(64,80),(82,67)); lbl(ax,82,82,'movement',6.2)
    arrow(ax,(82,35),(64,20)); lbl(ax,83,19,'position',6.2); arrow(ax,(38,20),(20,35)); lbl(ax,18,19,'feedback',6.2)
    return _save(fig,'feedback')
def contactor():
    fig,ax=_canvas(1.9)
    lbl(ax,20,95,'Coil circuit (12 V or 24 V)',6.8,fontweight='bold',color=G); lbl(ax,77,95,'HV power circuit',6.8,fontweight='bold',color=G)
    box(ax,3,62,30,18,'Control ECU driver',fs=6.6); box(ax,3,20,30,20,'Coil',fs=7,bold=True)
    ln(ax,[(12,62),(12,40)]); ln(ax,[(24,40),(24,62)])
    ln(ax,[(33,30),(76,30),(76,52)],'#777777',1,ls='--'); lbl(ax,54,23,'magnetic force moves armature',6)
    ln(ax,[(52,56),(66,56)],O,2); ln(ax,[(88,56),(98,56)],O,2); switch(ax,66,88,56)
    lbl(ax,58,48,'from\nsource',6); lbl(ax,94,48,'to load',6); lbl(ax,77,73,'main contacts (shown open)',6)
    return _save(fig,'contactor')
def precharge():
    fig,ax=_canvas(2.0)
    box(ax,2,22,16,52,'HV\nbattery',fs=7,bold=True)
    ln(ax,[(10,74),(10,82),(30,82)],O,1.8); switch(ax,30,46,82); ln(ax,[(46,82),(88,82),(88,60)],O,1.8); lbl(ax,38,95,'main contactor',6.2)
    ln(ax,[(22,82),(22,58),(28,58)]); switch(ax,28,40,58); ln(ax,[(40,58),(46,58)]); ax.add_patch(plt.Rectangle((46,54),14,8,fc='white',ec='#222222',lw=1)); ln(ax,[(60,58),(68,58),(68,82)])
    lbl(ax,34,48,'precharge\nswitch',6); lbl(ax,53,48,'precharge\nresistor R',6)
    ln(ax,[(82,60),(94,60)],lw=1.6); ln(ax,[(82,52),(94,52)],lw=1.6); ln(ax,[(88,52),(88,14),(10,14),(10,22)]); lbl(ax,72,38,'DC-link\ncapacitor',6.2)
    for x,y in [(22,82),(68,82)]: ax.plot(x,y,'o',ms=3,color='#222222')
    return _save(fig,'precharge')
def limits():
    fig,ax=_canvas(2.4)
    for i,(t) in enumerate(['EVSE and grid\nrating, sharing, derating','Cable and connector\ncurrent and temperature','OBC (AC only)\nrating, phases','Battery and BMS\nSoC, temperature, cell voltage']):
        y=76-i*25; box(ax,2,y,50,20,t,fs=6.6); arrow(ax,(52,y+10),(66,50))
    box(ax,66,35,32,30,'Actual charging\npower =\nsmallest limit',fill=G,color='white',fs=7.2,bold=True)
    return _save(fig,'limits')
def cccv():
    fig=plt.figure(figsize=(W_IN,1.8)); ax=fig.add_axes([0.07,0.13,0.9,0.84])
    t=np.linspace(0,10,400); k=5.5
    v=np.where(t<k,0.45+0.4*(t/k)**0.7,0.85); i=np.where(t<k,0.7,0.7*np.exp(-(t-k)/1.8))
    ax.plot(t,v,color=G,lw=1.5,label='cell voltage'); ax.plot(t,i,color=O,lw=1.5,label='current'); ax.axvline(k,color='#888888',ls=':',lw=1)
    ax.text(k/2,0.95,'constant current',ha='center',fontsize=6.4); ax.text((k+10)/2,0.95,'constant voltage',ha='center',fontsize=6.4)
    ax.set_xlim(0,10); ax.set_ylim(0,1.05); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel('Time',fontsize=6.5); ax.legend(fontsize=6,frameon=False,loc='lower left')
    return _save(fig,'cccv')
def heat():
    fig=plt.figure(figsize=(W_IN,1.8)); ax=fig.add_axes([0.11,0.2,0.86,0.76])
    x=np.linspace(0,320,100); ax.plot(x,x**2*0.002,color=G,lw=1.5)
    for a in (100,200,300): ax.plot(a,a*a*0.002,'o',color=O,ms=4); ax.text(a-6,a*a*0.002+8,'%d W'%(a*a*0.002),fontsize=6,ha='right')
    ax.set_xlim(0,320); ax.set_ylim(0,215); ax.grid(alpha=.3); ax.tick_params(labelsize=6); ax.set_xlabel('Current (A)',fontsize=6.5); ax.set_ylabel('Heat (W)',fontsize=6.5)
    return _save(fig,'heat')
def ntc():
    fig,ax=_canvas(2.0)
    lbl(ax,30,95,r'$V_{\mathrm{ref}}$',7,fontweight='bold',color=G); ln(ax,[(30,90),(30,82)]); res(ax,30,60,22); lbl(ax,18,71,'pull-up\nresistor',6.2)
    ln(ax,[(30,60),(30,40)]); ax.plot(30,50,'o',ms=3.5,color='#222222'); ln(ax,[(30,50),(66,50)],G,1.5); box(ax,66,41,30,18,'Controller ADC\nmeasures '+r'$V_{\mathrm{out}}$',fs=6.4)
    res(ax,30,18,22); ln(ax,[(22,19),(38,39),(42,39)]); lbl(ax,47,28,'NTC',7,fontweight='bold'); ln(ax,[(30,18),(30,14)]); earth(ax,30,14)
    lbl(ax,17,29,'near the\nconnection',6)
    return _save(fig,'ntc')
def dtcfmt():
    fig,ax=_canvas(1.3)
    for i,(c,t) in enumerate([('P','system\ncategory'),('0','code\ntype'),('A','subsystem'),('1B','specific fault')]):
        x=6+i*24; box(ax,x,52,16,42,c,fs=15,bold=True,color=G); box(ax,x-3,4,22,30,t,fill='white',fs=6.4); arrow(ax,(x+8,52),(x+8,34),O)
    return _save(fig,'dtcfmt')
def decision():
    fig,ax=_canvas(2.6)
    box(ax,28,84,44,13,'Customer reports charging failure',fs=6.8,bold=True)
    items=[('AC fails,\nDC works','AC supply, inlet, CP/PP,\nOBC, AC charging control'),('DC fails,\nAC works','DC inlet, PLC or CAN,\ncontactors, BMS limits'),('Both AC and\nDC fail','12 V supply, BMS permission,\ncharging control, HV protection'),('Starts then\nstops','thermal limits, communication,\nprotection events, supply'),('Power\nis low','battery limits, EVSE capacity,\nOBC rating, load sharing')]
    ln(ax,[(8,82),(8,8)],G,1.2); ln(ax,[(50,84),(50,82),(8,82)],G,1.2)
    for i,(a,b) in enumerate(items):
        y=64-i*15.5; arrow(ax,(8,y+6.5),(14,y+6.5)); box(ax,14,y,26,13,a,fs=6.6,bold=True); arrow(ax,(40,y+6.5),(46,y+6.5),O); box(ax,46,y,52,13,b,fill='white',fs=6.4)
    return _save(fig,'decision')
def v2x():
    fig,ax=_canvas(1.9)
    box(ax,2,30,24,40,'EV traction\nbattery',fill=G,color='white',fs=7,bold=True)
    for i,(t,d) in enumerate([('V2L','appliances and tools'),('V2H','building circuits'),('V2G','utility grid')]):
        y=70-i*33; arrow(ax,(26,50),(62,y+12)); lbl(ax,48,y+17 if i==0 else (y+15 if i==1 else y+7),t,7.2,fontweight='bold',color=O); box(ax,62,y,36,24,d,fs=6.8)
    return _save(fig,'v2x')
def bidir():
    fig,ax=_canvas(1.2)
    for i,t in enumerate(['HV battery\n(DC)','DC link and\nbidirectional\nswitching','Filter and\nprotection','AC load\nor grid']):
        x=1+i*26; box(ax,x,32,20,56,t,fs=6.4)
        if i<3: ax.annotate('',xy=(x+26,60),xytext=(x+20,60),arrowprops=dict(arrowstyle='<|-|>',color=G,lw=1,shrinkA=0,shrinkB=0,mutation_scale=7))
    lbl(ax,50,13,'Charging: right to left.   Discharging: left to right.',6.6)
    return _save(fig,'bidir')
def triangle():
    fig,ax=_canvas(1.7)
    ln(ax,[(22,18),(70,18)],G,2); ln(ax,[(70,18),(70,88)],O,2); ln(ax,[(22,18),(70,88)],'#222222',2)
    lbl(ax,46,8,'P = 4 kW (real)',6.8); lbl(ax,83,52,'Q = 3 kvar\n(reactive)',6.8); lbl(ax,32,60,'S = 5 kVA\n(apparent)',6.8)
    return _save(fig,'triangle')
def thermalarch():
    fig,ax=_canvas(3.1)
    lbl(ax,21,97,'Battery coolant circuit',7,fontweight='bold',color=G); lbl(ax,76,97,'Refrigerant circuit',7,fontweight='bold',color=O)
    box(ax,2,76,29,14,'Battery cooling plates',fs=6.5); box(ax,2,52,29,14,'Pump and heater',fs=6.6)
    box(ax,38,52,18,38,'Chiller\n\ncoolant heat\npasses to\nrefrigerant',fs=6.4,bold=True)
    box(ax,66,76,32,14,'Condenser and\nexpansion valve',fs=6.4); box(ax,66,42,32,14,'Electric compressor',fs=6.6)
    box(ax,66,60,32,11,'Cabin evaporator',fs=6.6)
    arrow(ax,(31,83),(38,83)); arrow(ax,(38,59),(31,59)); arrow(ax,(16.5,66),(16.5,76))
    arrow(ax,(66,83),(56,83),O); arrow(ax,(56,49+4),(66,49),O); arrow(ax,(82,76),(82,71),O); arrow(ax,(82,60),(82,56),O)
    ln(ax,[(98,49),(99.5,49),(99.5,83)],O,1); arrow(ax,(99.5,83),(98,83),O)
    lbl(ax,50,33,'Drivetrain coolant circuit',7,fontweight='bold',color=G)
    box(ax,2,9,21,17,'Pump',fs=6.6); box(ax,27,9,21,17,'Inverter,\nDC-DC, OBC',fs=6.6); box(ax,52,9,21,17,'Traction\nmotor',fs=6.6); box(ax,77,9,21,17,'Radiator\nand fan',fs=6.6)
    for x in (23,48,73): arrow(ax,(x,17.5),(x+4,17.5))
    ln(ax,[(87,9),(87,2),(12,2)],G,1); arrow(ax,(12,2),(12,9))
    return _save(fig,'thermalarch')
def modtemps():
    fig=plt.figure(figsize=(W_IN,1.8)); ax=fig.add_axes([0.11,0.19,0.86,0.77])
    v=[27,28,29,30,42]; ax.bar(range(5),v,color=[G]*4+[O],width=0.6)
    for i,a in enumerate(v): ax.text(i,a+1,'%d °C'%a,ha='center',fontsize=6)
    ax.set_xticks(range(5)); ax.set_xticklabels(['Module %d'%i for i in range(1,6)]); ax.set_ylim(0,48); ax.set_ylabel('Temperature (°C)',fontsize=6.5); ax.tick_params(labelsize=6)
    return _save(fig,'modtemps')
def affinity():
    fig=plt.figure(figsize=(W_IN,2.0)); ax=fig.add_axes([0.11,0.18,0.86,0.78])
    r=np.linspace(0.5,1.5,100)
    for e,l,c,ls in [(1,'flow Q',G,'-'),(2,'head H',O,'-'),(3,'shaft power P','#444444','--')]: ax.plot(r,r**e,color=c,ls=ls,lw=1.4,label=l)
    ax.plot(1.5,1.5,'o',color=G,ms=3.5); ax.text(1.47,1.62,'Q: 1.5 ×',fontsize=5.8,ha='right'); ax.axvline(1,color='#888888',lw=0.6,ls=':')
    ax.set_xlim(0.5,1.55); ax.set_ylim(0,3.6); ax.grid(alpha=.3); ax.legend(fontsize=6,frameon=False); ax.tick_params(labelsize=6)
    ax.set_xlabel('Speed ratio N2 / N1',fontsize=6.5); ax.set_ylabel('Ratio to starting value',fontsize=6.5)
    return _save(fig,'affinity')
def valve3():
    fig,ax=_canvas(2.0)
    for x0,title,up in [(0,'Position 1',True),(52,'Position 2',False)]:
        lbl(ax,x0+23,96,title,7.2,fontweight='bold',color=G)
        box(ax,x0+2,40,14,18,'From\npump',fs=6.4); box(ax,x0+19,40,13,18,'Valve',fs=6.6,bold=True)
        box(ax,x0+27,68,20,18,'Path A',fill=G if up else 'white',color='white' if up else '#111111',fs=6.8)
        box(ax,x0+27,8,20,18,'Path B',fill='white' if up else G,color='#111111' if up else 'white',fs=6.8)
        arrow(ax,(x0+16,49),(x0+19,49))
        if up: arrow(ax,(x0+27,58),(x0+34,68)); ln(ax,[(x0+27,40),(x0+34,26)],'#999999',1,ls='--')
        else: arrow(ax,(x0+27,40),(x0+34,26)); ln(ax,[(x0+27,58),(x0+34,68)],'#999999',1,ls='--')
    ln(ax,[(50,4),(50,92)],'#bbbbbb',0.8)
    return _save(fig,'valve3')
def heat15():
    fig=plt.figure(figsize=(W_IN,1.8)); ax=fig.add_axes([0.11,0.2,0.86,0.76])
    x=np.linspace(0,320,100); ax.plot(x,x**2*0.0015,color=G,lw=1.5)
    for a in (100,200,300): ax.plot(a,a*a*0.0015,'o',color=O,ms=4); ax.text(a-6,a*a*0.0015+7,'%d W'%round(a*a*0.0015),fontsize=6,ha='right')
    ax.set_xlim(0,320); ax.set_ylim(0,165); ax.grid(alpha=.3); ax.tick_params(labelsize=6); ax.set_xlabel('Current (A)',fontsize=6.5); ax.set_ylabel('Heat (W)',fontsize=6.5)
    return _save(fig,'heat15')
def chiller():
    fig,ax=_canvas(2.2)
    lbl(ax,16,96,'Coolant side',7,fontweight='bold',color=G); lbl(ax,84,96,'Refrigerant side',7,fontweight='bold',color=O)
    box(ax,38,12,24,74,'',fill='white'); ln(ax,[(50,16),(50,82)],'#222222',1.4); lbl(ax,50,89,'Chiller',7.4,fontweight='bold')
    lbl(ax,44,49,'coolant\npassages',6,color=G); lbl(ax,56,49,'refrigerant\npassages',6,color=O)
    box(ax,2,62,26,20,'Battery plates\nand pump',fs=6.5); box(ax,72,62,26,20,'Expansion\nvalve',fs=6.5); box(ax,72,16,26,20,'Compressor\nand condenser',fs=6.5)
    arrow(ax,(28,72),(38,72)); arrow(ax,(38,26),(15,26)); ln(ax,[(15,26),(15,26)]); arrow(ax,(15,26),(15,62))
    arrow(ax,(72,72),(62,72),O); arrow(ax,(62,26),(72,26),O); arrow(ax,(85,36),(85,62),O)
    lbl(ax,33,79,'warm',6); lbl(ax,27,19,'cooled',6); lbl(ax,67,79,'cold',6); lbl(ax,67,19,'vapour',6)
    ax.annotate('',xy=(57,62),xytext=(43,62),arrowprops=dict(arrowstyle='-|>',color='#222222',lw=1)); lbl(ax,44,68,'heat',6.4,fontweight='bold')
    return _save(fig,'chiller')
def fridge():
    fig,ax=_canvas(2.5)
    ax.add_patch(plt.Rectangle((0,52),100,48,fc='#FFF4E5',ec='none')); lbl(ax,50,96,'HIGH-PRESSURE SIDE',7,fontweight='bold',color=O); lbl(ax,50,4,'LOW-PRESSURE SIDE',7,fontweight='bold',color=G)
    box(ax,34,66,32,20,'Condenser\nrejects heat',fs=6.8,bold=True); box(ax,34,14,32,20,'Evaporator or chiller\nabsorbs heat',fs=6.6,bold=True)
    box(ax,1,40,28,20,'Expansion\ndevice',fs=6.8); box(ax,71,40,28,20,'Electric\ncompressor',fs=6.8)
    ln(ax,[(85,60),(85,76)],O,1.4); arrow(ax,(85,76),(66,76),O); ln(ax,[(34,76),(15,76)],O,1.4); arrow(ax,(15,76),(15,60),O)
    ln(ax,[(15,40),(15,24)],G,1.4); arrow(ax,(15,24),(34,24)); ln(ax,[(66,24),(85,24)],G,1.4); arrow(ax,(85,24),(85,40))
    lbl(ax,76,81,'hot vapour',6); lbl(ax,24,81,'liquid',6); lbl(ax,24,19,'liquid + vapour',6); lbl(ax,76,19,'vapour',6)
    return _save(fig,'fridge')
def hpmodes():
    fig,ax=_canvas(2.0)
    for x0,title,src,dst,c in [(0,'Cooling mode','Cabin evaporator\n(or chiller)','Outside\ncondenser',G),(52,'Heating mode','Outside heat\nexchanger','Cabin heat\nexchanger',O)]:
        lbl(ax,x0+23,96,title,7.4,fontweight='bold',color=c)
        box(ax,x0+3,62,40,22,src+'\nabsorbs heat',fs=6.5); box(ax,x0+3,34,40,16,'Compressor',fs=6.8,bold=True); box(ax,x0+3,2,40,22,dst+'\nreleases heat',fs=6.5,fill='#FFF4E5',edge=O)
        arrow(ax,(x0+23,62),(x0+23,50),c); arrow(ax,(x0+23,34),(x0+23,24),c)
        ln(ax,[(x0+43,13),(x0+46.5,13),(x0+46.5,73)],c,1); arrow(ax,(x0+46.5,73),(x0+43,73),c)
        ax.text(x0+45.3,43,'expansion device',fontsize=5.6,rotation=90,ha='center',va='center')
    ln(ax,[(50.5,4),(50.5,90)],'#bbbbbb',0.8)
    return _save(fig,'hpmodes')
def motor():
    fig,ax=_canvas(2.6); 
    ax.set_xlim(0,100); ax.set_ylim(0,100)
    from matplotlib.patches import Ellipse
    W,H=fig.get_size_inches(); k=H/W
    def circ(r,fc,ec=G): ax.add_patch(Ellipse((32,50),2*r*k,2*r,fc=fc,ec=ec,lw=1))
    circ(47,'#CFE3D6'); circ(39,'#B9B9B9'); circ(31,'#FBD7A8',O); circ(23,'white'); circ(20,'#D8D8D8'); circ(7,'#777777')
    for y,x,t in [(93,32,'housing with coolant jacket'),(78,32+35*k*0.0,'stator core'),(70,32,'stator windings'),(62,32,'rotor'),(50,32,'shaft')]:
        yy={'housing with coolant jacket':93,'stator core':84,'stator windings':75,'rotor':62,'shaft':50}[t]
        ln(ax,[(x,yy),(62,yy)],'#444444',0.7); ax.plot(x,yy,'o',ms=2.5,color='#222222'); lbl(ax,63,yy,t,6.6,ha='left')
    lbl(ax,63,32,'Heat removal:\n  jacket: coolant around the stator\n  winding oil: onto end windings\n  rotor: oil through hollow shaft',6.4,ha='left',color=G)
    return _save(fig,'motor')
def dcdc():
    fig,ax=_canvas(1.6)
    box(ax,2,55,24,34,'HV battery\n(high-voltage DC)',fs=6.6); box(ax,38,55,26,34,'DC-DC converter\nswitches, transformer,\ninductors, capacitors',fs=6.3,bold=True); box(ax,76,55,22,34,'12 V or 48 V\nloads and battery',fs=6.6)
    arrow(ax,(26,72),(38,72)); arrow(ax,(64,72),(76,72))
    box(ax,38,6,26,24,'Cold plate and coolant',fs=6.6,fill='#FFF4E5',edge=O); arrow(ax,(51,55),(51,30),O); lbl(ax,58,43,'losses (heat)',6.4,color=O)
    return _save(fig,'dcdc')
def obcflow():
    fig,ax=_canvas(1.5)
    box(ax,2,52,20,36,'AC input\n11 kW',fs=7,bold=True); box(ax,32,52,16,36,'PFC\nstage',fs=6.8); box(ax,56,52,16,36,'DC-DC\nstage',fs=6.8); box(ax,80,52,18,36,'DC output\n10.45 kW',fs=7,bold=True)
    for a,b in [(22,32),(48,56),(72,80)]: arrow(ax,(a,70),(b,70))
    box(ax,32,6,40,22,'Losses 0.55 kW: heat to be removed',fs=6.6,fill='#FFF4E5',edge=O); arrow(ax,(40,52),(40,28),O); arrow(ax,(64,52),(64,28),O)
    return _save(fig,'obcflow')
def ntccurves():
    fig=plt.figure(figsize=(W_IN,2.0)); ax=fig.add_axes([0.11,0.18,0.86,0.78])
    t=[0,20,40,60,80]
    ax.semilogy(t,[32,12.5,5.3,2.5,1.25],'o-',color=G,lw=1.4,ms=3.5,label='example sensor A'); ax.semilogy(t,[10,3.5,1.4,0.65,0.33],'s--',color=O,lw=1.4,ms=3.5,label='example sensor B')
    ax.set_xlabel('Temperature (°C)',fontsize=6.5); ax.set_ylabel('Resistance (kΩ, log scale)',fontsize=6.5); ax.tick_params(labelsize=6); ax.grid(alpha=.3,which='both'); ax.legend(fontsize=6,frameon=False)
    ax.set_yticks([0.5,1,2,5,10,20]); ax.set_yticklabels(['0.5','1','2','5','10','20']); ax.minorticks_off()
    return _save(fig,'ntccurves')
def ctrlloop():
    fig,ax=_canvas(1.7)
    for i,t in enumerate(['Sensor inputs\ntemperature,\npressure, state','Thermal control\nmodule','Actuators\npump, fan,\ncompressor,\nheater, valves','Thermal system\nresponse']):
        x=1+i*26; box(ax,x,42,20,50,t,fs=6.3)
        if i<3: arrow(ax,(x+20,67),(x+26,67))
    ln(ax,[(89,42),(89,20),(11,20)],O,1); arrow(ax,(11,20),(11,42),O); lbl(ax,50,10,'feedback through sensors',6.4,color=O)
    return _save(fig,'ctrlloop')
def flowdt():
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.11,0.2,0.86,0.76])
    m=[0.08+i*0.005 for i in range(45)]
    ax.plot(m,[4000/(x*3800) for x in m],color=G,lw=1.4)
    for x in (0.10,0.15,0.20,0.25):
        y=4000/(x*3800); ax.plot(x,y,'o',color=O,ms=3.5); ax.annotate(f'{y:.2f} K',(x,y),xytext=(3,4),textcoords='offset points',fontsize=6)
    ax.set_xlabel('Coolant mass flow (kg/s)',fontsize=6.5); ax.set_ylabel('Temperature rise (K)',fontsize=6.5); ax.tick_params(labelsize=6); ax.grid(alpha=.3)
    return _save(fig,'flowdt')
def rnet():
    fig,ax=_canvas(1.25)
    names=['Junction','Package','Baseplate','Cold plate','Coolant']; res_=['0.08','0.04','0.06','0.07']; lab=['junction to\npackage','package to\nbaseplate','interface\nmaterial','plate to\ncoolant']
    for i,n in enumerate(names):
        x=1+i*21; box(ax,x,38,13,30,n,fs=5.8)
        if i<4:
            arrow(ax,(x+13,53),(x+21,53),O); lbl(ax,x+17,82,res_[i]+' °C/W',5.8); lbl(ax,x+17,18,lab[i],5.6,color=G)
    return _save(fig,'rnet')
def tau():
    import math
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.11,0.2,0.86,0.76])
    t=[i/20 for i in range(121)]
    ax.plot(t,[100*(1-math.exp(-x)) for x in t],color=G,lw=1.4)
    for x,v in ((1,'63.2 %'),(2,'86.5 %'),(3,'95.0 %'),(5,'99.3 %')):
        y=100*(1-math.exp(-x)); ax.plot(x,y,'o',color=O,ms=3.5); ax.annotate(v,(x,y),xytext=(3,-9),textcoords='offset points',fontsize=6)
    ax.set_ylim(0,108); ax.set_xlabel('Time, in time constants (t / τ)',fontsize=6.5); ax.set_ylabel('Share of total change (%)',fontsize=6.5); ax.tick_params(labelsize=6); ax.grid(alpha=.3)
    return _save(fig,'tau')
def bridge():
    fig,ax=_canvas(2.9)
    ln(ax,[(6,90),(80,90)],'#B03A2E',1.6); ln(ax,[(6,8),(80,8)],'#1F4E79',1.6)
    lbl(ax,3,90,'DC+',6.4,fontweight='bold'); lbl(ax,3,8,'DC\u2212',6.4,fontweight='bold')
    ln(ax,[(10,90),(10,56)]); ln(ax,[(10,8),(10,42)]); ln(ax,[(6,56),(14,56)],lw=1.6); ln(ax,[(6,42),(14,42)],lw=1.6); lbl(ax,16,49,'DC-link\ncapacitor',5.8,ha='left')
    for ph,up,lo,x in [('U','S1','S4',28),('V','S3','S6',50),('W','S5','S2',72)]:
        ln(ax,[(x,90),(x,76)]); box(ax,x-5,62,10,14,up,fs=6.6,bold=True)
        ln(ax,[(x,62),(x,44)]); box(ax,x-5,30,10,14,lo,fs=6.6,bold=True); ln(ax,[(x,30),(x,8)])
        for top,bot in ((76,62),(44,30)):
            ym=(top+bot)/2
            ln(ax,[(x+5,top-3),(x+9,top-3),(x+9,bot+3),(x+5,bot+3)])
            ax.add_patch(plt.Polygon([(x+9-2.2,ym-2),(x+9+2.2,ym-2),(x+9,ym+2)],fc='#777777',ec='#222222',lw=0.6)); ln(ax,[(x+9-2.2,ym+2),(x+9+2.2,ym+2)])
        ax.plot(x,53,'o',ms=3,color='#222222'); ln(ax,[(x,53),(x+13,53)])
        lbl(ax,x+7,57.5,ph,7,fontweight='bold',color=G)
    lbl(ax,48,97,'three half-bridge legs, each switch with its antiparallel diode',6,color='#444444')
    lbl(ax,92,53,'to motor',5.8)
    return _save(fig,'bridge')
def sinepwm():
    fig,axs=plt.subplots(2,1,figsize=(W_IN,2.5),sharex=True,gridspec_kw=dict(height_ratios=[1.3,1]))
    t=np.linspace(0,1,4000,endpoint=False); ref=0.8*np.sin(2*np.pi*t)
    tri=2*np.abs(2*((t*12)%1)-1)-1
    axs[0].plot(t,tri,color='#888888',lw=0.8,label='carrier (triangle)'); axs[0].plot(t,ref,color=G,lw=1.5,label='reference (sine), m = 0.8')
    axs[0].legend(fontsize=5.8,frameon=False,ncol=2,loc='upper right'); axs[0].set_ylim(-1.5,1.5); axs[0].set_yticks([-1,0,1]); axs[0].tick_params(labelsize=6); axs[0].grid(alpha=.3)
    axs[1].plot(t,np.where(ref>tri,1,0),color=O,lw=1); axs[1].set_ylim(-0.2,1.3); axs[1].set_yticks([0,1]); axs[1].set_yticklabels(['lower on','upper on'],fontsize=5.8)
    axs[1].set_xlabel('One electrical cycle (carrier ratio reduced for clarity)',fontsize=6.5); axs[1].tick_params(labelsize=6); axs[1].grid(alpha=.3)
    fig.tight_layout(pad=0.4); return _save(fig,'sinepwm')
def deadtime():
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.1,0.2,0.88,0.74])
    ax.step([0,2,2,5,5,8,8,10],[1,1,1,1,0,0,0,0],where='post',color=G,lw=0); 
    t=[0,3.6,3.6,6.4,6.4,10]; hi=[1,1,0,0,0,0]; lo=[0,0,0,0,1,1]
    ax.plot([0,3.6,3.6,10],[3.2,3.2,2.0,2.0],color=G,lw=1.4); ax.plot([0,6.4,6.4,10],[1.0,1.0,2.0-2.0+1.0+0.0,1.0],color=O,lw=0)
    ax.cla()
    ax.plot([0,3.6,3.6,10],[2.6,2.6,2.0,2.0],color=G,lw=1.5); ax.plot([0,6.4,6.4,10],[0.6,0.6,1.2,1.2],color=O,lw=1.5)
    ax.axvspan(3.6,6.4,color='#E8E8E8'); ax.text(5,1.6,'dead time\n(both OFF)',ha='center',va='center',fontsize=6.4)
    ax.text(0.2,2.75,'upper switch command',fontsize=6.2,color=G); ax.text(0.2,0.75,'lower switch command',fontsize=6.2,color=O)
    ax.text(0.2,2.1,'',fontsize=1); ax.text(9.8,2.1,'OFF',fontsize=5.8,ha='right',va='bottom'); ax.text(9.8,1.3,'ON',fontsize=5.8,ha='right',va='bottom')
    ax.set_ylim(0,3.2); ax.set_xlim(0,10); ax.set_yticks([]); ax.set_xlabel('Time (not to scale)',fontsize=6.5); ax.tick_params(labelsize=6)
    return _save(fig,'deadtime')
def vectors():
    import math
    fig=plt.figure(figsize=(W_IN*0.62,2.6)); ax=fig.add_axes([0,0,1,1]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.55,1.55); ax.set_ylim(-1.45,1.3)
    st=['100','110','010','011','001','101']
    pts=[(math.cos(math.radians(60*i)),math.sin(math.radians(60*i))) for i in range(6)]
    ax.add_patch(plt.Polygon(pts,fc='#EAF3EE',ec=G,lw=1))
    for i,(x,y) in enumerate(pts):
        ax.annotate('',xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.1,mutation_scale=8))
        ax.text(x*1.22,y*1.2,st[i],ha='center',va='center',fontsize=6.6,fontweight='bold')
    ax.plot(0,0,'o',color=O,ms=5); ax.text(0,-1.33,'Zero vectors 000 and 111 sit at the centre',fontsize=5.8,color=O,ha='center',va='center')
    
    for k,(x,y) in enumerate([(1.5,-1.18),]): pass
    return _save(fig,'vectors')
def dq():
    import math
    fig=plt.figure(figsize=(W_IN*0.7,2.6)); ax=fig.add_axes([0,0,1,1]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-0.75,1.85); ax.set_ylim(-0.12,1.45)
    def vec(x,y,c,lw=1.2,ls='-'): ax.annotate('',xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,ls=ls,mutation_scale=8))
    vec(1.6,0,'#555555'); vec(0,1.3,'#555555')
    ax.text(1.25,-0.09,'alpha axis',fontsize=6.2,color='#555555'); ax.text(0.03,1.33,'beta axis',fontsize=6.2,color='#555555')
    th=math.radians(30); d=(math.cos(th),math.sin(th)); q=(-math.sin(th),math.cos(th))
    vec(1.25*d[0],1.25*d[1],G,1.5); vec(0.95*q[0]+0.0,0.95*q[1],G,1.5)
    ax.text(1.25*d[0]+0.03,1.25*d[1]-0.07,'d axis (rotor flux)',fontsize=6.4,color=G,fontweight='bold')
    ax.text(0.95*q[0]-0.02,0.95*q[1]+0.05,'q axis',fontsize=6.4,color=G,fontweight='bold',ha='right')
    a=0.95; b=0.55; Ix=a*d[0]+b*q[0]; Iy=a*d[1]+b*q[1]
    vec(Ix,Iy,O,1.8); ax.text(Ix+0.04,Iy+0.02,'current vector',fontsize=6.4,color=O,fontweight='bold')
    ax.plot([a*d[0],Ix],[a*d[1],Iy],color=O,lw=0.8,ls='--'); ax.plot([b*q[0],Ix],[b*q[1],Iy],color=O,lw=0.8,ls='--')
    ax.text(0.5*a*d[0]+0.05,0.5*a*d[1]-0.09,'Id',fontsize=6.4,color=O); ax.text(0.5*b*q[0]-0.14,0.5*b*q[1]+0.02,'Iq',fontsize=6.4,color=O)
    t=np.linspace(0,th,30); ax.plot(0.35*np.cos(t),0.35*np.sin(t),color='#222222',lw=0.8); ax.text(0.40,0.06,'electrical angle',fontsize=6,ha='left')
    return _save(fig,'dq')
def foc():
    fig,ax=_canvas(2.6)
    top=[('Torque\nrequest',2),('Current refs\nId*, Iq*',18.5),('PI controllers\nd and q',35),('Inverse Park\ntransform',51.5),('PWM or\nSVPWM',68),('Inverter\nand motor',84.5)]
    for t,x in top: box(ax,x,62,13,24,t,fs=5.8,bold=True)
    for i in range(5): arrow(ax,(top[i][1]+13,74),(top[i+1][1],74))
    bot=[('Current\nsensors',84.5),('Clarke\ntransform',68),('Park\ntransform',51.5)]
    for t,x in bot: box(ax,x,24,13,20,t,fs=5.8,bold=True,fill='#FFF4E5',edge=O)
    arrow(ax,(91,62),(91,44),O); arrow(ax,(84.5,34),(81,34),O); arrow(ax,(68,34),(64.5,34),O)
    ln(ax,[(51.5,34),(41.5,34)],O,1.2); arrow(ax,(41.5,34),(41.5,62),O)
    box(ax,51.5,2,13,14,'Rotor position\nsensor',fs=5.6,bold=True,fill='#EAEAEA',edge='#666666'); arrow(ax,(58,16),(58,24),'#666666')
    lbl(ax,58,96,'electrical angle',5.8,color='#444444'); arrow(ax,(58,92),(58,86),'#666666')
    lbl(ax,2,12,'Orange path: measured currents and rotor angle',5.8,color=O,ha='left')
    lbl(ax,2,5,'return to the PI comparison (reference minus measured)',5.8,color=O,ha='left')
    return _save(fig,'foc')
def pre():
    fig,ax=_canvas(2.6)
    ln(ax,[(8,62),(26,62)]); switch(ax,26,46,62); ln(ax,[(46,62),(76,62)])
    ln(ax,[(8,28),(22,28)]); switch(ax,22,38,28); ln(ax,[(38,28),(76,28)])
    ln(ax,[(20,62),(20,80),(26,80)]); switch(ax,26,36,80); ln(ax,[(36,80),(40,80)])
    ax.add_patch(plt.Rectangle((40,77),12,6,fc='white',ec='#222222',lw=1)); ln(ax,[(52,80),(56,80),(56,62)])
    ln(ax,[(8,62),(8,50)]); ln(ax,[(8,44),(8,28)]); ln(ax,[(3,50),(13,50)],lw=1.6); ln(ax,[(5.5,44),(10.5,44)],lw=2.4)
    ln(ax,[(66,62),(66,48)]); ln(ax,[(61,48),(71,48)],lw=1.8); ln(ax,[(61,43),(71,43)],lw=1.8); ln(ax,[(66,43),(66,28)])
    box(ax,78,22,20,44,'Inverter\nbridge',fs=6.6,bold=True); ln(ax,[(76,62),(78,62)]); ln(ax,[(76,28),(78,28)])
    lbl(ax,16,40,'HV\nbattery',6); lbl(ax,36,54,'Main positive contactor',5.8); lbl(ax,24,92,'Precharge contactor',5.8); lbl(ax,56,90,'Precharge resistor',5.8)
    lbl(ax,30,20,'Main negative contactor',5.8); lbl(ax,66,72,'DC-link capacitor',5.8)
    return _save(fig,'pre')
def rc():
    fig=plt.figure(figsize=(W_IN,2.0)); ax=fig.add_axes([0.1,0.2,0.86,0.72])
    t=np.linspace(0,5.3,300); ax.plot(t,100*(1-np.exp(-t)),color=G,lw=1.5)
    for k in range(1,6):
        v=100*(1-np.exp(-k)); ax.plot(k,v,'o',color=O,ms=3.5); ax.text(k+0.06,v-7,'%.1f %%'%v,fontsize=6,color='#222222')
    ax.set_xlim(0,5.4); ax.set_ylim(0,108); ax.grid(alpha=.3); ax.tick_params(labelsize=6)
    ax.set_xlabel('Time in time constants (t divided by RC)',fontsize=6.5); ax.set_ylabel('Capacitor voltage (% of supply)',fontsize=6.5)
    return _save(fig,'rc')
def miller():
    fig=plt.figure(figsize=(W_IN,2.0)); ax=fig.add_axes([0.08,0.2,0.89,0.72])
    t=[0,1.5,2.0,4.5,5.0,7.5]; v=[0,5,8,8.3,9.5,15]
    ax.plot(t,v,color=G,lw=1.6)
    ax.axhline(15,color='#999999',lw=0.7,ls=':'); ax.axhline(0,color='#999999',lw=0.7)
    ax.text(0.3,6.3,'1  gate capacitance\n    charges',fontsize=6.2); ax.text(2.4,10.6,'2  Miller plateau:\n    power-terminal voltage\n    changes, loss occurs',fontsize=6.2,color=O,fontweight='bold')
    ax.text(5.3,5.0,'3  gate voltage rises\n    to its final on level',fontsize=6.2)
    ax.set_xlim(0,7.7); ax.set_ylim(-1,17); ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel('Time (schematic)',fontsize=6.5); ax.set_ylabel('Gate voltage (schematic)',fontsize=6.5)
    return _save(fig,'miller')
def loss():
    fig=plt.figure(figsize=(W_IN,1.9)); ax=fig.add_axes([0.3,0.24,0.66,0.72])
    n=['Conduction','Switching','Busbar and other','DC-link capacitor','Gate drive']; v=[900,650,70,45,35]
    ax.barh(n[::-1],v[::-1],color=[O if x in ('Conduction','Switching') else G for x in n[::-1]])
    for i,x in enumerate(v[::-1]): ax.text(x+12,i,'%d W'%x,va='center',fontsize=6.2)
    ax.set_xlim(0,1100); ax.tick_params(labelsize=6.2); ax.set_xlabel('Estimated loss (W); total 1700 W',fontsize=6.5)
    return _save(fig,'loss')
def ntcdiv():
    fig,ax=_canvas(2.2)
    lbl(ax,22,92,'V (reference) = 5 V',6.2,fontweight='bold'); ln(ax,[(22,86),(22,76)],lw=1.4)
    res(ax,22,50,26); lbl(ax,32,63,'pull-up\n10 k',5.8,ha='left')
    ln(ax,[(22,76),(22,76)]); ln(ax,[(22,50),(22,44)]); ax.plot(22,44,'o',ms=3.5,color='#222222'); ln(ax,[(22,44),(60,44)])
    box(ax,60,36,26,16,'ECU analogue\ninput',fs=6,bold=True); lbl(ax,40,48,'V (signal)',6.2,color=G,fontweight='bold')
    ln(ax,[(22,44),(22,38)]); res(ax,22,12,26); ln(ax,[(22,38),(22,38)]); lbl(ax,32,25,'NTC thermistor\n5 k at one temperature',5.8,ha='left')
    ln(ax,[(22,12),(22,8)]); earth(ax,22,8)
    return _save(fig,'ntcdiv')
def phasemiss():
    fig,ax=plt.subplots(figsize=(W_IN,2.3))
    t=np.linspace(0,2,800)
    iu=100*np.sin(2*np.pi*t); iv=100*np.sin(2*np.pi*t-2*np.pi/3); iw=100*np.sin(2*np.pi*t+2*np.pi/3)
    ax.plot(t,iu,color=G,lw=1.3,label='U'); ax.plot(t,iv,color='#1F4E79',lw=1.3,label='V')
    ax.plot(t,iw,color='#888888',lw=0.9,ls='--',label='W expected'); ax.plot(t,np.full_like(t,2.0),color=O,lw=1.8,label='W measured (about 0)')
    ax.axhline(0,color='#888888',lw=0.5); ax.set_ylim(-125,125); ax.set_xlim(0,2)
    ax.set_xlabel('Time (electrical cycles)',fontsize=6.5); ax.set_ylabel('Phase current (arbitrary units)',fontsize=6.2); ax.tick_params(labelsize=6)
    ax.legend(fontsize=5.8,frameon=False,ncol=4,loc='upper center',bbox_to_anchor=(0.5,1.12)); ax.grid(alpha=.3)
    fig.tight_layout(pad=0.4); return _save(fig,'phasemiss')
def cmv():
    fig,ax=plt.subplots(figsize=(W_IN,2.2))
    lv=[0,133.3,266.7,400,266.7,133.3,0,133.3,266.7,133.3,0]
    x=np.arange(len(lv)+1)
    ax.step(x,lv+[lv[-1]],where='post',color=G,lw=1.6)
    for yy in (0,133.3,266.7,400): ax.axhline(yy,color='#BBBBBB',lw=0.5)
    ax.set_yticks([0,133.3,266.7,400]); ax.set_yticklabels(['0','133.3','266.7','400'],fontsize=6)
    ax.set_xticks(x[:-1]+0.5); ax.set_xticklabels(['000','100','110','111','110','100','000','100','110','100','000'],fontsize=5.6)
    ax.set_xlabel('Switching state (U V W; 1 = phase connected to DC+)',fontsize=6.4); ax.set_ylabel('Common-mode voltage (V)',fontsize=6.4)
    ax.set_ylim(-30,440); ax.tick_params(labelsize=6)
    fig.tight_layout(pad=0.4); return _save(fig,'cmv')
def dcdcblock():
    fig,ax=_canvas(2.0)
    names=['HV input\nfilter','Switching\nstage','HF\ntransformer','Rectifier','Output\nfilter','12 V\nsystem']
    n=len(names); w=13; gap=(100-n*w-4)/(n-1)
    xs=[2+i*(w+gap) for i in range(n)]
    for i,(x,t) in enumerate(zip(xs,names)):
        box(ax,x,52,w,30,t,fs=6.4,bold=True,color=G)
        if i<n-1: arrow(ax,(x+w,67),(xs[i+1],67))
    box(ax,xs[1],6,xs[4]+w-xs[1],20,'Control and gate drivers: compare output with target, adjust duty cycle',fs=6.2)
    arrow(ax,(xs[1]+w/2,26),(xs[1]+w/2,52)); arrow(ax,(xs[4]+w/2,52),(xs[4]+w/2,26))
    lbl(ax,xs[2]+w/2,90,'isolation barrier',5.8,color='#B03A2E'); ln(ax,[(xs[2]+w/2,82),(xs[2]+w/2,86)],'#B03A2E',0.8,ls='--'); ln(ax,[(xs[2]+w/2,44),(xs[2]+w/2,52)],'#B03A2E',0.8,ls='--')
    lbl(ax,xs[1]+w/2-1,39,'gate\nsignals',5.4,ha='right'); lbl(ax,xs[4]+w/2+1,39,'feedback',5.4,ha='left')
    return _save(fig,'dcdcblock')
def candiff():
    fig,axs=plt.subplots(3,1,figsize=(W_IN,2.6),sharex=True)
    t=np.linspace(0,10,1000); bit=((t//1)%2==1).astype(float)
    noise=np.where((t>5.2)&(t<5.7),0.8,0.0)
    H=2.5+bit+noise; L=2.5-bit+noise
    axs[0].plot(t,H,color=G,lw=1.2); axs[0].set_ylabel('CAN-H',fontsize=6.2)
    axs[1].plot(t,L,color='#1F4E79',lw=1.2); axs[1].set_ylabel('CAN-L',fontsize=6.2)
    axs[2].plot(t,H-L,color=O,lw=1.4); axs[2].set_ylabel('Difference',fontsize=6.2); axs[2].set_xlabel('Time (arbitrary units)',fontsize=6.4)
    axs[0].annotate('common noise pulse',xy=(5.45,3.4),xytext=(6.4,3.9),fontsize=5.8,arrowprops=dict(arrowstyle='-|>',lw=0.6))
    axs[1].annotate('same pulse',xy=(5.45,2.4),xytext=(6.4,2.9),fontsize=5.8,arrowprops=dict(arrowstyle='-|>',lw=0.6))
    for a in axs: a.tick_params(labelsize=5.5); a.set_yticks([]); a.grid(alpha=.3)
    axs[0].set_ylim(1.3,4.6); axs[1].set_ylim(0.4,3.7); axs[2].set_ylim(-0.4,2.4)
    fig.tight_layout(pad=0.4); return _save(fig,'candiff')
def rotors():
    import math
    fig=plt.figure(figsize=(W_IN,2.5)); ax=fig.add_axes([0,0,1,1]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2.6,2.6); ax.set_ylim(-1.35,1.45)
    for cx,title in ((-1.3,'SPM: magnets on the surface'),(1.3,'IPM: magnets inside the rotor steel')):
        ax.add_patch(plt.Circle((cx,0),1.12,fc='#E6E6E6',ec='#555555',lw=0.9))
        ax.add_patch(plt.Circle((cx,0),0.9,fc='#CFE3D6',ec='#222222',lw=0.9))
        ax.add_patch(plt.Circle((cx,0),0.12,fc='#777777',ec='#222222',lw=0.6))
        ax.text(cx,-1.28,title,ha='center',va='center',fontsize=6.6,fontweight='bold',color=G)
    from matplotlib.patches import Wedge,Polygon
    for k in range(4):
        a=k*90+10; col=O if k%2==0 else '#1F4E79'
        ax.add_patch(Wedge((-1.3,0),0.9,a,a+70,width=0.16,fc=col,ec='#222222',lw=0.6))
    for k in range(4):
        th=math.radians(k*90+45); col=O if k%2==0 else '#1F4E79'
        c=(1.3+0.58*math.cos(th),0.58*math.sin(th)); w=0.62;h=0.16
        t=th+math.pi/2
        pts=[(c[0]+dx*math.cos(t)-dy*math.sin(t),c[1]+dx*math.sin(t)+dy*math.cos(t)) for dx,dy in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]
        ax.add_patch(Polygon(pts,fc=col,ec='#222222',lw=0.6))
    ax.text(0,1.32,'orange and blue = opposite magnet polarity; grey ring = stator side',ha='center',fontsize=5.6,color='#444444')
    return _save(fig,'rotors')
def tslip():
    s=np.linspace(-0.6,1.0,800); s=s[np.abs(s)>1e-3]
    Rth,R2,X=0.1,0.2,1.0
    T=(R2/s)/((Rth+R2/s)**2+X**2)
    T=T/np.max(T)
    fig,ax=plt.subplots(figsize=(W_IN*0.8,2.4))
    ax.plot(s[s>0],T[s>0],color=G,lw=1.6); ax.plot(s[s<0],T[s<0],color=O,lw=1.6)
    ax.axhline(0,color='#888888',lw=0.6); ax.axvline(0,color='#888888',lw=0.6)
    i=np.argmax(T); ax.plot(s[i],T[i],'o',color='#222222',ms=3); ax.annotate('breakdown torque',xy=(s[i],T[i]),xytext=(s[i]+0.12,0.95),fontsize=6.2,arrowprops=dict(arrowstyle='-|>',lw=0.6))
    ax.text(0.5,-0.15,'motoring (positive slip)',fontsize=6.2,color=G,ha='center'); ax.text(-0.3,0.2,'generating\n(negative slip)',fontsize=6.2,color=O,ha='center')
    ax.text(0.98,0.12,'standstill, s = 1',fontsize=5.8,ha='right')
    ax.set_xlabel('Slip s',fontsize=6.5); ax.set_ylabel('Torque (normalised)',fontsize=6.5); ax.tick_params(labelsize=6); ax.grid(alpha=.3); ax.set_ylim(-1.1,1.15)
    fig.tight_layout(pad=0.4); return _save(fig,'tslip')
def bemf():
    fig,ax=plt.subplots(figsize=(W_IN*0.8,2.3))
    n=np.linspace(0,1.6,200); VL=1.0
    ax.plot(n,n,color='#888888',lw=1.2,ls='--',label='back EMF, no flux reduction')
    ax.plot(n,np.minimum(n,VL),color=G,lw=1.8,label='with field weakening above base speed')
    ax.axhline(VL,color='#B03A2E',lw=1.0); ax.text(0.03,1.04,'inverter voltage limit',fontsize=6.2,color='#B03A2E')
    ax.axvline(1.0,color='#BBBBBB',lw=0.7); ax.text(1.02,0.12,'base speed',fontsize=6.2)
    ax.set_xlabel('Motor speed (relative)',fontsize=6.5); ax.set_ylabel('Voltage (relative)',fontsize=6.5)
    ax.set_xlim(0,1.6); ax.set_ylim(0,1.7); ax.tick_params(labelsize=6); ax.legend(fontsize=5.8,frameon=False,loc='upper left',bbox_to_anchor=(0,0.93)); ax.grid(alpha=.3)
    fig.tight_layout(pad=0.4); return _save(fig,'bemf')
def tspeed():
    n=np.linspace(50,12000,600); P=300*4000/9550
    T=np.where(n<=4000,300,P*9550/n); Pw=T*n/9550
    fig,ax=plt.subplots(figsize=(W_IN*0.85,2.5))
    ax.plot(n,T,color=G,lw=1.8,label='torque (Nm)'); ax.set_xlabel('Motor speed (rpm)',fontsize=6.5); ax.set_ylabel('Torque (Nm)',fontsize=6.5,color=G)
    ax2=ax.twinx(); ax2.plot(n,Pw,color=O,lw=1.6,ls='--',label='power (kW)'); ax2.set_ylabel('Power (kW)',fontsize=6.5,color=O)
    ax.set_ylim(0,340); ax2.set_ylim(0,150); ax.set_xlim(0,12000)
    for a in (ax,ax2): a.tick_params(labelsize=6)
    ax.axvline(4000,color='#BBBBBB',lw=0.7); ax.text(4100,20,'base speed',fontsize=6)
    ax.text(1800,312,'constant torque',fontsize=6.2,ha='center',color=G); ax.text(8000,300,'constant power',fontsize=6.2,ha='center',color=O)
    for x,y in ((8000,150),(12000,100)): ax.plot(x,y,'o',color=G,ms=3); ax.text(x-(500 if x>11000 else 0),y+14,'%d Nm'%y,fontsize=6,ha='center')
    ax.grid(alpha=.3); fig.tight_layout(pad=0.4); return _save(fig,'tspeed')
def arbit():
    fig,ax=plt.subplots(figsize=(W_IN*0.8,2.0))
    names=['Driver request','Battery limit','Inverter thermal limit','Traction control limit','Final request']; v=[250,210,230,170,170]
    cols=['#9DB8A8','#9DB8A8','#9DB8A8','#9DB8A8',O]
    ax.barh(names[::-1],v[::-1],color=cols[::-1],edgecolor='#222222',lw=0.6)
    for i,x in enumerate(v[::-1]): ax.text(x+4,i,'%d Nm'%x,va='center',fontsize=6.4)
    ax.set_xlim(0,300); ax.tick_params(labelsize=6.4); ax.set_xlabel('Torque (Nm)',fontsize=6.5); ax.grid(axis='x',alpha=.3)
    fig.tight_layout(pad=0.4); return _save(fig,'arbit')
def quadrants():
    fig,ax=plt.subplots(figsize=(W_IN*0.62,2.5))
    ax.axhline(0,color='#222222',lw=1); ax.axvline(0,color='#222222',lw=1)
    ax.set_xlim(-1,1); ax.set_ylim(-1,1)
    for x,y,t,c in [(0.5,0.55,'I\nForward motoring\nspeed +, torque +',LGm),(0.5,-0.55,'IV\nReverse regeneration\nspeed −, torque +'.replace('speed −, torque +','speed +, torque −'),'#FBE3C6'),(-0.5,0.55,'II\nReverse regeneration\nspeed −, torque +','#FBE3C6'),(-0.5,-0.55,'III\nReverse motoring\nspeed −, torque −',LGm)]:
        pass
    q=[(0.5,0.5,'I  Forward motoring\nspeed +, torque +',LGm),(0.5,-0.5,'II  Forward regeneration\nspeed +, torque −','#FBE3C6'),(-0.5,-0.5,'III  Reverse motoring\nspeed −, torque −',LGm),(-0.5,0.5,'IV  Reverse regeneration\nspeed −, torque +','#FBE3C6')]
    for x,y,t,c in q:
        ax.add_patch(plt.Rectangle((x-0.5 if x>0 else x-0.5,y-0.5),1,1,fc=c,ec='none',alpha=.8)); ax.text(x,y,t,ha='center',va='center',fontsize=6.4)
    ax.axhline(0,color='#222222',lw=1); ax.axvline(0,color='#222222',lw=1)
    ax.set_xlabel('Speed  (positive = forward rotation)',fontsize=6.5); ax.set_ylabel('Torque',fontsize=6.5)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.98,-0.07,'speed',fontsize=5.8,ha='right'); ax.text(0.03,0.93,'torque',fontsize=5.8)
    fig.tight_layout(pad=0.4); return _save(fig,'quadrants')
def lossbar():
    fig,ax=_canvas(1.7)
    s=0.62
    ax.add_patch(plt.Rectangle((3,38),22,100*s*0.5,fc=G,ec='none')); lbl(ax,14,63,'DC link\n100 kW',6.6,color='white',fontweight='bold')
    box(ax,30,40,14,28,'Inverter\n98 %',fs=6.6,bold=True)
    ax.add_patch(plt.Rectangle((49,38),22*0.98,49*0.98*0.5*2*s/1.0*0.5+0,fc=G,ec='none')) if False else None
    ax.add_patch(plt.Rectangle((49,38),22,0.98*100*s*0.5,fc=G,ec='none')); lbl(ax,60,61,'98 kW',6.6,color='white',fontweight='bold')
    box(ax,76,40,14,28,'Motor\n95 %',fs=6.6,bold=True)
    ax.add_patch(plt.Rectangle((93,38),6,0.931*100*s*0.5,fc=O,ec='none'))
    lbl(ax,96,28,'93.1 kW\nshaft',6.2)
    arrow(ax,(25,54),(30,54)); arrow(ax,(44,54),(49,54)); arrow(ax,(71,54),(76,54)); arrow(ax,(90,54),(93,54))
    arrow(ax,(37,40),(37,22),O); lbl(ax,37,15,'2.0 kW\nheat',6.2,color=O)
    arrow(ax,(83,40),(83,22),O); lbl(ax,83,15,'4.9 kW\nheat',6.2,color=O)
    return _save(fig,'lossbar')
def effmap():
    n=np.linspace(0,12000,300); T=np.linspace(0,300,300); N,TT=np.meshgrid(n,T)
    Tmax=np.where(n<=4000,300,300*4000/np.maximum(n,1)); env=TT<=Tmax[None,:]
    eta=0.975-0.07*(TT/300)**2-0.06*(N/12000)**2-0.04*np.exp(-TT/40)
    eta=np.where(env,eta,np.nan)
    fig,ax=plt.subplots(figsize=(W_IN*0.85,2.4))
    cs=ax.contourf(N,TT,eta*100,levels=[80,85,88,90,92,94,96],cmap='Greens',extend='both',alpha=.45)
    c2=ax.contour(N,TT,eta*100,levels=[88,92,94.5],colors='#333333',linewidths=0.5)
    ax.clabel(c2,fmt='%.4g %%',fontsize=5.5)
    ax.plot(n,Tmax,color=O,lw=1.6)
    ax.set_xlabel('Motor speed (rpm)',fontsize=6.5); ax.set_ylabel('Torque (Nm)',fontsize=6.5); ax.tick_params(labelsize=6)
    bb=dict(fc='white',ec='none',alpha=.8,pad=1.2); ax.text(250,215,'copper loss\ndominates',fontsize=5.8,bbox=bb); ax.text(9300,45,'iron loss, windage and\nfield-weakening current',fontsize=5.8,ha='center',bbox=bb)
    ax.text(2500,12,'light load: fixed losses',fontsize=5.8,bbox=bb); ax.text(7600,175,'torque limit',fontsize=5.8,color=O)
    ax.set_xlim(0,12000); ax.set_ylim(0,310); fig.tight_layout(pad=0.4); return _save(fig,'effmap')
def resolver():
    a=np.linspace(0,360,721)
    fig,axs=plt.subplots(2,1,figsize=(W_IN,2.6),sharex=True)
    axs[0].plot(a,np.sin(np.radians(a)),color=G,lw=1.4,label='sine envelope'); axs[0].plot(a,np.cos(np.radians(a)),color=O,lw=1.4,label='cosine envelope')
    axs[0].axhline(0,color='#888888',lw=0.6); axs[0].legend(fontsize=5.8,ncol=2,loc='upper center',bbox_to_anchor=(0.5,1.22),frameon=False)
    axs[0].set_ylabel('normalised',fontsize=6.2); axs[0].grid(alpha=.3)
    th=np.degrees(np.arctan2(np.sin(np.radians(a)),np.cos(np.radians(a))))%360
    th[np.argmax(np.abs(np.diff(th,prepend=th[0]))>180)-0:]  # no-op
    t=th.copy(); jump=np.where(np.abs(np.diff(t))>180)[0]
    seg=np.split(np.arange(len(t)),jump+1)
    for s in seg: axs[1].plot(a[s],t[s],color=G,lw=1.4)
    axs[1].set_ylabel('atan2 angle (°)',fontsize=6.2); axs[1].set_xlabel('Shaft angle (°)',fontsize=6.5); axs[1].set_xticks(range(0,361,45)); axs[1].set_yticks([0,90,180,270,360]); axs[1].grid(alpha=.3)
    for ax in axs: ax.tick_params(labelsize=6)
    fig.tight_layout(pad=0.4); return _save(fig,'resolver')
def motortemp():
    fig,ax=_canvas(2.5)
    box(ax,12,18,76,64,'',fill='white',edge='#222222')
    box(ax,12,18,76,12,'Liquid-cooled housing / coolant jacket',fs=6.2,fill='#DCE9F3',edge='#5B7FA6')
    ax.add_patch(plt.Rectangle((22,34),56,44,fc='#EEEEEE',ec='#222222',lw=1)); lbl(ax,50,75.5,'Stator core',6.2)
    ax.add_patch(plt.Rectangle((30,40),40,32,fc='#F7D9A8',ec='#222222',lw=0.9)); lbl(ax,50,69.3,'Stator winding',6.0)
    ax.add_patch(plt.Rectangle((38,45),24,22,fc='#9DB8A8',ec='#222222',lw=0.9)); lbl(ax,50,56,'Rotor\n(magnets)',6.4)
    ax.add_patch(plt.Rectangle((8,48),10,8,fc='#BBBBBB',ec='#222222')); ax.add_patch(plt.Rectangle((82,48),10,8,fc='#BBBBBB',ec='#222222')); lbl(ax,5,60,'shaft',5.6); 
    for x,y,t,tx,ty in [(34,56,'1',2,92),(25,70,'2',22,92),(80,24,'3',40,92),(44,48,'4',58,92),(15,52,'5',76,92)]:
        ax.plot(x,y,'o',ms=7,mfc=O,mec='#222222'); ax.text(x,y,t,fontsize=5.5,ha='center',va='center',fontweight='bold')
    lbl(ax,50,8,'1 winding   2 core   3 housing / coolant   4 rotor (usually a model estimate)   5 bearing area',5.8)
    return _save(fig,'motortemp')
def derate():
    fig,ax=plt.subplots(figsize=(W_IN*0.8,2.1))
    T=np.array([0,60,90,110,130,150,160]); L=np.array([100,100,100,85,45,0,0])
    ax.fill_between([0,60],0,110,color=LGm); ax.fill_between([60,90],0,110,color='#F5F0C8'); ax.fill_between([90,130],0,110,color='#FBE3C6'); ax.fill_between([130,160],0,110,color='#F4C9C0')
    ax.plot(T,L,color=G,lw=1.8)
    for x,t in [(30,'normal'),(75,'warning'),(110,'derating'),(145,'protection')]: ax.text(x,104,t,fontsize=6.2,ha='center')
    ax.set_ylim(0,115); ax.set_xlim(0,160); ax.set_xlabel('Motor temperature (conceptual scale)',fontsize=6.5); ax.set_ylabel('Available torque (% of maximum)',fontsize=6.2); ax.tick_params(labelsize=6)
    fig.tight_layout(pad=0.4); return _save(fig,'derate')

FIGS=dict(quadrants=quadrants,lossbar=lossbar,effmap=effmap,resolver=resolver,motortemp=motortemp,derate=derate,rotors=rotors,tslip=tslip,bemf=bemf,tspeed=tspeed,arbit=arbit,phasemiss=phasemiss,cmv=cmv,dcdcblock=dcdcblock,candiff=candiff,dq=dq,foc=foc,pre=pre,rc=rc,miller=miller,loss=loss,ntcdiv=ntcdiv,bridge=bridge,sinepwm=sinepwm,deadtime=deadtime,vectors=vectors,flowdt=flowdt,rnet=rnet,tau=tau,motor=motor,dcdc=dcdc,obcflow=obcflow,ntccurves=ntccurves,ctrlloop=ctrlloop,chiller=chiller,fridge=fridge,hpmodes=hpmodes,heat15=heat15,thermalarch=thermalarch,modtemps=modtemps,affinity=affinity,valve3=valve3,limits=limits,cccv=cccv,heat=heat,ntc=ntc,dtcfmt=dtcfmt,decision=decision,v2x=v2x,bidir=bidir,triangle=triangle,cpcircuit=cpcircuit,pwm=pwm,duty=duty,states=states,ppcircuit=ppcircuit,commarch=commarch,logic=logic,feedback=feedback,contactor=contactor,precharge=precharge)
def math(s): return s.replace('\\qquad','\\quad\\quad')
def cell(x): return x.strip()
def parse(path,state):
    L=open(path).read().split('\n'); F=[]; i=0
    def text(s): return esc(s)
    while i<len(L):
        s=L[i]; i+=1
        if not s.strip(): continue
        if s.startswith('# '):
            num,title=[x.strip() for x in s[2:].split('|')]
            state.update(n=num,k=0)
            if F: F.append(CondPageBreak(170))
            F+=h1(num,title)
        elif s.startswith('## '):
            state['k']+=1; F.append(P(esc('%s.%d %s'%(state['n'],state['k'],s[3:])),'h2'))
        elif s.startswith('### '): F.append(P(esc(s[4:]),'h3'))
        elif s.startswith('= '): F.append(P(esc(s[2:]),'lab'))
        elif s.startswith('- '): F.append(Paragraph(esc(s[2:]),S['bul'],bulletText='•'))
        elif re.match(r'^\d+\. ',s):
            n,t=s.split('. ',1); F.append(Paragraph(esc(t),S['bul'],bulletText=n+'.'))
        elif s.startswith('! '): F+=callout(s[2:])
        elif s.startswith('| '):
            rows=[s]
            while i<len(L) and L[i].startswith('| '): rows.append(L[i]); i+=1
            rows=[[cell(x) for x in r[2:].split('|')] for r in rows]
            # a repeated header inside a block starts a new table
            groups=[[rows[0]]]
            for r in rows[1:]:
                if r[0] in('Three-phase 400 V','Customer complaint','Symptom','Type 2 contact','Characteristic'): groups.append([r])
                else: groups[-1].append(r)
            for g in groups: F+=table(g)
        elif s.startswith('@eq '): F+=[KeepTogether(eqflow(math(s[4:])))]
        elif s.startswith('@where '):
            g=[P('Where:','lab')]+[Paragraph(esc(w.strip()),S['bul'],bulletText='•') for w in s[7:].split(';')]
            if F and isinstance(F[-1],KeepTogether): g=list(F.pop()._content)+g
            F.append(KeepTogether(g))
        elif s=='@wave':
            F+=FIGURE(fig_wave(),'A 230 V RMS, 50 Hz sine wave, showing RMS and peak values.')['flows']
        elif s=='@curve':
            F+=FIGURE(fig_curve(),'Illustrative DC charging curve. Not measured data from any vehicle.')['flows']
        elif s.startswith('@fig '):
            name,cap=[x.strip() for x in s[5:].split('|',1)]
            F+=FIGURE(FIGS[name](),cap)['flows']
        elif s.startswith('@chain '):
            name,cap=[x.strip() for x in s[7:].split('|',1)]; steps=[]
            while L[i]!='@end':
                a,_,b=L[i].partition(' :: '); steps.append((a,b or None)); i+=1
            i+=1
            h=sum(0.46 if b else 0.34 for a,b in steps)*(1.15 if len(steps)>8 else 1)
            F+=FIGURE(chain(name,steps,h),cap)['flows']
        elif s.startswith('@ex '):
            title=s[4:]; d={'S':[]}
            while L[i]!='@end':
                k,v=L[i].split(': ',1); i+=1
                if k=='S': d['S'].append(v)
                else: d[k]=v
            i+=1
            g=[P(esc('Worked example: '+title),'h3'),P('<b>Given:</b> '+esc(d['G'])),P('<b>Required:</b> '+esc(d['R'])),P('Formula:','lab')]+eqflow(math(d['F']),10)
            if d['S']:
                g.append(P('Substitution and steps:','lab'))
                for x in d['S']: g+=eqflow(math(x),10)
            g.append(P('Answer:','lab')); g+=eqflow('\\boxed{'+math(d['A'])+'}',10)
            F+=[KeepTogether(g),P('<b>Interpretation:</b> '+esc(d['I']))]
        else: F.append(P(esc(s)))
    return F
def is_table(f):
    if isinstance(f,KeepTogether): return bool(f._content) and is_table(f._content[0])
    return isinstance(f,Table)
if __name__=='__main__':
    out=sys.argv[1]; F=[]; st={}
    for p in sys.argv[2:]:
        if F: F.append(CondPageBreak(170))
        F+=parse(p,st)
    for f,g in zip(F,F[1:]):
        if isinstance(f,Paragraph) and f.style.name=='body' and len(f.getPlainText())<90 and (is_table(g) or f.getPlainText().endswith(':')): f._lead=True
    gen.Doc(os.path.join(BUILD,out)).build(glue(F))
    print('figures',FIG[0])
