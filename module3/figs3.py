"""Task 3 schematics and plots, 'prepared for this handbook'. Book 1 has no images on the source pages of these lessons."""
import numpy as np
from figs import *
import matplotlib.pyplot as plt
def _plot(h=2.1):
    fig,ax=plt.subplots(figsize=(5.3,h))
    for s in ('top','right'): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=6); return fig,ax
def precharge():
    fig,ax=_plot(); t=np.linspace(0,1.25,300); v=400*(1-np.exp(-t/0.25))
    ax.plot(t,v,color=G,lw=1.8); ax.axhline(400,color='#999',ls=':',lw=0.8)
    for n in range(1,6):
        x=n*0.25; y=400*(1-np.exp(-n)); ax.plot(x,y,'o',color=O,ms=4)
        ax.annotate('%dτ: %.0f V'%(n,y),(x,y),(x,y-55),fontsize=5.8,ha='center')
    ax.set_xlim(0,1.34); ax.set_ylim(0,440); ax.set_xlabel('time (s)',fontsize=6); ax.set_ylabel('DC-link voltage (V)',fontsize=6)
    save(fig,'m3_precharge')
def ripple():
    fig,ax=_plot(1.9); t=np.linspace(0,4,800); tri=2*np.abs(2*(t%1)-1)-1
    ax.plot(t,399+1.5*tri,color=G,lw=1.3,label='smaller ripple'); ax.plot(t,399+3*tri,color=O,lw=1.3,label='larger ripple: 396 to 402 V, 6 V peak to peak')
    ax.set_xticks([]); ax.set_ylim(393,407); ax.set_ylabel('V',fontsize=6); ax.set_xlabel('time (qualitative)',fontsize=6)
    ax.legend(fontsize=5.8,frameon=False,loc='upper center',ncol=2); save(fig,'m3_ripple')
def discharge():
    fig,ax=_plot(); t=np.linspace(0,30,300)
    ax.plot(t,360*np.exp(-t/10),color=G,lw=1.6,label='expected, τ = 10 s'); ax.plot(t,360*np.exp(-t/60),color=O,lw=1.6,label='slow decay, τ = 60 s')
    ax.set_xlim(0,30); ax.set_ylim(0,400); ax.set_xlabel('time after key-off (s)',fontsize=6); ax.set_ylabel('reported bus voltage (V)',fontsize=6)
    ax.legend(fontsize=6,frameon=False); save(fig,'m3_discharge')
def thermal_chain():
    fig,ax=new(5.3,1.25)
    names=['Semiconductor\njunction','Package','Substrate','Cooling\nplate','Coolant']; res=['0.04','0.03','0.05','0.04']
    w=0.74; gap=0.39; x=0
    for i,n in enumerate(names):
        box(ax,x,0.45,w,0.6,n,fs=5.8)
        if i<4:
            arrow(ax,(x+w,0.75),(x+w+gap,0.75),c=O); ax.text(x+w+gap/2,0.82,res[i],fontsize=5.6,ha='center',va='bottom')
        x+=w+gap
    ax.text(2.65,0.12,'heat flow, thermal resistances in °C/W (total 0.16, illustrative)',fontsize=6,ha='center')
    save(fig,'m3_thermal_chain')
def ntc():
    fig,ax=new(5.3,1.3)
    box(ax,0.0,0.45,0.95,0.55,'Reference\n5 V',fs=6); box(ax,1.3,0.45,1.0,0.55,'Pull-up\nresistor 10 kΩ',fs=6)
    box(ax,2.65,0.45,1.0,0.55,'Signal node\nto ECU ADC',fs=6,fc='#EAF2FB',ec='#2B6CB0'); box(ax,4.0,0.45,0.8,0.55,'NTC\n5 kΩ',fs=6)
    for a,b in ((0.95,1.3),(2.3,2.65),(3.65,4.0)): arrow(ax,(a,0.72),(b,0.72),style='-')
    arrow(ax,(4.8,0.72),(5.15,0.72),style='-'); ax.plot([5.15,5.15],[0.72,0.45],color=G,lw=1.2)
    for k,w in enumerate((0.16,0.11,0.05)): ax.plot([5.15-w,5.15+w],[0.45-0.07*k]*2,color=G,lw=1.2)
    save(fig,'m3_ntc')
def imbalance():
    fig,ax=_plot(2.0); t=np.linspace(0,720,1000)
    for ph,sh,c,a in (('U',0,O,1.0),('V',120,'#2B6CB0',1.0),('W',240,G,0.55)):
        ax.plot(t,a*np.sin(np.radians(t-sh)),color=c,lw=1.3,label=ph+(' (reduced)' if ph=='W' else ''))
    ax.set_yticks([0]); ax.set_xticks([0,360,720]); ax.set_xlabel('electrical angle (degrees)',fontsize=6); ax.set_ylim(-1.15,1.6)
    ax.legend(fontsize=6,frameon=False,ncol=3,loc='upper right'); save(fig,'m3_imbalance')
if __name__=='__main__':
    precharge(); ripple(); discharge(); thermal_chain(); ntc(); imbalance()
