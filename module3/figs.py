"""Schematics 'prepared for this handbook' for Module 3, Task 1.
No source image in Book 1 for these lessons is relevant (all unrelated: ECU bench, battery curves, BMS board),
so each diagram is drawn from the lesson text only. No numeric values are shown."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, Circle, FancyArrowPatch
import os
OUT=os.environ.get('M3_IMG','/home/claude/src/img3/')
G='#0F4D2E'; O='#F28C1B'; LG='#E8F1EB'; K='#222222'
plt.rcParams['font.family']='DejaVu Sans'

def box(ax,x,y,w,h,txt,fc=LG,ec=G,fs=7.5,bold=False,lw=1.1):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.08',fc=fc,ec=ec,lw=lw))
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',fontsize=fs,color=K,fontweight='bold' if bold else 'normal',linespacing=1.25)
def arrow(ax,p,q,c=G,ls='-',lw=1.3,style='-|>'):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle=style,mutation_scale=9,color=c,lw=lw,linestyle=ls,shrinkA=0,shrinkB=0))
def new(w,h):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(-0.08,w+0.08); ax.set_ylim(-0.08,h+0.08); ax.axis('off'); return fig,ax
def save(fig,name):
    fig.savefig(OUT+name+'.png',dpi=220,bbox_inches='tight',facecolor='white'); plt.close(fig)

FS=6.4
def hv_systems():
    fig,ax=new(5.3,3.3)
    box(ax,0.0,1.35,0.95,0.8,'HV traction\nbattery (DC)',fs=FS,bold=True)
    box(ax,1.2,1.35,1.0,0.8,'Main contactors,\nprecharge, fuses',fs=FS)
    box(ax,2.45,1.35,1.0,0.8,'HV distribution\n(PDU)',fs=FS)
    arrow(ax,(0.95,1.75),(1.2,1.75)); arrow(ax,(2.2,1.75),(2.45,1.75))
    ys=[2.4,1.5,0.6]; txt=['Traction inverter\nDC → 3-phase AC\n(to the motor)','DC-DC converter\nHV DC → LV DC','HV auxiliaries\n(heater, compressor)']
    for y,tx,b in zip(ys,txt,[True,True,False]):
        box(ax,3.9,y,1.4,0.75,tx,fs=FS,bold=b)
        arrow(ax,(3.45,1.75),(3.9,y+0.37),lw=1.0)
    box(ax,2.45,0.1,1.0,0.75,'Onboard\ncharger\nAC → DC',fs=FS,bold=True)
    box(ax,0.55,0.1,1.45,0.75,'AC charging inlet\n(external supply)',fs=FS)
    arrow(ax,(2.0,0.47),(2.45,0.47)); arrow(ax,(2.95,0.85),(2.95,1.35),c=O)
    ax.text(3.03,1.1,'charging\ncurrent',fontsize=5.6,color='#B35C00',va='center')
    save(fig,'m3_hv_systems')

def power_path():
    fig,ax=new(5.3,1.45)
    names=['HV battery\nDC supply','Contactors\nand DC link','Traction\ninverter','Traction\nmotor','Gearbox and\ndifferential']
    w=0.86; gap=0.275; x=0.0
    for i,n in enumerate(names):
        box(ax,x,0.6,w,0.7,n,fs=FS,bold=(i==2),fc=('#FFF4E5' if i==2 else LG),ec=(O if i==2 else G))
        if i<4:
            arrow(ax,(x+w,1.07),(x+w+gap,1.07),c=G); arrow(ax,(x+w+gap,0.83),(x+w,0.83),c=O,ls='--')
        x+=w+gap
    ax.plot([0.0,0.4],[0.22,0.22],color=G,lw=1.3); ax.text(0.47,0.22,'acceleration',fontsize=FS,va='center',color=G)
    ax.plot([1.7,2.1],[0.22,0.22],color=O,lw=1.3,ls='--'); ax.text(2.17,0.22,'regenerative braking',fontsize=FS,va='center',color='#B35C00')
    save(fig,'m3_power_path')

def inverter_blocks():
    fig,ax=new(5.3,3.0)
    xs=[0.0,1.1,2.2,3.3,4.4]; w=0.88
    labs=['DC input\nDC+ / DC−','DC-link\ncapacitor','Power module\n(6 switches)','AC output\nU / V / W','Traction\nmotor']
    for i,(x,l) in enumerate(zip(xs,labs)):
        box(ax,x,1.15,w,0.8,l,fs=FS,bold=(i==2),fc=('#FFF4E5' if i==2 else LG),ec=(O if i==2 else G))
        if i<4: arrow(ax,(x+w,1.55),(xs[i+1],1.55))
    box(ax,0.15,2.2,1.45,0.5,'Control electronics',fs=FS)
    box(ax,2.0,2.2,1.3,0.5,'Gate drivers',fs=FS)
    arrow(ax,(1.6,2.45),(2.0,2.45)); arrow(ax,(2.64,2.2),(2.64,1.95))
    box(ax,3.55,2.2,1.75,0.5,'Current, voltage and\ntemperature sensors',fs=5.9)
    arrow(ax,(4.84,2.2),(4.84,1.95),c=O)
    ax.plot([5.0,5.0],[2.7,2.88],color=O,lw=1.0,ls='--'); ax.plot([5.0,0.9],[2.88,2.88],color=O,lw=1.0,ls='--'); arrow(ax,(0.9,2.88),(0.9,2.7),c=O,ls='--',lw=1.0)
    ax.text(2.9,2.92,'feedback',fontsize=5.6,color='#B35C00',ha='center',va='bottom')
    box(ax,1.55,0.1,2.2,0.5,'Cooling plate / coolant channels',fs=FS,fc='#EAF2FB',ec='#2B6CB0')
    arrow(ax,(2.64,0.6),(2.64,1.15),c='#2B6CB0',ls='--')
    save(fig,'m3_inverter_blocks')

def igbt_mosfet():
    fig,ax=new(5.0,2.3); ax.set_xlim(0,5.0); ax.set_ylim(-0.2,2.3)
    def sym(cx,labels,mos):
        if not mos:
            ax.plot([cx,cx],[0.45,1.65],color=K,lw=1.4); ax.plot([cx-0.22,cx-0.22],[0.52,1.58],color=K,lw=1.4)
            ax.plot([cx,cx+0.4],[1.55,1.55],color=K,lw=1.2); ax.plot([cx+0.4,cx+0.4],[1.55,2.0],color=K,lw=1.2)
            ax.plot([cx,cx+0.4],[0.55,0.55],color=K,lw=1.2); ax.plot([cx+0.4,cx+0.4],[0.55,0.1],color=K,lw=1.2)
            ax.add_patch(Polygon([[cx+0.3,0.55],[cx+0.14,0.62],[cx+0.14,0.48]],closed=True,fc=K,ec=K))
        else:
            for a,b in [(1.35,1.65),(0.88,1.18),(0.45,0.73)]: ax.plot([cx,cx],[a,b],color=K,lw=1.4)
            ax.plot([cx-0.22,cx-0.22],[0.45,1.65],color=K,lw=1.4)
            ax.plot([cx,cx+0.4],[1.5,1.5],color=K,lw=1.2); ax.plot([cx+0.4,cx+0.4],[1.5,2.0],color=K,lw=1.2)
            ax.plot([cx,cx+0.4],[0.55,0.55],color=K,lw=1.2); ax.plot([cx+0.4,cx+0.4],[0.55,0.1],color=K,lw=1.2)
            ax.plot([cx,cx+0.4],[1.03,1.03],color=K,lw=1.2); ax.plot([cx+0.4,cx+0.4],[1.03,0.55],color=K,lw=1.2)
            ax.add_patch(Polygon([[cx+0.02,1.03],[cx+0.16,1.1],[cx+0.16,0.96]],closed=True,fc=K,ec=K))
        ax.plot([cx-0.22,cx-0.62],[1.05,1.05],color=K,lw=1.2)
        ax.text(cx-0.7,1.05,'G',fontsize=8,fontweight='bold',ha='right',va='center',color=G)
        ax.text(cx+0.52,1.9,labels[0],fontsize=8,fontweight='bold',va='center',color=G)
        ax.text(cx+0.52,0.2,labels[1],fontsize=8,fontweight='bold',va='center',color=G)
    sym(1.25,('C','E'),False); sym(3.85,('D','S'),True)
    ax.text(1.25,2.2,'IGBT (N-channel)',fontsize=7,ha='center',fontweight='bold',color=G)
    ax.text(3.85,2.2,'Power MOSFET (N-channel)',fontsize=7,ha='center',fontweight='bold',color=G)
    ax.text(1.25,-0.12,'collector (C), emitter (E)',fontsize=6,ha='center',color=K)
    ax.text(3.85,-0.12,'drain (D), source (S)',fontsize=6,ha='center',color=K)
    save(fig,'m3_igbt_mosfet')

def sw(ax,x,ytop,ybot,label):
    """switch box between ytop and ybot at x, with antiparallel diode to its right."""
    ym=(ytop+ybot)/2; h=0.42
    ax.plot([x,x],[ytop,ym+h/2],color=K,lw=1.3); ax.plot([x,x],[ym-h/2,ybot],color=K,lw=1.3)
    ax.add_patch(Rectangle((x-0.18,ym-h/2),0.36,h,fc='white',ec=G,lw=1.4))
    ax.text(x,ym,label,ha='center',va='center',fontsize=6.6,fontweight='bold',color=G)
    dx=x+0.45
    ax.plot([x,dx],[ytop,ytop],color=K,lw=1.1); ax.plot([x,dx],[ybot,ybot],color=K,lw=1.1)
    # diode: anode at bottom (phase side or negative), cathode at top ; triangle apex up
    dy0=ym-0.14; dy1=ym+0.14
    ax.plot([dx,dx],[ybot,dy0],color=K,lw=1.1); ax.plot([dx,dx],[dy1+0.0,ytop],color=K,lw=1.1)
    ax.add_patch(Polygon([[dx-0.1,dy0],[dx+0.1,dy0],[dx,dy1]],closed=True,fc=K,ec=K))
    ax.plot([dx-0.14,dx+0.14],[dy1,dy1],color=K,lw=1.6)

def bridge():
    import math
    fig,ax=new(5.3,3.25)
    top,bot=2.95,0.4; ymid=(top+bot)/2
    ax.plot([0.55,3.85],[top,top],color=O,lw=1.8); ax.plot([0.55,3.85],[bot,bot],color='#2B6CB0',lw=1.8)
    ax.text(0.45,top,'DC+',ha='right',va='center',fontsize=7,fontweight='bold',color=O)
    ax.text(0.45,bot,'DC−',ha='right',va='center',fontsize=7,fontweight='bold',color='#2B6CB0')
    cx=0.8
    ax.plot([cx,cx],[top,ymid+0.06],color=K,lw=1.1); ax.plot([cx,cx],[bot,ymid-0.06],color=K,lw=1.1)
    ax.plot([cx-0.16,cx+0.16],[ymid+0.06,ymid+0.06],color=K,lw=1.8); ax.plot([cx-0.16,cx+0.16],[ymid-0.06,ymid-0.06],color=K,lw=1.8)
    ax.add_patch(Circle((cx,top),0.04,fc=K,ec=K)); ax.add_patch(Circle((cx,bot),0.04,fc=K,ec=K))
    ax.text(cx-0.12,ymid-0.42,'DC-link\ncapacitor',fontsize=5.8,va='center',ha='right',color=K)
    gap=0.75; mx,mr=4.95,0.3
    legs=[('U',1.4,'S1','S4',ymid+0.24),('V',2.35,'S3','S6',ymid),('W',3.3,'S5','S2',ymid-0.24)]
    for ph,x,up,lo,yo in legs:
        sw(ax,x,top,ymid+gap/2,up); sw(ax,x,ymid-gap/2,bot,lo)
        ax.plot([x,x],[ymid-gap/2,ymid+gap/2],color=K,lw=1.2)
        ax.add_patch(Circle((x,top),0.04,fc=K,ec=K)); ax.add_patch(Circle((x,bot),0.04,fc=K,ec=K))
        ax.add_patch(Circle((x,yo),0.045,fc=K,ec=K))
        xe=mx-math.sqrt(mr**2-(yo-ymid)**2)
        ax.plot([x,xe],[yo,yo],color=K,lw=1.1)
        ax.text(4.2,yo+0.04,ph,fontsize=7,fontweight='bold',va='bottom',color=G)
    ax.add_patch(Circle((mx,ymid),mr,fc=LG,ec=G,lw=1.3,zorder=3)); ax.text(mx,ymid,'M',fontsize=9,fontweight='bold',ha='center',va='center',color=G,zorder=4)
    ax.text(mx,ymid-0.4,'3-phase\nmotor',fontsize=5.8,ha='center',va='top',color=K)
    save(fig,'m3_bridge')

def dead_time():
    fig,ax=plt.subplots(figsize=(5.3,2.1)); ax.axis('off'); ax.set_xlim(-2.0,10); ax.set_ylim(-0.5,5.0)
    def trace(y0,segs,label,c):
        xs=[0];ys=[y0]
        for a,b in segs: xs+=[a,a,b,b]; ys+=[y0,y0+1.2,y0+1.2,y0]
        xs.append(10);ys.append(y0)
        ax.plot(xs,ys,color=c,lw=1.5,solid_joinstyle='miter')
        ax.plot([0,10],[y0,y0],color='#bbb',lw=0.5,zorder=0)
        ax.text(-0.2,y0+0.6,label,ha='right',va='center',fontsize=6.4,fontweight='bold',color=c)
    trace(3.0,[(0.8,4.2),(8.6,9.6)],'Upper switch\ncommand',G)
    trace(1.1,[(4.8,8.0)],'Lower switch\ncommand','#2B6CB0')
    for a,b in [(4.2,4.8),(8.0,8.6)]:
        ax.add_patch(Rectangle((a,0.8),b-a,3.6,color=O,alpha=0.25,lw=0))
        ax.text((a+b)/2,4.6,'dead time',fontsize=6,ha='center',color='#B35C00',fontweight='bold')
        ax.text((a+b)/2,2.6,'both\nOFF',fontsize=5.6,ha='center',va='center',color='#B35C00')
    ax.annotate('',xy=(10,0.1),xytext=(0,0.1),arrowprops=dict(arrowstyle='-|>',color=K,lw=0.8))
    ax.text(9.9,-0.3,'time (not to scale)',fontsize=5.8,ha='right',color=K)
    save(fig,'m3_dead_time')

def heat_path():
    fig,ax=new(5.3,1.0)
    names=['Chip\njunction','Package and\nsubstrate','Thermal\ninterface,\nbaseplate','Coolant\nchannel','Heat\nexchanger']
    x=0.0; w=0.92; gap=0.175
    for i,n in enumerate(names):
        box(ax,x,0.12,w,0.76,n,fs=FS,bold=(i==0),fc=('#FFF4E5' if i==0 else LG),ec=(O if i==0 else G))
        if i<4: arrow(ax,(x+w,0.5),(x+w+gap,0.5),c=O)
        x+=w+gap
    save(fig,'m3_heat_path')

if __name__=='__main__':
    hv_systems(); power_path(); inverter_blocks(); igbt_mosfet(); bridge(); dead_time(); heat_path()
