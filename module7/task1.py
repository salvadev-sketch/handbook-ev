"""Module 7 Task 1: lessons 7.1-7.3 (Book 2 lessons 9.1-9.3, PDF pages 684-707)."""
from common import *
from common import _canvas,_save

def fig_structure():
    fig,ax=_canvas(1.45)
    cells=[('P','System\ncategory'),('0','Code\norigin'),('3','Sub-\nsystem'),('0','Fault\nnumber'),('1','Fault\nnumber')]
    for i,(c,l) in enumerate(cells):
        x=6+i*18.4
        box(ax,x,52,14,42,c,fill=G if i==0 else LGm,fs=17,bold=True,color='white' if i==0 else G)
        arrow(ax,(x+7,52),(x+7,40))
        ax.text(x+7,28,l,ha='center',va='center',fontsize=7)
    ax.text(50,5,'Characters 3–5 together identify the subsystem and the specific fault',ha='center',fontsize=6.8,color=G)
    return _save(fig,'structure')
def fig_status():
    fig,ax=_canvas(3.3)
    box(ax,22,88,56,10,'Monitor runs\nsignal judged against programmed criteria',fs=7)
    box(ax,22,68,56,10,'Test failed\nPending: confirmation criteria not yet met',fs=7)
    box(ax,22,48,56,10,'Confirmed DTC\nstored; may request a warning indicator',fs=7,fill='#FFF4E5',edge=O)
    box(ax,22,28,56,10,'History / stored\nfault not currently detected',fs=7)
    box(ax,22,6,56,11,'Removed from memory\nonly as the ECU allows',fs=7)
    for a,b,t in [(88,78,'condition detected'),(68,58,'criteria met'),(48,38,'fault no longer detected'),(28,17,'')]:
        arrow(ax,(50,a),(50,b))
        if t: ax.text(53,(a+b)/2,t,fontsize=6.6,va='center')
    ax.text(53,22.5,'successful cycles, self-test,\napproved clear or calibration',fontsize=6.4,va='center')
    ax.text(50,1,'Confirmation, ageing and clearing rules differ between ECUs.',ha='center',fontsize=6.4,color=G)
    return _save(fig,'status')

B=load(684,707,'t1')

