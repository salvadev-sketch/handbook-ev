import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams['font.family']='DejaVu Sans'
G='#0F4D2E';O='#F28C1B'
def cell(ax,x,y,vert=False,label=None,lab_off=(0,0.5)):
    # battery symbol: long thin plate (+) and short thick plate (-)
    if not vert:
        ax.plot([x-0.12,x-0.12],[y-0.30,y+0.30],color='k',lw=1.6)   # +
        ax.plot([x+0.12,x+0.12],[y-0.16,y+0.16],color='k',lw=3.4)   # -
        ax.text(x-0.12,y+0.40,'+',ha='center',fontsize=8,color=O,fontweight='bold')
        ax.text(x+0.12,y+0.40,'−',ha='center',fontsize=9,color=G,fontweight='bold')
        if label: ax.text(x,y-0.62,label,ha='center',va='top',fontsize=8)
    else:
        ax.plot([x-0.30,x+0.30],[y+0.12,y+0.12],color='k',lw=1.6)
        ax.plot([x-0.16,x+0.16],[y-0.12,y-0.12],color='k',lw=3.4)
        if label: ax.text(x+lab_off[0]+0.45,y,label,ha='left',va='center',fontsize=8)
def series():
    fig,ax=plt.subplots(figsize=(6.2,1.9));ax.axis('off');ax.set_xlim(-0.6,9.6);ax.set_ylim(-1.7,1.0)
    xs=[1,3,5,7]
    ax.plot([-0.2,xs[0]-0.12],[0,0],'k',lw=1.2)
    for i,x in enumerate(xs):
        cell(ax,x,0,label='Cell %d\n3.7 V'%(i+1))
        if i<3: ax.plot([x+0.12,xs[i+1]-0.12],[0,0],'k',lw=1.2)
    ax.plot([xs[-1]+0.12,8.6],[0,0],'k',lw=1.2)
    ax.annotate('',xy=(8.6,-1.35),xytext=(-0.2,-1.35),arrowprops=dict(arrowstyle='<->',color=G,lw=1.2))
    ax.text(4.2,-1.62,'Total nominal voltage = 4 × 3.7 V = 14.8 V',ha='center',fontsize=8.5,color=G,fontweight='bold')
    return fig
def parallel():
    fig,ax=plt.subplots(figsize=(6.2,2.9));ax.axis('off');ax.set_xlim(-0.2,8);ax.set_ylim(-4.3,0.9)
    ys=[0,-1.0,-2.0,-3.0]
    ax.plot([1,1],[0.5,-3.5],'k',lw=1.2);ax.plot([5,5],[0.5,-3.5],'k',lw=1.2)
    for i,y in enumerate(ys):
        ax.plot([1,3-0.0],[y,y],'k',lw=1.2);ax.plot([3,5],[y,y],'k',lw=1.2)
        ax.plot([2.88,2.88],[y-0.30,y+0.30],color='k',lw=1.6)
        ax.plot([3.12,3.12],[y-0.16,y+0.16],color='k',lw=3.4)
        ax.text(5.5,y,'Cell %d: 3.7 V, 50 Ah'%(i+1),va='center',fontsize=8)
    ax.text(1,0.75,'+ rail',ha='center',color=O,fontsize=8,fontweight='bold');ax.text(5,0.75,'− rail',ha='center',color=G,fontsize=8,fontweight='bold')
    ax.text(3,-4.15,'Group: 3.7 V, 4 × 50 Ah = 200 Ah',ha='center',fontsize=8.5,color=G,fontweight='bold')
    return fig
def seriespar():
    fig,ax=plt.subplots(figsize=(6.4,3.3));ax.axis('off');ax.set_xlim(-0.6,10.2);ax.set_ylim(-3.9,1.3)
    cx=[1.4,3.8,6.2,8.6];bx=[-0.55,0,0.55]
    for k,x in enumerate(cx):
        ax.plot([x-0.8,x+0.8],[0.5,0.5],'k',lw=1.3);ax.plot([x-0.8,x+0.8],[-2.3,-2.3],'k',lw=1.3)
        for d in bx:
            xx=x+d*1.2
            ax.plot([xx,xx],[0.5,-0.55],'k',lw=1.0);ax.plot([xx,xx],[-0.85,-2.3],'k',lw=1.0)
            ax.plot([xx-0.22,xx+0.22],[-0.55,-0.55],color='k',lw=1.6);ax.plot([xx-0.12,xx+0.12],[-0.85,-0.85],color='k',lw=3.4)
        ax.text(x,0.85,'Group %d'%(k+1),ha='center',fontsize=7.5)
    for k in range(3):
        ax.plot([cx[k]+0.8,cx[k+1]-0.8],[-2.3,0.5],'k',lw=1.2)
    ax.plot([cx[0]-0.8,cx[0]-1.1],[0.5,0.5],'k',lw=1.2);ax.text(cx[0]-1.25,0.62,'+',color=O,fontsize=11,fontweight='bold',ha='right')
    ax.plot([cx[3]+0.8,cx[3]+1.1],[-2.3,-2.3],'k',lw=1.2);ax.text(cx[3]+1.2,-2.55,'−',color=G,fontsize=12,fontweight='bold')
    ax.text(5.0,-3.2,'4s3p: 4 series groups × 3 parallel cells (3.7 V, 50 Ah each)',ha='center',fontsize=8)
    ax.text(5.0,-3.7,'Pack: 14.8 V, 150 Ah, 12 cells',ha='center',fontsize=8.5,color=G,fontweight='bold')
    return fig
for n,f in (('series',series),('parallel',parallel),('seriespar',seriespar)):
    fg=f();fg.savefig('/home/claude/build/diag_%s.png'%n,dpi=300,bbox_inches='tight',facecolor='white');plt.close(fg)
print('ok')
