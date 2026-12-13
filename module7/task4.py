"""Module 7 Task 4: lessons 7.10-7.12 (Book 2 lessons 9.10-9.12, PDF pages 758-791)."""
from common import *
import common as C
from common import _canvas,_save

C.LABELS.update({'Electronic hardware','Environmental','Electrical supply','Software','Hardware compatibility','Software compatibility',
    'Security and authorization','Vehicle configuration','Accelerator pedal position','Temperature sensor','Pressure sensor',
    'Passive inductive sensor','Active wheel speed sensor','Before diagnosing','During testing','After repair'})

B=load(758,791,'t4')

def terms(L,names):
    """'Term' paragraph followed by its definition -> one bold-labelled bullet."""
    out=[];i=0
    while i<len(L):
        x=L[i]
        if x.get('text','') in names and x['t']!='table':
            out.append(raw(Paragraph('<b>%s:</b> %s'%(esc(x['text']),esc(L[i+1]['text'])),S['bul'],bulletText='•'))); i+=2
        else: out.append(x); i+=1
    return out

def base(n,nxt):
    L=lesson(B,n,nxt)
    for x in L:
        t=x.get('text','')
        if t=='Master Technician safety and diagnostic checklist': x['text']='Safety and diagnostic checklist'
        if x['t']=='table':
            seen=[]
            for r in x['rows']:
                if r not in seen: seen.append(r)
            x['rows']=seen
    L=[x for x in L if not x.get('text','').startswith('These headings follow')]
    return tidy(L)

def safety(L,head,title):
    """Heading + following paragraph(s) up to the next list or heading -> one safety box."""
    a=find(L,head); b=a+1
    while L[b]['t']=='para': b+=1
    return L[:a]+[NOTE('%s: %s'%(title,' '.join(x['text'] for x in L[a+1:b])))]+L[b:]

def fig_three_wire():
    fig,ax=_canvas(1.55)
    box(ax,3,12,30,76,'',fill='white'); ax.text(18,80,'ECU',ha='center',fontsize=7.4,fontweight='bold',color=G)
    box(ax,67,12,30,76,'Sensor\nelement',fs=7.4,bold=True)
    for y,a,c in [(66,'Reference supply\n(often 5 V)',O),(44,'Signal output','#1A6FB0'),(22,'Ground / return','k')]:
        ax.text(31,y,a.split('\n')[0],ha='right',va='center',fontsize=6.4)
        ax.plot([33,67],[y,y],color=c,lw=1.2)
    ax.text(50,70,'5 V is common, not universal',ha='center',fontsize=6.3)
    arrow(ax,(58,44),(42,44),color='#1A6FB0')
    return _save(fig,'threewire')

def fig_dependency():
    fig,ax=_canvas(1.8)
    box(ax,1,39,25,22,'Front-left wheel\nspeed sensor signal\n(fault)',fill='#FFF4E5',edge=O,fs=6.8,bold=True)
    box(ax,35,39,22,22,'ABS control\nmodule',bold=True)
    arrow(ax,(26,50),(35,50))
    for y,t in [(72,'ESC: wheel speed\ninformation implausible'),(39,'EPS: vehicle speed\ninformation unavailable'),(6,'VCU: regenerative\nbraking limitation')]:
        box(ax,68,y,31,22,t,fs=6.8); arrow(ax,(57,50),(68,y+11))
    return _save(fig,'dependency')

# ---------------- 7.10 ----------------
def lesson710():
    L=base('9.10','9.11')
    L=terms(L,{'Checksum','Cryptographic hash','Digital signature'})
    L=safety(L,'High-voltage safety','High-voltage safety')
    a=find(L,'Safety: Do not probe'); L[a]=NOTE(L[a]['text'])
    wf=chain('ecuflow',[('Internal fault DTC stored','Evidence of a detected condition, not proof of failure'),('Verify external supply and ground','Measure under load'),('Check wiring, connectors and network',None),
        ('Check software and programming history','Version, applicability, integrity, configuration'),('Follow the OEM internal fault test',None),('Recover, reconfigure, repair or replace','Only as the evidence and OEM procedure direct')],3.0)
    a=find(L,'2. Replacement decision matrix'); L=L[:a]+[FIGURE(wf,'Checks before condemning a control module.')]+L[a:]
    return h1('7.10','ECU Internal Fault DTCs')+render(L,'9.10','7.10')

# ---------------- 7.11 ----------------
def lesson711():
    L=base('9.11','9.12')
    L=terms(L,{'Commanded value','Actual value'})
    L=replace(L,'Simplified three-wire sensor circuit','4. Sensor reference',[FIGURE(fig_three_wire(),'Simplified three-wire sensor circuit. Conceptual only; confirm pins, supply and grounding with the OEM wiring diagram.')],keep_end=True)
    return h1('7.11','Sensor and Actuator DTCs')+render(L,'9.11','7.11')

# ---------------- 7.12 ----------------
def lesson712():
    L=base('9.12','9.13')
    L=safety(L,'Safety-critical system','Safety-critical system')
    a=find(L,'Examples of generic wheel-speed')
    L[a]=PA('The source gives C0035, C0040, C0045 and C0050 as examples of wheel-speed-related codes. C-codes of this kind are not defined identically by all manufacturers: verify the wheel assignment and definition for the vehicle.')
    a=find(L,'Some generic examples include B0100')
    L[a]=PA('The source mentions B0100-series and B0020-series codes as examples. Their meaning depends on the manufacturer and the DTC definition, so confirm it for the vehicle before acting.')
    for x in L:
        if x['t']=='table': x['rows']=[['0 A' if c=='0A' else c for c in r] for r in x['rows']]
    a=find(L,'Diagnostic sequence')
    L=L[:a]+[FIGURE(fig_dependency(),'How one wheel-speed fault can appear in several systems (integrated case). Each link must still be proven by testing.')]+L[a:]
    return h1('7.12','ABS, ESC, SRS, EPS and EPB DTCs')+render(L,'9.12','7.12')

def build_task4():
    return lesson710()+[PageBreak()]+lesson711()+[PageBreak()]+lesson712()
if __name__=='__main__':
    FIG[0]=14
    out=os.path.join(BUILD,'m7_task4.pdf'); write(build_task4(),out); print('figures',FIG[0])
