"""Task 4 diagrams (figures 23-29), 'prepared for this handbook'. Drawn from the lessons' own text and numbers; no source image was relevant."""
import numpy as np
from figs import *
import matplotlib.pyplot as plt
F4=6.1
def dcdc_chain():
    fig,ax=new(5.3,3.1); f=F4
    box(ax,0.0,2.35,1.3,0.55,'HV traction\nbattery',fs=f,bold=True); box(ax,1.6,2.35,1.3,0.55,'HV contactors and\ndistribution',fs=f)
    arrow(ax,(1.3,2.62),(1.6,2.62)); arrow(ax,(2.9,2.62),(3.2,2.62)); ax.text(3.25,2.62,'400 V or 800 V DC',fontsize=5.6,va='center',color='#555')
    names=['HV input\nstage','Switching\nstage','High-freq.\ntransformer','Rectifier','Output\nfilter']; x=0.0; w=0.88; gap=0.2
    for i,n in enumerate(names):
        box(ax,x,1.2,w,0.7,n,fs=f,bold=(i==1),fc=('#FFF4E5' if i==1 else LG),ec=(O if i==1 else G))
        if i<4: arrow(ax,(x+w,1.55),(x+w+gap,1.55))
        x+=w+gap
    arrow(ax,(0.44,2.35),(0.44,1.9))
    ax.text(5.3,2.05,'isolated type shown; no transformer in non-isolated designs',fontsize=5.3,color='#555',ha='right')
    box(ax,1.05,0.1,1.8,0.55,'Control and gate-driver circuits',fs=f); arrow(ax,(1.95,0.65),(1.95,1.2),ls='--')
    box(ax,3.3,0.1,1.95,0.55,'12 V / 48 V bus:\nLV battery and vehicle loads',fs=f,bold=True,fc='#EAF2FB',ec='#2B6CB0')
    arrow(ax,(4.7,1.2),(4.7,0.65),c='#2B6CB0')
    ax.plot([4.4,4.4],[1.2,0.9],color=O,lw=1.0,ls='--'); ax.plot([4.4,2.85],[0.9,0.9],color=O,lw=1.0,ls='--'); ax.plot([2.85,2.85],[0.9,0.65],color=O,lw=0.0)
    ax.text(3.3,0.76,'output feedback',fontsize=5.4,color='#B35C00',ha='center')
    save(fig,'m3_dcdc_chain')
def feed_drop():
    fig,ax=new(5.3,1.7); f=F4
    box(ax,0.0,0.6,1.3,0.75,'DC-DC converter\noutput: 14.0 V',fs=f,bold=True)
    box(ax,1.9,0.6,1.5,0.75,'Feed wiring, fuse and\nconnections\n12.0 A flowing',fs=f,fc='#FFF4E5',ec=O)
    box(ax,4.0,0.6,1.3,0.75,'12 V battery\nterminals: 11.9 V',fs=f,bold=True,fc='#EAF2FB',ec='#2B6CB0')
    arrow(ax,(1.3,0.98),(1.9,0.98)); arrow(ax,(3.4,0.98),(4.0,0.98))
    ax.text(2.65,0.3,'voltage drop 14.0 − 11.9 = 2.1 V   →   R = 2.1 / 12.0 = 0.175 Ω   →   P = 12.0² × 0.175 = 25.2 W',fontsize=5.8,ha='center',color='#B35C00',fontweight='bold')
    save(fig,'m3_feed_drop')
def obc_chain():
    fig,ax=new(5.3,3.0); f=F4
    top=['AC supply and\ncharging inlet','AC input protection','EMI input\nfilter','Rectifier']
    bot=['Power-factor\ncorrection (PFC)','DC-link\ncapacitors','Isolated DC-DC\nstage','HV traction\nbattery']
    w=1.1;gap=0.3
    for i,n in enumerate(top):
        box(ax,i*(w+gap),2.0,w,0.7,n,fs=f,bold=(i==0))
        if i<3: arrow(ax,(i*(w+gap)+w,2.35),((i+1)*(w+gap),2.35))
    for i,n in enumerate(bot):
        box(ax,i*(w+gap),0.85,w,0.7,n,fs=f,bold=(i in (0,3)),fc=('#FFF4E5' if i==0 else LG),ec=(O if i==0 else G))
        if i<3: arrow(ax,(i*(w+gap)+w,1.2),((i+1)*(w+gap),1.2))
    ax.plot([w*4+gap*3-0.55,w*4+gap*3-0.55],[2.0,1.85],color=G,lw=1.3); ax.plot([w*4+gap*3-0.55,0.55],[1.85,1.85],color=G,lw=1.3); arrow(ax,(0.55,1.85),(0.55,1.55))
    box(ax,0.0,0.0,5.3,0.5,'Charging control: BMS limits, VCU, charging controller, EVSE signalling',fs=5.6,fc='#EAF2FB',ec='#2B6CB0')
    ax.text(5.28,1.7,'AC → pulsating DC → shaped current → regulated charging DC',fontsize=5.4,ha='right',color='#555')
    save(fig,'m3_obc_chain')
