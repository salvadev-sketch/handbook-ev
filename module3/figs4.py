"""Task 4 schematics and plots, 'prepared for this handbook'. Book 1's source pages for these lessons carry no usable images
(the figure numbers in the text refer to pictures that are not in the file)."""
import numpy as np
from figs import *
import matplotlib.pyplot as plt
def chain(name,labels,colors=None,h=0.62,w=None,gap=0.30,fs=5.8,width=5.3,height=1.15,caption=None):
    fig,ax=new(width,height); n=len(labels); w=w or (width/ n - gap)*0.92
    x=0.0
    for i,l in enumerate(labels):
        box(ax,x,0.4,w,h,l,fs=fs,**({'fc':colors[i][0],'ec':colors[i][1]} if colors and colors[i] else {}))
        if i<n-1: arrow(ax,(x+w,0.4+h/2),(x+w+gap,0.4+h/2),c=O)
        x+=w+gap
    if caption: ax.text(x/2-gap/2,0.08,caption,fontsize=6,ha='center')
    save(fig,name)
def dcdc_chain():
    chain('m3_dcdc_stages',['HV input\n400 V','Switching\nbridge','HF\ntransformer','Rectifier','Output\nfilter','LV output\n14.2 V'],caption='Isolated converter: the controller reads the output and adjusts the PWM (feedback not drawn).',fs=5.4,gap=0.22)
def conv_curve():
    fig,ax=plt.subplots(figsize=(5.3,2.1))
    for s in ('top','right'): ax.spines[s].set_visible(False)
    d=np.linspace(0,0.9,200); ax.plot(d,d,color=G,lw=1.8,label='buck: V_out/V_in = D'); ax.plot(d,1/(1-d),color=O,lw=1.8,label='boost: V_out/V_in = 1/(1−D)')
    ax.plot([0.25],[0.25],'o',color=G,ms=4); ax.annotate('48 V, D = 0.25 → 12 V',(0.25,0.25),(0.3,0.9),fontsize=5.8)
    ax.plot([0.5],[2],'o',color=O,ms=4); ax.annotate('12 V, D = 0.5 → 24 V',(0.5,2),(0.08,3.2),fontsize=5.8)
    ax.set_ylim(0,6); ax.set_xlabel('duty cycle D',fontsize=6); ax.set_ylabel('V_out / V_in',fontsize=6); ax.tick_params(labelsize=6)
    ax.legend(fontsize=6,frameon=False,loc='upper left',bbox_to_anchor=(0.0,0.82)); save(fig,'m3_buck_boost')
def obc_chain():
    chain('m3_obc_stages',['AC inlet','EMI\nfilter','Rectifier','PFC\n(boost)','DC link','Isolated\nDC-DC','HV battery'],caption='Representative stages; designs combine, reorder or replace them.',fs=5.2,gap=0.17)
def ccdcv():
    fig,ax=plt.subplots(figsize=(5.3,2.0))
    for s in ('top','right'): ax.spines[s].set_visible(False)
    t=np.linspace(0,10,400); tc=6
    i=np.where(t<tc,1.0,np.exp(-(t-tc)/1.4)); v=np.where(t<tc,0.72+0.28*(t/tc)**0.7,1.0)
    ax.plot(t,i,color=O,lw=1.8,label='charging current'); ax.plot(t,v,color=G,lw=1.8,label='battery voltage')
    ax.axvline(tc,color='#999',ls=':',lw=0.8); ax.text(tc/2,0.38,'constant current (CC)',fontsize=6,ha='center'); ax.text(tc+2,0.55,'constant voltage (CV)',fontsize=6,ha='center')
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel('time (qualitative)',fontsize=6); ax.legend(fontsize=6,frameon=False,loc='lower left'); save(fig,'m3_ccdcv')
def ac_dc_paths():
    fig,ax=new(5.3,1.7)
    ax.text(0,1.38,'AC CHARGING',fontsize=6.4,color=G,fontweight='bold')
    for i,l in enumerate(['AC supply\n(EVSE)','Inlet','OBC\nAC to DC','HV\nbattery']):
        box(ax,i*1.35,0.9,0.95,0.42,l,fs=5.6)
        if i<3: arrow(ax,(i*1.35+0.95,1.11),((i+1)*1.35,1.11),c=O)
    ax.text(0,0.62,'DC FAST CHARGING',fontsize=6.4,color=G,fontweight='bold')
    for i,l in enumerate(['DC charger\n(AC to DC)','Inlet','DC path\n(contactors)','HV\nbattery']):
        box(ax,i*1.35,0.12,0.95,0.42,l,fs=5.6)
        if i<3: arrow(ax,(i*1.35+0.95,0.33),((i+1)*1.35,0.33),c=O)
    save(fig,'m3_ac_dc_paths')
def torque_chain():
    chain('m3_torque_chain',['Driver\nrequest','VCU torque\nrequest','Powertrain\nlimits','Motor controller\nacceptance','Inverter\nswitching','Motor\ntorque'],caption='Feedback returns to the controllers at every stage; the chain is traced from the left until it breaks.',fs=5.2,gap=0.2)
if __name__=='__main__':
    dcdc_chain(); conv_curve(); obc_chain(); ccdcv(); ac_dc_paths(); torque_chain()