# ---------------- 7.1 ----------------
def lesson71():
    L=lesson(B,'9.1','9.2')
    L=replace(L,'Professional EV','Professional EV',[])
    L=replace(L,'This lesson develops','This lesson develops',[PA('This lesson covers how to decode, classify and interpret Diagnostic Trouble Codes (DTCs) from different vehicle control modules.')])
    L=replace(L,'Official lesson structure','9.1.1 DTC Structure',[],keep_end=True)
    L=replace(L,'P 0 3 0 1','Illustrative example: P0301',[FIGURE(fig_structure(),'Character positions of a five-character OBD-II DTC, using P0301.'),
        PA('Illustrative example: P0301 — cylinder 1 misfire detected. This code belongs to conventional combustion-engine diagnostics; it is not a traction-motor fault code.')],)
    a=find(L,'9.1.2 P, B'); b=find(L,'A. P-codes')
    L=L[:a+1]+[T(('Letter','System','Typical coverage'),
        ('P','Powertrain','Engine, transmission, hybrid and propulsion-related control systems'),
        ('B','Body','Body electronics, occupant protection, lighting, access and comfort systems'),
        ('C','Chassis','ABS, ESC, steering, braking and other chassis-control systems'),
        ('U','Network and communication','ECU communication, network data and control-module connectivity'),fr=[0.11,0.24,0.65])]+L[b:]
    # status information: source list -> tables, figure and Book 1 supplement
    L=replace(L,'The status information can indicate','A technician should examine the actual',[
        PA('The status information reports conditions such as those below. Not every ECU supports every status bit in the same way.'),
        T(('Bit','Status flag','Meaning'),
          ('0','testFailed','The most recent test for this DTC failed'),
          ('1','testFailedThisOperationCycle','The test failed during the current operation cycle'),
          ('2','pendingDTC','A fault has been detected but is not yet confirmed'),
          ('3','confirmedDTC','The fault meets the confirmation criteria'),
          ('4','testNotCompletedSinceLastClear','The test has not completed since the DTCs were cleared'),
          ('5','testFailedSinceLastClear','The test has failed at least once since the DTCs were cleared'),
          ('6','testNotCompletedThisOperationCycle','The test has not completed in the current operation cycle'),
          ('7','warningIndicatorRequested','The ECU requests the warning indicator'),fr=[0.08,0.43,0.49]),
        SRC('Bit numbers and flag names follow the ISO 14229-1 (UDS) status byte as published in open reference material; confirm against the standard and the OEM information. The source lesson names the conditions without bit numbers.'),
        PA('A technician should examine the actual DTC status information rather than relying only on the scanner’s short description.'),
        H3('Status terms shown by scan tools'),
        T(('DTC status','Meaning'),
          ('Current / active','The fault is presently detected according to the module’s criteria'),
          ('Pending','The fault has been detected but may not yet satisfy all confirmation requirements'),
          ('History / stored','The fault occurred previously but may not currently be present'),
          ('Permanent','A qualifying emissions-related OBD fault remains recorded until the applicable monitor verifies that the fault is no longer present'),
          ('Intermittent','The fault occurs under certain conditions and may not be present during inspection'),fr=[0.27,0.73]),
        PA('Permanent DTC handling is standardised for applicable emissions-related OBD faults. Do not assume that every EV battery controller uses permanent status in the same way.'),
        H3('How a DTC is set, stored and cleared'),
        PA('An ECU stores a DTC when it detects a monitored condition outside its programmed criteria. Figure 2 shows the usual progression. The labels used by scan tools are not identical across manufacturers.'),
        FIGURE(fig_status(),'Simplified DTC status progression.'),
        H3('Reading status in practice'),
        PA('Illustrative scan of a vehicle with a battery cooling warning:'),
        T(('Scanner entry','Status'),('Battery coolant pump performance fault','History'),('Battery overtemperature','Current'),('Coolant temperature sensor fault','No fault'),fr=[0.7,0.3]),
        PA('Investigate the current overtemperature condition, and review the history code to judge whether pump performance may have contributed. Record the original fault information before erasing any code.')])
    L=replace(L,'Technical reference','Technical reference',[H3('Key terms used in this lesson')])
    L=[b for b in L if not b.get('text','').startswith('Next official lesson')]
    return h1('7.1','DTC Structure and Classification')+render(L,'9.1','7.1')

# ---------------- 7.2 ----------------
def lesson72():
    L=lesson(B,'9.2','9.3')
    L=replace(L,'Professional EV','Professional EV',[])
    a=find(L,'Official lesson structure'); b=next(i for i,x in enumerate(L) if x['t']=='h2'); L=L[:a]+L[b:]
    path=chain('torque',[('Accelerator pedal sensors','Driver demand'),('VCU','Torque request and vehicle operating limits'),
        ('Inverter controller','Motor current and torque regulation'),('Traction motor','Produces mechanical torque')],1.95)
    L=replace(L,'Accelerator pedal sensors','Simplified architecture',[FIGURE(path,'Torque-control signal path (simplified; commands, limits and feedback may pass through additional controllers).')])
    ch=chain('causal',[('Primary battery condition','Example: battery discharge restriction'),('BMS reduces available power',None),('VCU reduces torque request',None),
        ('Inverter operates with reduced torque',None),('Driver experiences reduced acceleration',None)],2.05)
    L=replace(L,'Primary battery condition','Illustrative causal chain',[FIGURE(ch,'Illustrative causal chain from a battery restriction to the driver symptom; not a universal OEM control sequence.')])
    a=find(L,'P=T'); b=find(L,'This illustrates why torque')
    L=L[:a]+[equation(['\\boxed{P=T\\times\\omega}'],['<i>P</i> = mechanical power in watts (W)','<i>T</i> = torque in newton-metres (N·m)','<i>ω</i> = angular speed in radians per second (rad/s)']),
        PA('For rotational speed in revolutions per minute:'),
        equation(['\\boxed{P=\\frac{T\\times n}{9550}}'],['<i>P</i> = mechanical power in kilowatts (kW)','<i>T</i> = torque in newton-metres (N·m)','<i>n</i> = rotational speed in rpm','9550 = rounded unit-conversion constant (60 000 ÷ 2π ≈ 9549)']),
        worked('Worked example',['Torque <i>T</i> = 250 N·m','Speed <i>n</i> = 3 000 rpm'],'mechanical power <i>P</i> in kW.','P=\\frac{T\\times n}{9550}',
            ['P=\\frac{250\\times 3000}{9550}','P=\\frac{750000}{9550}=78.5'],'P\\approx 78.5\\ \\mathrm{kW}',
            'Torque and speed must both be considered when diagnosing propulsion performance.')]+L[b+1:]
    a=find(L,'Master Technician Reference'); b=find(L,'Key workshop principles')
    L=L[:a]+[H3('First diagnostic priority by DTC area'),T(('DTC area','First diagnostic priority'),('Engine DTC','Engine operating conditions and engine ECU data'),
        *[tuple(r) for x in L[a:b] if x['t']=='table' for r in x['rows'] if r[0] not in('DTC area','Engine DTC')],fr=[0.4,0.6])]+L[b:]
    L=[b for b in L if not b.get('text','').startswith('Next official lesson')]
    return h1('7.2','Powertrain Diagnostic Trouble Codes')+render(L,'9.2','7.2')