def ac_dc_paths():
    fig,ax=new(5.3,2.0); f=F4
    ax.text(0.0,1.85,'AC charging',fontsize=6.4,fontweight='bold',color=G)
    for i,(n,b) in enumerate([('AC EVSE\n(supplies AC)',False),('Vehicle AC\ninlet',False),('Onboard charger\nAC → DC',True),('HV battery',False)]):
        box(ax,i*1.35,1.15,1.1,0.6,n,fs=f,bold=b,fc=('#FFF4E5' if b else LG),ec=(O if b else G))
        if i<3: arrow(ax,(i*1.35+1.1,1.45),((i+1)*1.35,1.45))
    ax.text(0.0,0.95,'DC fast charging',fontsize=6.4,fontweight='bold',color='#2B6CB0')
    for i,(n,b) in enumerate([('DC charger\n(converts AC to DC)',False),('Vehicle DC\ninlet',False),('Onboard charger\n(bypassed)',True),('HV battery',False)]):
        box(ax,i*1.35,0.2,1.1,0.6,n,fs=f,fc=('#F2F2F2' if b else LG),ec=('#999' if b else '#2B6CB0'))
        if i<3: arrow(ax,(i*1.35+1.1,0.5),((i+1)*1.35,0.5),c=('#bbb' if i==1 else '#2B6CB0'))
    save(fig,'m3_ac_dc_paths')
def emi_path():
    fig,ax=new(5.3,2.7); f=F4
    ax.text(0.0,2.55,'Sources',fontsize=6.4,fontweight='bold',color=G); ax.text(1.95,2.55,'Coupling',fontsize=6.4,fontweight='bold',color=G); ax.text(3.75,2.55,'Affected circuits',fontsize=6.4,fontweight='bold',color=G)
    src=['Inverter and converter\nswitching (fast dV/dt, di/dt)','DC-link switching\ntransients','High-current phase\ncables']
    for i,s in enumerate(src): box(ax,0.0,1.7-i*0.75+0.15,1.65,0.6,s,fs=5.6)
    box(ax,1.95,0.55,1.45,1.55,'Conducted\npaths\n\nRadiated\ncoupling\n\nCommon-mode voltage\nand parasitic\ncapacitance',fs=5.6,fc='#FFF4E5',ec=O)
    vic=['Resolver SIN/COS\nand other sensor signals','PWM-sensor and\ngate-drive signals','Charger input\n(EMI filter)','Motor bearings\n(discharge currents)']
    for i,s in enumerate(vic): box(ax,3.75,1.78-i*0.55,1.55,0.45,s,fs=5.3)
    for i in range(3): arrow(ax,(1.65,1.75-i*0.75+0.1),(1.95,1.33),lw=0.9)
    for i in range(4): arrow(ax,(3.4,1.33),(3.75,2.0-i*0.55),lw=0.9,c=O)
    save(fig,'m3_emi_path')
def control_hierarchy():
    fig,ax=new(5.3,2.6); f=F4
    box(ax,1.9,2.0,1.5,0.5,'Vehicle control unit (VCU)',fs=f,bold=True,fc='#FFF4E5',ec=O)
    ax.plot([2.65,2.65],[2.0,1.65],color=K,lw=1.2); ax.plot([0.05,5.25],[1.65,1.65],color='#2B6CB0',lw=2.2)
    ax.text(5.25,1.72,'in-vehicle network (CAN, CAN FD, LIN, Ethernet…)',fontsize=5.3,ha='right',color='#2B6CB0')
    names=['Motor control\nECU / inverter','BMS','ABS / ESC','Brake ECU','Thermal ECU','OBC / DC-DC\ncontrollers']
    w=0.78;gap=0.12;x=0.0
    for n in names:
        box(ax,x,0.55,w,0.65,n,fs=5.2,bold=(n.startswith('Motor')))
        ax.plot([x+w/2,x+w/2],[1.65,1.2],color=K,lw=1.0); x+=w+gap
    ax.text(0.0,0.15,'Exact architecture varies: some functions are integrated into one controller, others distributed.',fontsize=5.4,color='#555')
    save(fig,'m3_control_hierarchy')
def torque_chain():
    fig,ax=plt.subplots(figsize=(5.3,2.0))
    labs=['Case 1: VCU request\nlimited by system','Case 2: request limited\nby BMS discharge power']; req=[250,280]; allow=[170,165]
    x=np.arange(2); w=0.28
    b1=ax.bar(x-w/2,req,w,color='#2B6CB0',label='requested torque'); b2=ax.bar(x+w/2,allow,w,color=G,label='available / permitted torque (actual follows it)')
    for r,v in list(zip(b1,req))+list(zip(b2,allow)): ax.text(r.get_x()+r.get_width()/2,v+5,'%d Nm'%v,ha='center',fontsize=5.8)
    ax.text(0,278,'difference 80 Nm',ha='center',fontsize=6,color='#B35C00',fontweight='bold'); ax.text(1,308,'difference 115 Nm',ha='center',fontsize=6,color='#B35C00',fontweight='bold')
    ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=5.8); ax.set_yticks([]); ax.set_ylim(0,330)
    ax.legend(fontsize=5.4,frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.22),ncol=2)
    for s in ('top','right','left'): ax.spines[s].set_visible(False)
    fig.tight_layout(pad=0.4); save(fig,'m3_torque_chain')
if __name__=='__main__':
    dcdc_chain(); feed_drop(); obc_chain(); ac_dc_paths(); emi_path(); control_hierarchy(); torque_chain()
