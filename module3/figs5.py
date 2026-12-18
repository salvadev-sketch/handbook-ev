"""Task 5 images. Book 1 stores its Module 3 pictures far from their text, at later PDF pages; the ones used are
extracted here from the source PDF. The rest are schematics prepared for this handbook."""
import os,subprocess,glob,numpy as np
from figs import *
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,Wedge,FancyArrowPatch
from PIL import Image
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf')
def big(prefix,first,last):
    subprocess.run(['pdfimages','-f',str(first),'-l',str(last),'-png',SRC,prefix],check=True)
    return [f for f in sorted(glob.glob(prefix+'-*.png')) if min(Image.open(f).size)>100 and Image.open(f).mode!='L']
def extract(tmp='/tmp/m3t5'):
    os.makedirs(tmp,exist_ok=True)
    a=big(tmp+'/a',1547,1575); b=big(tmp+'/b',1524,1536); c=big(tmp+'/c',1575,1589)
    pick={'m3_src_exploded':b[3],'m3_src_stator_rotor':b[2],'m3_src_hairpin':b[4],'m3_src_star_delta':a[4],'m3_src_cooling':a[5],
          'm3_src_pmsm_section':a[6],'m3_src_magnet_types':a[7],'m3_src_induction_parts':a[8],'m3_src_squirrel_cage':c[0]}
    for k,f in pick.items(): Image.open(f).convert("RGB").save(OUT+k+".png")
def _ax(h=2.1):
    fig,ax=plt.subplots(figsize=(5.3,h))
    for s in ('top','right'): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=6); return fig,ax
def torque_speed():
    fig,ax=_ax(2.2); n=np.linspace(50,12000,400); P=300*4000/9550
    T=np.where(n<=4000,300,P*9550/n); ax.plot(n,T,color=G,lw=2,label='torque (N·m)')
    ax2=ax.twinx(); ax2.plot(n,np.where(n<=4000,300*n/9550,P),color=O,lw=1.6,ls='--',label='power (kW)')
    for r,t in ((4000,300),(8000,150),(12000,100)): ax.plot(r,t,'o',color=G,ms=4); ax.annotate('%d N·m'%t,(r,t),(r+150,t+22),fontsize=6)
    ax.axvline(4000,color='#999',ls=':',lw=0.8); ax.text(1900,325,'constant torque',fontsize=6,ha='center'); ax.text(8200,235,'constant power\n(field weakening)',fontsize=6,ha='center')
    ax.set_ylim(0,380); ax2.set_ylim(0,190); ax2.tick_params(labelsize=6); ax2.spines['top'].set_visible(False)
    ax.set_xlabel('motor speed (rpm)',fontsize=6); ax.set_ylabel('torque (N·m)',fontsize=6); ax2.set_ylabel('power (kW), 125.65 kW at base speed',fontsize=6)
    ax.text(4100,20,'base speed 4,000 rpm',fontsize=6); save(fig,'m3_torque_speed')
def torque_slip():
    fig,ax=_ax(2.0); s=np.linspace(0.01,1,300); R2=0.2; X=1.0; T=(R2/s)/((R2/s)**2+X**2)*3.0
    ax.plot(s*100,T,color=G,lw=2); i=T.argmax(); ax.plot(s[i]*100,T[i],'o',color=O,ms=5)
    ax.annotate('breakdown torque',(s[i]*100,T[i]),(s[i]*100+12,T[i]-0.12),fontsize=6)
    ax.text(3,0.15,'low slip',fontsize=6); ax.text(65,0.55,'high slip',fontsize=6)
    ax.set_xlabel('slip (%)',fontsize=6); ax.set_ylabel('torque (qualitative)',fontsize=6); ax.set_yticks([]); save(fig,'m3_torque_slip')
def dq_vector():
    fig,ax=plt.subplots(figsize=(3.6,2.3)); ax.axis('off'); ax.set_xlim(-0.2,1.7); ax.set_ylim(-0.1,1.35)
    ax.annotate('',(1.55,0),(0,0),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.6)); ax.annotate('',(0,1.25),(0,0),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.6))
    ax.annotate('',(1.0,0.8),(0,0),arrowprops=dict(arrowstyle='-|>',color=O,lw=2))
    ax.plot([1.0,1.0],[0,0.8],ls=':',color='#888',lw=0.8); ax.plot([0,1.0],[0.8,0.8],ls=':',color='#888',lw=0.8)
    ax.text(1.56,-0.07,'d axis: flux (I_d)',fontsize=6.5,ha='right'); ax.text(0.03,1.26,'q axis: torque (I_q)',fontsize=6.5); ax.text(1.03,0.86,'current vector',fontsize=6.5,color=O)
    ax.text(1.0,-0.07,'I_d',fontsize=6.5,ha='center'); ax.text(-0.09,0.8,'I_q',fontsize=6.5); save(fig,'m3_dq_vector')
def srm():
    fig,ax=plt.subplots(figsize=(3.0,3.0)); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.45,1.45); ax.set_ylim(-1.5,1.45)
    ax.add_patch(Wedge((0,0),1.38,0,360,width=0.26,fc='#DDE6DF',ec=G,lw=1.2))
    for k in range(6):
        on=k in (0,3)
        ax.add_patch(Wedge((0,0),1.14,k*60-12,k*60+12,width=0.30,fc='#FBE3C8' if on else '#EAF2EC',ec=O if on else G,lw=1.4 if on else 1.0))
    for k in range(4):
        c=30+90*k
        ax.add_patch(Wedge((0,0),0.78,c-24,c+24,width=0.50,fc='#CFD8D2',ec=G,lw=1.0))
    ax.add_patch(Circle((0,0),0.30,fc='#CFD8D2',ec=G,lw=1.0)); ax.add_patch(Circle((0,0),0.10,fc='white',ec=G))
    ax.text(0,-1.45,'6 stator poles (phase A energised, orange), 4 rotor poles',fontsize=6,ha='center')
    save(fig,'m3_srm')
if __name__=='__main__':
    extract(); torque_speed(); torque_slip(); dq_vector(); srm()
