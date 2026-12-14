"""Task 2 schematics, 'prepared for this handbook'. Drawn from the lessons' own numbers; no source image was relevant."""
import numpy as np
from figs import *
import matplotlib.pyplot as plt
FS2=6.2
def _ax(w,h):
    fig,ax=plt.subplots(figsize=(w,h)); return fig,ax
def duty():
    fig,ax=_ax(5.3,2.1); ax.axis('off'); ax.set_xlim(-1.9,200); ax.set_ylim(-0.3,8.0)
    for k,(d,y) in enumerate([(0.2,5.6),(0.5,3.0),(0.8,0.4)]):
        xs=[0];ys=[y]
        for p in range(2):
            a=p*100; xs+=[a,a,a+100*d,a+100*d]; ys+=[y,y+1.7,y+1.7,y]
        xs+=[200];ys+=[y]
        ax.plot(xs,ys,color=[G,'#2B6CB0',O][k],lw=1.5); ax.plot([0,200],[y,y],color='#ccc',lw=0.5,zorder=0)
        ax.text(-3,y+0.85,'D = %d %%\nON %d µs'%(d*100,d*100),ha='right',va='center',fontsize=FS2,fontweight='bold',color=[G,'#2B6CB0','#B35C00'][k])
    for x in (0,100,200): ax.plot([x,x],[-0.1,7.7],color='#999',lw=0.5,ls=':')
    ax.text(50,7.75,'one 100 µs switching period',fontsize=FS2,ha='center',va='bottom',color=K)
    ax.text(150,7.75,'next period',fontsize=FS2,ha='center',va='bottom',color=K)
    save(fig,'m3_duty')
def spwm():
    fig,(a1,a2)=plt.subplots(2,1,figsize=(5.3,2.9),gridspec_kw={'height_ratios':[1.5,1]},sharex=True)
    t=np.linspace(0,1,2000); n=12
    car=2*np.abs(2*((t*n)%1)-1)-1; ref=0.8*np.sin(2*np.pi*t)
    a1.plot(t,car,color='#2B6CB0',lw=0.9,label='triangular carrier'); a1.plot(t,ref,color=O,lw=1.6,label='sinusoidal reference (m$_a$ = 0.8)')
    a1.legend(fontsize=5.8,loc='upper right',ncol=2,frameon=False,bbox_to_anchor=(1.0,1.28)); a1.set_yticks([]); 
    pw=(ref>car).astype(float); a2.step(t,pw,color=G,lw=1.1,where='post'); a2.set_yticks([0,1]); a2.set_yticklabels(['OFF','ON'],fontsize=5.8); a2.set_xticks([])
    a2.set_xlabel('one electrical cycle (qualitative)',fontsize=5.8); a2.text(0.01,1.15,'resulting switching command',fontsize=5.8,color=G)
    for a in (a1,a2):
        for s in ('top','right'): a.spines[s].set_visible(False)
    a1.tick_params(labelsize=5.5); fig.tight_layout(pad=0.4); save(fig,'m3_spwm')
def three_phase():
    fig,ax=_ax(5.3,1.9)
    t=np.linspace(0,360,500)
    for ph,sh,c in [('U',0,O),('V',120,'#2B6CB0'),('W',240,G)]:
        ax.plot(t,np.sin(np.radians(t-sh)),color=c,lw=1.5,label=ph)
    ax.axhline(0,color='#aaa',lw=0.6); ax.set_xticks([0,90,180,270,360]); ax.set_xticklabels(['0°','90°','180°','270°','360°'],fontsize=5.8); ax.set_yticks([])
    ax.set_xlabel('electrical angle ωt',fontsize=5.8); ax.legend(fontsize=6,ncol=3,frameon=False,loc='upper right',bbox_to_anchor=(1,1.18))
    for s in ('top','right'): ax.spines[s].set_visible(False)
    ax.text(125,-1.3,'V and W lag U by 120° and 240°',fontsize=5.8,color=K,ha='left'); ax.set_ylim(-1.45,1.2)
    fig.tight_layout(pad=0.4); save(fig,'m3_three_phase')
