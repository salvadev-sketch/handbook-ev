"""Module 7 Task 2: lessons 7.4-7.6 (Book 2 lessons 9.4-9.6, PDF pages 707-735)."""
from common import *
from common import _canvas,_save

def fig_inverter():
    fig,ax=_canvas(2.35)
    ax.plot([10,70],[90,90],color=G,lw=1.4); ax.plot([10,70],[12,12],color=G,lw=1.4)
    ax.text(8,90,'DC +',ha='right',va='center',fontsize=7); ax.text(8,12,'DC −',ha='right',va='center',fontsize=7)
    ax.plot([16,16],[90,54],color='k',lw=1); ax.plot([16,16],[48,12],color='k',lw=1)
    ax.plot([12,20],[54,54],color='k',lw=2); ax.plot([12,20],[48,48],color='k',lw=2)
    ax.text(12,39,'DC-link\ncapacitor',ha='center',va='top',fontsize=6.4)
    mids={'U':62,'V':51,'W':40}
    for k,(ph,x) in enumerate(zip('UVW',[30,45,60])):
        box(ax,x-6,66,12,15,'Upper\nswitch',fs=6.2); box(ax,x-6,21,12,15,'Lower\nswitch',fs=6.2)
        ax.plot([x,x],[90,81],color='k',lw=1); ax.plot([x,x],[66,36],color='k',lw=1); ax.plot([x,x],[21,12],color='k',lw=1)
        y=mids[ph]; ax.plot([x,80],[y,y],color=O,lw=1.2); ax.plot(x,y,'o',color=O,ms=3)
        ax.text(77,y+1.5,ph,fontsize=7,fontweight='bold',color=G)
    box(ax,80,34,17,34,'Three-phase\ntraction\nmotor',fs=6.8,bold=True)
    ax.text(45,3,'Six switching devices in three phase legs; one leg per motor phase',ha='center',fontsize=6.6,color=G)
    return _save(fig,'inverter')
def fig_acdc():
    fig,ax=_canvas(1.5)
    for y,lab,a,b in [(58,'AC charging','EVSE\nsupplies AC','Onboard charger\nconverts AC to DC'),(12,'DC fast charging','External charger\nconverts AC to DC','Controlled DC supplied\nto the vehicle')]:
        ax.text(1,y+32,lab,fontsize=7.2,fontweight='bold',color=G)
        box(ax,2,y,26,27,a,fs=6.6); box(ax,37,y,30,27,b,fs=6.6); box(ax,76,y,22,27,'HV battery',fs=6.8,bold=True)
        arrow(ax,(28,y+13.5),(37,y+13.5)); arrow(ax,(67,y+13.5),(76,y+13.5))
    return _save(fig,'acdc')
def drop_row(L,first_cell,value=None):
    """Remove the second of two identical rows that the source repeats."""
    for x in L:
        if x['t']=='table':
            seen=set(); rows=[]
            for r in x['rows']:
                k=tuple(r)
                if r[0]==first_cell and k in seen: continue
                seen.add(k); rows.append(r)
            x['rows']=rows
    return L

B=load(707,735,'t2')

def lesson74():
    L=tidy(lesson(B,'9.4','9.5'))
    L=replace(L,'HV safety','DC-link capacitors can retain',[NOTE('HV safety: DC-link capacitors can retain dangerous voltage after battery isolation. Follow the OEM discharge waiting time and approved absence-of-voltage verification procedure before accessing the circuit. Never assume the capacitor is discharged because the vehicle is switched off.')])
    L=replace(L,'Simplified three-phase inverter topology','Conceptual topology only',[FIGURE(fig_inverter(),'Conceptual two-level, three-phase inverter. Actual connections, devices and sensing vary by OEM.')])
    a=find(L,'V_{'); b=find(L,'The actual implementation')
    L=L[:a]+[equation(['V_{sin}=A\\sin\\theta','V_{cos}=A\\cos\\theta'],['<i>V</i><sub>sin</sub>, <i>V</i><sub>cos</sub> = sine-channel and cosine-channel signals (idealised)','<i>A</i> = signal amplitude',
        '<i>θ</i> = rotor electrical or mechanical angle, according to the system’s signal convention'])]+L[b:]
    L=drop_row(L,'DC-link voltage')
    return h1('7.4','Inverter and Motor Diagnostic Codes')+render(L,'9.4','7.4')

