"""Module 7 Task 5: lessons 7.13-7.15 (Book 2 lessons 9.13-9.15, PDF pages 791-823)."""
from common import *
import common as C
from common import _canvas,_save
from task4 import terms

C.LABELS.update({'Optical problems','Electrical problems','Physical installation problems','Software and configuration','Equipment and setup',
    'Vehicle condition','Sensor condition','Software and communication','Diagnostic findings','Root-cause diagnosis','Correct repair approach'})

B=load(791,823,'t5')

def base(n,nxt):
    L=lesson(B,n,nxt)
    for x in L:
        if x['t']!='table': x['text']=re.sub(r'^Master [Tt]echnician principle','Key principle',x['text'])
    return tidy(L)
def cut(L,start,end,new):
    """Replace from the block starting `start` through the first later block starting `end`."""
    a=find(L,start); b=find(L,end,a)
    return L[:a]+new+L[b+1:]

def fig_alignment():
    fig,ax=_canvas(1.55)
    box(ax,2,38,14,22,'Sensor',bold=True)
    ax.plot([16,86],[49,49],color=G,lw=1,ls='--'); ax.plot([16,86],[49,82],color=O,lw=1.4)
    ax.plot([86,86],[49,82],color='k',lw=1); ax.text(88,65,'x  (lateral\noffset)',fontsize=6.8,va='center')
    ax.text(52,40,'d  (distance along the intended axis)',ha='center',fontsize=6.8)
    ax.text(40,54,'θ',fontsize=8,color=O); ax.text(60,73,'actual sensing direction',fontsize=6.6,color=O,ha='right')
    ax.text(70,30,'intended direction (dashed)',fontsize=6.4,color=G,ha='center')
    return _save(fig,'alignment')
def fig_bms():
    fig,ax=_canvas(1.75)
    box(ax,2,39,28,22,'BMS stops sending\nvalid battery data',fill='#FFF4E5',edge=O,bold=True,fs=6.8)
    for y,t in [(77,'VCU: missing BMS data,\npropulsion restricted'),(39,'Inverter: torque commands\nrestricted or missing'),(1,'Charging controller:\ncharging may be prevented')]:
        box(ax,58,y,40,22,t,fs=6.8); arrow(ax,(30,50),(58,y+11))
    return _save(fig,'bmsdep')

# ---------------- 7.13 ----------------
def lesson713():
    L=base('9.13','9.14')
    a=find(L,'R='); b=find(L,'= round-trip',a)
    L=L[:a]+[equation(['\\boxed{R=\\frac{c\\,\\Delta t}{2}}'],['<i>R</i> = target distance (m)','<i>c</i> = speed of light (m/s)','Δ<i>t</i> = round-trip signal travel time (s)'])]+L[b+1:]
    L=cut(L,'x=d','= angular deviation',[equation(['\\boxed{x=d\\,\\tan\\theta}'],['<i>x</i> = lateral displacement (m)','<i>d</i> = distance from the sensor (m)','<i>θ</i> = angular deviation (degrees)']),
        FIGURE(fig_alignment(),'Effect of an angular alignment error (not to scale).')])
    L=cut(L,'Illustrative calculation','This is a geometric illustration',[worked('Worked example — lateral offset from a small angular error',['Angular deviation <i>θ</i> = 1°','Distance to the object <i>d</i> = 50 m'],
        'lateral displacement <i>x</i>.','x=d\\,\\tan\\theta',['x=50\\times\\tan 1^{\\circ}=50\\times 0.01746'],'x\\approx 0.873\\ \\mathrm{m}',
        'A small angular error can therefore produce a substantial lateral displacement at long range. This is a geometric illustration, not an OEM calibration tolerance.')])
    return h1('7.13','ADAS and Calibration DTCs')+render(L,'9.13','7.13')