# ---------------- 7.3 ----------------
def lesson73():
    L=lesson(B,'9.3','9.4')
    L=replace(L,'Professional EV','Professional EV',[])
    L=replace(L,'Official lesson structure','9.3.1 Battery Voltage DTCs',[],keep_end=True)
    a=find(L,'The minimum voltage is'); b=find(L,'The 270 mV difference')
    L=L[:a]+[worked('Worked example — cell-group voltage spread',['Highest group voltage <i>V</i><sub>max</sub> = 3.69 V (group 3)','Lowest group voltage <i>V</i><sub>min</sub> = 3.42 V (group 4)'],
        'voltage spread Δ<i>V</i>.','\\Delta V=V_{max}-V_{min}',['\\Delta V=3.69-3.42=0.27\\ \\mathrm{V}','0.27\\ \\mathrm{V}\\times 1000=270\\ \\mathrm{mV}'],'\\Delta V=0.27\\ \\mathrm{V}=270\\ \\mathrm{mV}',
        'The 270 mV difference is a significant diagnostic lead, but its meaning depends on chemistry, temperature, SoC, load and OEM limits.')]+L[b+1:]
    a=find(L,'R_T=R_0'); b=find(L,'The BMS uses the sensor')
    L=L[:a]+[equation(['\\boxed{R_T=R_0\\,e^{B\\left(\\frac{1}{T}-\\frac{1}{T_0}\\right)}}'],['<i>R</i><sub>T</sub> = thermistor resistance at temperature <i>T</i> (Ω)',
        '<i>R</i><sub>0</sub> = reference resistance at temperature <i>T</i><sub>0</sub> (Ω)','<i>B</i> = thermistor material constant (K)','<i>T</i> = absolute temperature in kelvin (K)','<i>T</i><sub>0</sub> = reference temperature in kelvin (K)'])]+L[b:]
    L=replace(L,'Thermal safety','If there is abnormal heating',[NOTE('Thermal safety: if there is abnormal heating, smoke, unusual odour, venting or any other sign of battery damage, stop routine diagnostic work and follow the manufacturer’s emergency battery incident procedure. Do not continue to operate or charge the vehicle.')])
    wf=chain('batt',[('1. Complete vehicle scan','Retrieve BMS, VCU, inverter and gateway DTCs'),('2. Identify the primary battery fault','Voltage, temperature, communication or protection'),
        ('3. Analyse BMS live data','Cell voltages, temperatures, current and limits'),('4. Perform approved measurements','Check relevant electrical and communication circuits'),
        ('5. Confirm the root cause','Separate actual battery faults from sensing or control faults'),('6. Repair and verify','Follow OEM procedures and confirm safe operation')],2.85)
    L=replace(L,'1. Complete vehicle scan','Follow OEM procedures and confirm safe',[FIGURE(wf,'Integrated HV battery diagnostic workflow.')])
    a=find(L,'Master Technician Reference'); L[a]=H3('Diagnostic priority by section')
    for x in L[a:]:
        if x['t']=='table': x['rows'][0]=['Section','Main diagnostic priority']
    L=[b for b in L if not b.get('text','').startswith('Next official lesson')]
    return h1('7.3','HV Battery and BMS Diagnostic Codes')+render(L,'9.3','7.3')

def build_task1():
    return lesson71()+[PageBreak()]+lesson72()+[PageBreak()]+lesson73()
if __name__=='__main__':
    out=os.path.join(BUILD,'m7_task1.pdf'); write(build_task1(),out); print('figures',FIG[0])