def lesson75():
    L=tidy(lesson(B,'9.5','9.6'))
    a=find(L,'V_{'); b=find(L,'A 1.1 V difference')
    L=L[:a-1]+[PA('For a loaded circuit, using the simulated measurements above:'),
        worked('Worked example — voltage drop under load',['Source (converter output) voltage <i>V</i><sub>source</sub> = 13.8 V','Voltage at the low-voltage battery <i>V</i><sub>load</sub> = 12.7 V'],
        'voltage drop <i>V</i><sub>drop</sub> in volts.','V_{drop}=V_{source}-V_{load}',['V_{drop}=13.8-12.7=1.1\\ \\mathrm{V}'],'V_{drop}=1.1\\ \\mathrm{V}',
        'A 1.1 V difference in this illustrative test is a substantial diagnostic lead, to be judged against OEM limits and load conditions.')]+L[b+1:]
    L=replace(L,'AC charging inlet','Simplified functional architecture',[FIGURE(chain('obc',[('AC charging inlet',None),('Input protection and monitoring',None),('Rectifier and PFC stage','Topology varies by design'),('DC conversion stage',None),('HV battery charging',None)],2.0),
        'Simplified functional architecture of an onboard charger. Conversion and isolation arrangements differ between designs.')])
    a=find(L,'P=V'); b=find(L,'For distorted current')
    L=L[:a]+[equation(['\\boxed{P=V\\times I\\times PF}']),PA('For balanced three-phase AC:'),
        equation(['\\boxed{P=\\sqrt{3}\\times V_L\\times I_L\\times PF}'],['<i>P</i> = real input power in watts (W)','<i>V</i> = RMS supply voltage, single phase (V)','<i>I</i> = RMS supply current (A)',
        '<i>V</i><sub>L</sub> = RMS line-to-line voltage (V)','<i>I</i><sub>L</sub> = RMS line current (A)','<i>PF</i> = true power factor (no unit)']),
        PA('For distorted current waveforms, true power factor should not automatically be replaced with cos φ, the displacement power factor.')]+L[b+1:]
    a=find(L,'3. Worked example') if any(x.get('text','').startswith('3. Worked example') for x in L) else find(L,'3. Worked')
    b=find(L,'Actual battery charging power')
    L=L[:a]+[worked('Worked example — single-phase AC input power',['Voltage <i>V</i> = 230 V','Current <i>I</i> = 16 A','Power factor <i>PF</i> = 0.98'],'real AC input power <i>P</i>.',
        'P=V\\times I\\times PF',['P=230\\times 16\\times 0.98','P=3606\\ \\mathrm{W}'],'P\\approx 3.61\\ \\mathrm{kW}','This is the approximate real AC input power, not the battery charging power.')]+L[b:]
    return h1('7.5','DC-DC Converter and OBC Diagnostic Codes')+render(L,'9.5','7.5')

def lesson76():
    L=tidy(lesson(B,'9.6','9.7'))
    a=find(L,'P_{'); b=find(L,'This is an illustrative calculation')
    L=L[:a]+[equation(['\\boxed{P_{loss}=I^2R}'],['<i>P</i><sub>loss</sub> = electrical power converted to heat at the contact (W)','<i>I</i> = current (A)','<i>R</i> = contact resistance (Ω)']),
        worked('Worked example — heat at a high-resistance contact',['Contact resistance <i>R</i> = 0.02 Ω','Current <i>I</i> = 32 A'],'heating power <i>P</i><sub>loss</sub>.',
        'P_{loss}=I^2R',['P_{loss}=32^2\\times 0.02','P_{loss}=1024\\times 0.02=20.48\\ \\mathrm{W}'],'P_{loss}=20.48\\ \\mathrm{W}',
        'This is an illustrative calculation. Actual contact resistance and acceptable temperatures must be judged against manufacturer specifications.')]+L[b+1:]
    L=replace(L,'EVSE / Charging station','Simplified functional relationship',[FIGURE(chain('chg',[('EVSE / charging station',None),('Charging inlet and communication',None),('Vehicle charging control',None),('BMS','Battery limits and permission'),('OBC / HV control','Power conversion and switching')],2.05),
        'Simplified charging-control relationship. The control architecture varies by vehicle and charging standard.')])
    a=find(L,'AC charging',find(L,'3. AC versus DC') if any(x.get('text','').startswith('3. AC versus') for x in L) else 0)
    b=find(L,'The vehicle must support the connector')
    L=L[:a]+[FIGURE(fig_acdc(),'Where AC-to-DC conversion takes place in AC and DC fast charging.')]+L[a:b]+L[b:]
    for x in L:
        if x.get('text') in('AC charging','DC fast charging'): x['t']='h3'
    L=drop_row(L,'EVSE protection')
    return h1('7.6','EV Charging Diagnostic Codes')+render(L,'9.6','7.6')

def build_task2():
    return lesson74()+[PageBreak()]+lesson75()+[PageBreak()]+lesson76()
if __name__=='__main__':
    FIG[0]=5
    out=os.path.join(BUILD,'m7_task2.pdf'); write(build_task2(),out); print('figures',FIG[0])