def foc_flow():
    fig,ax=new(5.3,3.1); f=5.9
    box(ax,0.0,2.1,0.95,0.7,'Torque\nrequest',fs=f)
    box(ax,1.15,2.1,0.95,0.7,'Current\nreferences\nI$_d$*, I$_q$*',fs=f)
    box(ax,2.3,2.1,0.95,0.7,'PI current\ncontrollers\n(d and q)',fs=f,bold=True,fc='#FFF4E5',ec=O)
    box(ax,3.45,2.1,0.85,0.7,'Inverse Park\n+ PWM / SVPWM',fs=5.5)
    box(ax,4.45,2.1,0.85,0.7,'Gate drivers,\ninverter,\nmotor',fs=f,bold=True)
    for a,b in [(0.95,1.15),(2.1,2.3),(3.25,3.45),(4.3,4.45)]: arrow(ax,(a,2.45),(b,2.45))
    box(ax,4.45,0.75,0.85,0.7,'Phase-current\nsensors',fs=f)
    box(ax,3.0,0.75,1.2,0.7,'Clarke, then Park\nI$_{abc}$ → I$_d$, I$_q$',fs=5.5)
    arrow(ax,(4.87,2.1),(4.87,1.45),c=O); arrow(ax,(4.45,1.1),(4.2,1.1),c=O)
    ax.plot([3.6,3.6],[1.45,1.75],color=O,lw=1.2); ax.plot([2.78,3.6],[1.75,1.75],color=O,lw=1.2); arrow(ax,(2.78,1.75),(2.78,2.1),c=O)
    ax.plot([3.6,3.6],[1.1,1.45],color=O,lw=0) 
    ax.plot([3.0,3.0],[1.1,1.1],color=O,lw=0)
    box(ax,0.0,0.75,1.7,0.7,'Rotor position\n(resolver or encoder)',fs=f,fc='#EAF2FB',ec='#2B6CB0')
    ax.plot([1.7,3.0],[1.1,1.1],color='#2B6CB0',lw=1.2,ls='--'); arrow(ax,(2.35,1.1),(3.0,1.1),c='#2B6CB0',ls='--',lw=1.2)
    ax.plot([0.85,0.85],[1.45,3.0],color='#2B6CB0',lw=1.0,ls='--'); ax.plot([0.85,3.87],[3.0,3.0],color='#2B6CB0',lw=1.0,ls='--'); arrow(ax,(3.87,3.0),(3.87,2.8),c='#2B6CB0',ls='--',lw=1.0)
    ax.text(0.0,0.3,'solid: command path   orange: current feedback   blue dashed: rotor electrical angle',fontsize=5.4,color=K)
    save(fig,'m3_foc_flow')
def frames():
    fig,ax=_ax(3.4,3.1); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.5,2.6); ax.set_ylim(-0.4,2.5)
    th=np.radians(35); L=2.3
    def ln(x,y,c,lw,ls='-'): ax.annotate('',xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0))
    ln(L,0,K,1.1); ln(0,L,K,1.1); ax.text(L+0.04,-0.12,'α',fontsize=8,color=K); ax.text(-0.14,L+0.02,'β',fontsize=8,color=K)
    ln(L*np.cos(th),L*np.sin(th),G,1.4); ln(-L*np.sin(th)*0.9,L*np.cos(th)*0.9,G,1.4)
    ax.text(L*np.cos(th)+0.02,L*np.sin(th)+0.03,'d',fontsize=8,color=G,fontweight='bold'); ax.text(-L*np.sin(th)*0.9-0.2,L*np.cos(th)*0.9+0.03,'q',fontsize=8,color=G,fontweight='bold')
    ph=np.radians(75); Ix,Iy=1.9*np.cos(ph),1.9*np.sin(ph); ln(Ix,Iy,O,1.8); ax.text(Ix+0.04,Iy+0.04,'I',fontsize=8,color='#B35C00',fontweight='bold')
    t=np.linspace(0,th,30); ax.plot(0.9*np.cos(t),0.9*np.sin(t),color=K,lw=0.8); ax.text(0.95,0.22,'θ$_e$',fontsize=7,color=K)
    ax.text(0.0,-0.28,'α–β: stationary frame; d–q: rotates with the rotor',fontsize=5.6,color=K)
    save(fig,'m3_frames')
def loss_freq():
    fig,ax=_ax(5.3,1.9); f=[2,4,6,8,10]; p=[14,28,42,56,70]
    b=ax.bar([str(x)+' kHz' for x in f],p,color=[G]*5,width=0.55)
    for r,v in zip(b,p): ax.text(r.get_x()+r.get_width()/2,v+1.5,'%d W'%v,ha='center',fontsize=6.2,color=K)
    ax.set_ylabel('switching loss',fontsize=6); ax.set_yticks([]); ax.set_ylim(0,84); ax.tick_params(labelsize=6)
    for s in ('top','right','left'): ax.spines[s].set_visible(False)
    ax.text(0.0,76,'illustrative: constant switching energy 7 mJ per cycle',fontsize=5.8,color='#555',transform=ax.transData)
    fig.tight_layout(pad=0.4); save(fig,'m3_loss_freq')