# ---------------- 7.14 ----------------
def lesson714():
    L=base('9.14','9.15')
    a=find(L,'HV contactor control'); L[a-1]['text']=L[a-1]['text']+' '+L[a]['text']; del L[a]
    a=find(L,'V_{'); b=find(L,'= effective internal resistance',a)
    L=L[:a]+[equation(['\\boxed{V_{load}=V_{OC}-I\\,R}'],['<i>V</i><sub>load</sub> = voltage under load (V)','<i>V</i><sub>OC</sub> = open-circuit voltage approximation (V)','<i>I</i> = current (A)','<i>R</i> = effective internal resistance (Ω)'])]+L[b+1:]
    L=cut(L,'For example, using illustrative','This simplified model',[worked('Worked example — voltage sag under load',['Open-circuit voltage <i>V</i><sub>OC</sub> = 400 V','Current <i>I</i> = 200 A','Effective resistance <i>R</i> = 0.05 Ω'],
        'voltage under load <i>V</i><sub>load</sub>.','V_{load}=V_{OC}-I\\,R',['V_{load}=400-(200\\times 0.05)=400-10'],'V_{load}=390\\ \\mathrm{V}',
        'Illustrative values. High current and resistance can produce a lower measured voltage; actual battery behaviour is more complex and includes dynamic electrochemical effects.')])
    a=find(L,'P=T'); L[a]=equation(['\\boxed{P=T\\,\\omega}'],['<i>P</i> = mechanical power (W)','<i>T</i> = torque (N·m)','<i>ω</i> = angular velocity (rad/s)'])
    b=find(L,'P=\\',a+1); del L[a+1:find(L,'Using rotational speed',a)]
    b=find(L,'P=\\',a+1); L[b]=equation(['\\boxed{P=\\frac{2\\pi\\,n\\,T}{60}}'],['<i>n</i> = rotational speed (rpm); <i>P</i> and <i>T</i> as above'])
    a=find(L,'Safety: Never open'); L[a]=NOTE(L[a]['text'])
    return h1('7.14','Freeze-Frame and Environmental Data Analysis')+render(L,'9.14','7.14')

# ---------------- 7.15 ----------------
def lesson715():
    L=base('9.15','9.16')
    L=terms(L,{'Fault timing','System dependency','Voltage and power','Communication','Freeze-frame records'})
    a=find(L,'A simplified relationship is'); b=find(L,'The actual voltage drop depends',a)
    L=L[:a]+[equation(['\\boxed{V_{drop}=I\\,R}'],['<i>V</i><sub>drop</sub> = voltage lost across the connection (V)','<i>I</i> = current (A)','<i>R</i> = effective connection resistance (Ω)']),
        worked('Worked example — poor connector contact',['Effective resistance <i>R</i> = 0.08 Ω','Current <i>I</i> = 10 A'],'voltage drop <i>V</i><sub>drop</sub>.','V_{drop}=I\\,R',
        ['V_{drop}=10\\times 0.08'],'V_{drop}=0.8\\ \\mathrm{V}','The connection loses 0.8 V under this illustrative load. The actual voltage drop depends on current and connection resistance.')]+L[b+1:]
    a=find(L,'2. Understanding fault status') if any(x.get('text','').startswith('2. Understanding fault status') for x in L) else find(L,'Understanding fault status')
    b=find(L,'Permanent DTC behaviour',a)
    L=L[:a+1]+[PA('The meanings of current, pending, stored (history) and permanent status are set out under “Status terms shown by scan tools” in 7.1.4. A confirmed DTC is one the ECU has confirmed and stored. These labels are not identical across manufacturers.')]+L[b+1:]
    L=terms(L,{x['text'] for x in L if x.get('text','').startswith('Mistake ')})
    a=find(L,'Possible consequences'); b=find(L,'One initiating communication problem',a)
    L=L[:b+1]+[FIGURE(fig_bms(),'One source fault, several dependent symptoms (general example; actual dependencies vary by architecture).')]+L[b+1:]
    wf=chain('rcflow',[('Preserve diagnostic evidence','Full scan, DTC status, freeze-frame and event history'),('Group related DTCs','Common supplies, grounds, networks and source ECUs'),
        ('Identify the likely initiating fault','Chronology, operating conditions and dependencies'),('Test the highest-priority cause','Electrical, mechanical, communication or software checks'),
        ('Confirm the root cause','Measurements or other evidence of the defect'),('Repair the confirmed defect','OEM repair and programming procedures'),('Verify the complete vehicle','Rescan; dependent faults must not return')],3.4)
    a=find(L,'Multiple-DTC diagnostic workflow'); b=next(i for i in range(a,len(L)) if 'Integrated workshop case' in L[i].get('text',''))
    L=L[:a]+[FIGURE(wf,'Multiple-DTC diagnostic workflow.')]+L[b:]
    return h1('7.15','Multiple and Intermittent DTC Analysis')+render(L,'9.15','7.15')

def build_task5():
    return lesson713()+[PageBreak()]+lesson714()+[PageBreak()]+lesson715()
if __name__=='__main__':
    FIG[0]=17
    out=os.path.join(BUILD,'m7_task5.pdf'); write(build_task5(),out); print('figures',FIG[0])