def loss_breakdown():
    fig,ax=_ax(5.3,1.8); n=['Semiconductor conduction','Semiconductor switching','DC-link capacitor','Other','Gate drive']; v=[900,650,45,70,35]
    order=[0,1,3,2,4]; n=[n[i] for i in order]; v=[v[i] for i in order]
    ax.barh(n[::-1],v[::-1],color=[G,G,'#2B6CB0','#2B6CB0','#2B6CB0'][::-1],height=0.6)
    for i,val in enumerate(v[::-1]): ax.text(val+15,i,'%d W'%val,va='center',fontsize=6.2,color=K)
    ax.set_xlim(0,1150); ax.set_xticks([]); ax.tick_params(labelsize=6.2)
    for s in ('top','right','bottom'): ax.spines[s].set_visible(False)
    ax.text(1140,0.2,'total ≈ 1.7 kW',ha='right',fontsize=6.4,fontweight='bold',color=G,va='bottom')
    fig.tight_layout(pad=0.4); save(fig,'m3_loss_breakdown')
def miller():
    fig,ax=_ax(5.3,2.3); ax.axis('off'); ax.set_xlim(-0.4,10); ax.set_ylim(-0.6,6.6)
    x=[0,1,2.0,2.2,5.0,5.2,7.2,10]
    vg=[0,0,0,0,0,0,0,0]
    # gate voltage: rise to threshold, plateau, final rise
    gx=[0,1,2,5.2,6.4,9]; gy=[0.2,0.2,2.3,2.7,4.9,4.9]
    ax.plot([0,1,2,3.9,5.1,6.4,9.5],[0.1,0.1,2.3,2.6,2.7,4.7,4.7],color=G,lw=1.6)
    ax.plot([0,2.6,4.4,5.4,9.5],[0.1,0.1,1.9,2.1,2.1],color=O,lw=1.2,alpha=0)
    ax.plot([0,2.2,3.2,4.9,9.5],[0.1,0.1,3.0,3.0,3.0],alpha=0)
    # collector current (rises after threshold), collector-emitter voltage (falls during plateau)
    ax.plot([0,2.3,4.4,9.5],[0.2,0.2,1.7,1.7],color=O,lw=1.2,alpha=0)
    ax.plot([0,2.0,3.4,3.7,9.5],[0.2,0.2,1.2,1.2,1.2],alpha=0)
    ax.add_patch(Rectangle((2.4,-0.4),2.7,5.9,color='#FDE9CC',alpha=0.55,lw=0))
    ax.text(3.75,5.2,'Miller plateau',fontsize=6.4,fontweight='bold',color='#B35C00',ha='center')
    ax.text(9.6,4.85,'gate voltage rises\nto its final ON level',fontsize=5.6,color=G,ha='right',va='bottom')
    ax.text(0.1,0.35,'gate charging',fontsize=5.6,color=G,va='bottom')
    ax.text(3.75,2.0,'V$_{CE}$ (or V$_{DS}$) falls;\nswitching loss occurs',fontsize=5.6,color=K,ha='center',va='top')
    ax.annotate('',xy=(10,-0.3),xytext=(0,-0.3),arrowprops=dict(arrowstyle='-|>',color=K,lw=0.8)); ax.text(9.9,-0.55,'time',fontsize=5.8,ha='right',color=K)
    ax.text(-0.4,3.2,'V$_{GE}$\nor V$_{GS}$',fontsize=6,ha='right',va='center',color=G,fontweight='bold')
    ax.text(0.0,6.35,'Simplified gate voltage during an IGBT or MOSFET turn-on (qualitative)',fontsize=6.4,fontweight='bold',color=G)
    save(fig,'m3_miller')
def gate_path():
    fig,ax=new(5.3,1.9); f=5.9
    names=['Motor-control\nMCU (PWM)','Isolation and\ndriver interface','Driver output\nstage','Power\nsemiconductor','Motor phase\noutput']
    w=0.9;gap=0.2;x=0.0
    for i,n in enumerate(names):
        box(ax,x,0.85,w,0.8,n,fs=f,bold=(i==2),fc=('#FFF4E5' if i==2 else LG),ec=(O if i==2 else G))
        if i<4: arrow(ax,(x+w,1.25),(x+w+gap,1.25))
        x+=w+gap
    box(ax,1.55,0.05,2.3,0.45,'Isolated gate-driver supply (ON / OFF levels)',fs=5.5,fc='#EAF2FB',ec='#2B6CB0'); arrow(ax,(2.7,0.5),(2.7,0.85),c='#2B6CB0')
    ax.plot([1.6,1.6],[1.65,1.9],color=O,lw=1.0,ls='--'); ax.plot([1.6,0.45],[1.9,1.9],color=O,lw=1.0,ls='--'); arrow(ax,(0.45,1.9),(0.45,1.65),c=O,ls='--',lw=1.0)
    ax.text(1.0,1.95,'fault status and driver-ready signals',fontsize=5.4,color='#B35C00',va='bottom',ha='center')
    save(fig,'m3_gate_path')
if __name__=='__main__':
    duty(); spwm(); three_phase(); foc_flow(); frames(); loss_freq(); loss_breakdown(); miller(); gate_path()
