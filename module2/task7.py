import sys,json,re
sys.path.insert(0,'.')
import task6 as T6
from task6 import *
# Task 7: lessons 2.24 (battery DTC and live-data diagnosis) and 2.25 (battery fault analysis and workshop cases).
# Source: Book 1 pp.679-707 (b1_612_708.json). The source has no title page for 2.24: the title below is composed from its content.
BL7=list(T6.BL6)

# --- Rebuild the two formula reference lists. In the source they are scrambled (fractions and subscripts torn apart in a table). The formulas
# are all recoverable from the scrambled text; each is written out as a proper display equation with its variables defined.
def _eqs(pg,items):
    return [dict(t='ftable',rows=[['Diagnostic purpose','Formula']]+[[l,t] for l,t in items],pg=pg)]
EQ7={}
F14=[('Cell-group voltage difference',r'\Delta V = V_{max} - V_{min}'),('Approximate effective resistance',r'R = \frac{\Delta V}{\Delta I}'),('Electrical power',r'P = V\,I'),('Resistive heat',r'P_{loss} = I^{2} R'),('Loaded voltage approximation',r'V_{loaded} = \mathrm{OCV} - I\,R'),('Temperature difference',r'\Delta T = T_{max} - T_{min}')]
F13=[('Cell-group voltage deviation',r'\Delta V = V_{max} - V_{min}'),('Effective resistance estimate',r'R = \frac{\Delta V}{\Delta I}'),('Loaded voltage approximation',r'V_{loaded} = \mathrm{OCV} - I\,R'),('Electrical power',r'P = V\,I'),('Resistive heating',r'P_{loss} = I^{2} R'),('Capacity-based SoH',r'\mathrm{SoH} = \frac{Q_{measured}}{Q_{reference}} \times 100'),('Temperature difference',r'\Delta T = T_{max} - T_{min}'),('Battery energy estimate',r'E \approx V_{nom} \times \mathrm{Ah}'),('Precharge time constant',r'\tau = R\,C'),('Parallel resistance',r'\frac{1}{R_{total}} = \frac{1}{R_{1}} + \frac{1}{R_{2}} + \cdots')]
SYM14={'t':'para','text':'Symbols: V is voltage (V); ΔV and ΔI are a voltage difference (V) and a current difference (A); R is resistance (Ω); I is current (A); P is power (W); OCV is the open-circuit voltage (V); T is temperature (°C). Subscripts max and min mean the highest and lowest value among the cell groups or sensors.'}
SYM13={'t':'para','text':'Symbols: as in the list above, plus Q = capacity (Ah); SoH = state of health (%); Vnom = nominal pack voltage (V); Ah = rated capacity (Ah), so E is in watt-hours; τ = time constant (s); R and C = resistance (Ω) and capacitance (F); R1 and R2 are resistances in parallel (Ω).'}
_a=next(i for i,x in enumerate(BL7) if x.get('text','').startswith('14. Essential diagnostic formulas')); _b=next(i for i,x in enumerate(BL7) if i>_a and x.get('text','').startswith('These formulas are useful for interpreting'))
BL7[_a+1:_b]=_eqs(692,F14)+[dict(SYM14,pg=692)]
_a=next(i for i,x in enumerate(BL7) if x.get('text','').startswith('The following formulas are particularly useful')); _b=next(i for i,x in enumerate(BL7) if i>_a and x.get('text','').startswith('These equations are simplified engineering tools'))
BL7[_a+1:_b]=_eqs(705,F13)+[dict(SYM13,pg=705)]

# --- Other source defects (tables torn into pieces, numbers split from their steps, example code shown as a heading)
def _ix(pred,start=0): return next(i for i in range(start,len(BL7)) if pred(BL7[i]))
def _tx(x): return x.get('text','').strip() if 'text' in x else ''
def _tbl(rows,pg): return dict(t='table',rows=rows,pg=pg,top=0)
def _p(t,pg): return dict(t='para',text=t,pg=pg,top=0)
def _b(t,pg): return dict(t='bullet',text=t,pg=pg,top=0)
def _h3(t,pg): return dict(t='h3',text=t,pg=pg)
def _span(a_pred,b_pred,new):
    a=_ix(a_pred); b=_ix(b_pred,a+1); BL7[a:b]=new
# example DTC box
_span(lambda x:x['t']=='h3' and _tx(x)=='Example of a battery DTC',lambda x:x['t']=='h3' and _tx(x)=='Important interpretation:',
 [_h3('Example of a battery DTC',680),_p('Illustrative diagnostic report (simulated): code P0A80, description "Replace Hybrid/EV Battery Pack".',680)])
_span(lambda x:x['t']=='h1' and _tx(x)=='P0A80' and x['pg']==681,lambda x:x['t']=='para' and _tx(x).startswith('A typical DTC') or _tx(x)=='x' or x['t']=='h2' or (x['t']=='bullet' and _tx(x).startswith('DTC number')) or (x['t']=='para' and _tx(x).startswith('Not all battery-related')),
 [_p('Example code: P0A80',681),_tbl([['Code part','Meaning'],['P','Powertrain category'],['0','Generic OBD code range'],['A80','Specific fault identification']],681)]) if False else None
_k=_ix(lambda x:x['t']=='h1' and _tx(x)=='P0A80' and x['pg']==681)
assert BL7[_k+1]['t']=='table'
BL7[_k:_k+2]=[_p('Example code: P0A80',681),_tbl([['Code part','Meaning'],['P','Powertrain category'],['0','Generic OBD code range'],['A80','Specific fault identification']],681)]
# DTC status table
_span(lambda x:x['t']=='table' and x['rows'][0][0]=='DTC status',lambda x:x['t']=='para' and _tx(x).startswith('Permanent DTC handling'),
 [_tbl([['DTC status','Meaning'],['Current/Active',"The fault is presently detected according to the module's criteria"],['Pending','The fault has been detected but may not yet satisfy all confirmation requirements'],['History/Stored','The fault occurred previously but may not currently be present'],['Permanent','A qualifying emissions-related OBD fault remains recorded until the applicable monitor verifies that the fault is no longer present'],['Intermittent','The fault occurs under certain conditions and may not be present during inspection']],681)])
# common mistakes
_span(lambda x:x['t']=='table' and x['rows'][0][0]=='Diagnostic mistake',lambda x:x['t']=='h1' and _tx(x).startswith('12. Simulated workshop diagnostic case'),
 [_tbl([['Diagnostic mistake','Why it is incorrect'],['Replacing a battery after one DTC','A DTC identifies a detected condition, not necessarily the failed component'],['Clearing codes before recording them','Destroys useful diagnostic information'],['Ignoring freeze-frame data','Loses the operating conditions associated with the fault'],['Comparing cell voltages under different loads','Produces misleading conclusions'],['Ignoring temperature','Battery behaviour changes with temperature'],['Assuming commanded pump speed proves flow','Electrical command does not prove hydraulic performance'],['Assuming open contactors mean safe HV isolation','Other HV sections and capacitors may remain energised'],['Ignoring communication faults','Invalid or missing data may produce secondary battery faults'],['Using generic test limits','OEM specifications vary'],['Replacing a CMU without testing its circuits','The actual defect may be in wiring, connectors or supply voltage']],690)])
# architecture table
_span(lambda x:x['t']=='table' and x['rows'][0][0]=='System',lambda x:x['t']=='h3' and _tx(x)=='Diagnostic principle',
 [_tbl([['System','Main responsibility','Typical faults'],['Battery cells','Store and release electrochemical energy','Capacity loss, internal resistance growth'],['Cell interconnections','Connect cells electrically','Loose connections, weld defects'],['Battery monitoring','Measure cell voltages and temperatures','Sensor and monitoring faults'],['BMS','Monitor, calculate and protect battery operation','Control, estimation and internal faults'],['HV junction box','Distribute and switch HV power','Contactor and fuse faults'],['Precharge circuit','Charge DC-link capacitors safely','Resistor or relay failure'],['HVIL','Monitor designated HV connector access points','Open interlock circuit'],['Isolation monitoring','Monitor HV insulation to chassis','Leakage and insulation faults'],['Thermal management','Control battery temperature','Pump, valve, heater or chiller faults'],['Battery enclosure','Protect battery components','Mechanical damage, water intrusion']],694)])
# consolidated reference table
_span(lambda x:x['t']=='table' and x['rows'][0][0]=='Customer symptom',lambda x:x['t']=='h1' and _tx(x).startswith('13. Battery diagnostic calculations'),
 [_tbl([['Customer symptom','Possible fault category','First diagnostic direction'],['Reduced acceleration','Cell-group performance','Voltage response under load'],['SoC drops while parked','Standby consumption or estimation','Current history and sleep status'],['Slow fast charging','Thermal performance','Battery temperatures and coolant operation'],['Vehicle will not enter READY','Precharge or contactor','DC-link voltage and switching status'],['Isolation warning','Insulation fault','OEM isolation diagnostic procedure'],['Temperature reads -40°C','Sensor circuit','Sensor plausibility and wiring'],['Contactor fails to close','HV switching','Command, feedback and control circuit'],['Battery communication warning','Network fault','CMU communication and power supply']],705)])
# report example: the source ran the items of each list together on one line
_rep={'1. Vehicle information':['Make and model','Model year','Vehicle identification','Battery configuration'],'2. Customer complaint':['Exact reported symptom','Conditions under which it occurs','Warning messages'],'3. Initial safety inspection':['Collision or underbody damage','Signs of overheating','Coolant leakage','HV connector condition'],'4. Diagnostic results':['All relevant DTCs','DTC status','Freeze-frame information','Battery live data'],'5. Testing and analysis':['Test procedure','Equipment used','Measurement conditions','Results compared with OEM specifications'],'6. Root cause':['Confirmed defect','Supporting evidence','Other causes ruled out'],'7. Repair and verification':['Repair performed','Components replaced','Post-repair DTC scan','Functional verification']}
for _h,_items in _rep.items():
    _k=_ix(lambda x:x['t']=='h3' and _tx(x)==_h); assert BL7[_k+1]['t']=='bullet'
    BL7[_k+1:_k+2]=[_b(t,BL7[_k]['pg']) for t in _items]
# numbered workflows: the source puts each number, title and description in three separate bullets
def _steps(start_pred,end_pred):
    a=_ix(start_pred)+1; b=_ix(end_pred,a); seg=BL7[a:b]; out=[]; k=0
    while k<len(seg):
        x=seg[k]; t=_tx(x); m=re.fullmatch(r'(\d{1,2})',t); m2=re.match(r'^(\d{1,2}) (.+)$',t) if x['t']=='para' else None
        if m: n,title,desc=m.group(1),_tx(seg[k+1]),_tx(seg[k+2]); k+=3
        elif m2: n,title,desc=m2.group(1),m2.group(2),_tx(seg[k+1]); k+=2
        else: out.append(x); k+=1; continue
        out.append(_p('%s. %s — %s'%(n,title,desc),x['pg']))
    BL7[a:b]=out
_steps(lambda x:x['t']=='h2' and _tx(x)=='Battery DTC diagnostic workflow',lambda x:x['t']=='h1' and _tx(x).startswith('10. Using an oscilloscope'))
_steps(lambda x:x['t']=='h2' and _tx(x)=='Master battery diagnostic workflow',lambda x:x['t']=='para' and _tx(x).startswith('This methodology prevents'))
def i7(pred,start=0): return next(i for i in range(start,len(BL7)) if pred(BL7[i]))
a24=i7(lambda x:x.get('text','').startswith('When the BMS detects an abnormal condition'))
h25=i7(st('Lesson 2.25 —'),a24)
end24=i7(lambda x:x.get('text','').startswith('Module 2 — High-Voltage Battery Systems'),a24)   # page-header leak before 2.25
done=i7(st('17. Module 2 completion'),h25)
# the last paragraph of 2.24 says "This is the final lesson in Module 2": wrong for 2.24, dropped
raw24=[x for x in BL7[a24:end24] if not x.get('text','').startswith('This is the final lesson in Module 2')]
raw25=[dict(x,text=x['text'].replace('This is the final lesson of Module 2. It brings together','This lesson brings together')) if x.get('text','').startswith('This is the final lesson of Module 2.') else x for x in BL7[h25:done]]
S224=cut(clean2(norm3(raw24)));S225=cut(clean2(norm3(raw25)))
Q7=T6.Q6.copy(); Q7.update(EQ7)
def E7(k,v): Q7[k]=v
E7('ΔV = V − V ¦ max min ¦ ΔV = 3.72 − 3.48 ¦ ΔV = 0.24 V',['\\Delta V=V_{max}-V_{min}','\\Delta V=3.72-3.48','\\boxed{\\Delta V=0.24\\ \\mathrm{V}}'])
E7('V = OCV − IR ¦ loaded',['V_{loaded}=\\mathrm{OCV}-I\\,R'])
E7('P = V × I',['P=V\\times I'])
E7('P = 360 × 200 ¦ P = 72 kW',['P=360\\times200','\\boxed{P=72\\ \\mathrm{kW}}'])
E7('P = 360 × 120 ¦ P = 43.2 kW',['P=360\\times120','\\boxed{P=43.2\\ \\mathrm{kW}}'])
E7('ΔV = 3.61 − 2.92 ¦ ΔV = 0.69 V',['\\Delta V=3.61-2.92','\\boxed{\\Delta V=0.69\\ \\mathrm{V}}'])
E7('ΔV = V − V ¦ max min ¦ ΔV = 3.76 − 3.49 ¦ ΔV = 0.27 V',['\\Delta V=V_{max}-V_{min}','\\Delta V=3.76-3.49','\\boxed{\\Delta V=0.27\\ \\mathrm{V}}'])
E7('(8) / (ΔQ = × 100) / (100) ¦ ΔQ = 8 Ah',['\\Delta Q=\\frac{8}{100}\\times100\\ \\mathrm{Ah}','\\boxed{\\Delta Q=8\\ \\mathrm{Ah}}'])
E7('ΔT = 44 − 30 ¦ ∘ ¦ ΔT = 14 C',['\\Delta T=44-30','\\boxed{\\Delta T=14\\,^{\\circ}\\mathrm{C}}'])
E7('(42) / (Voltage ratio = × 100) / (398) ¦ 10.55%',['\\mathrm{Voltage\\ ratio}=\\frac{42}{398}\\times100','\\boxed{10.55\\%}'])
def build_task7():
    F=[]
    h1=lambda n,t:(lambda h:[h,Spacer(1,3)])(Paragraph(esc('%s  %s'%(n,t)),S['h1']))
    for n,t,bl in [('2.24','Battery Diagnostic Trouble Codes and Live-Data Diagnosis',S224),('2.25','Battery Fault Analysis and Workshop Cases',S225)]:
        F+=h1(n,t);F+=b1flows(bl,n,Q7,{},patches=[],textfix=T6.TF6,autospill=True);F.append(PageBreak())
    return F
if __name__=='__main__':
    stz=build_task7();Doc('/home/claude/build/m2_task7.pdf').build(stz);print('figs',C.FIGN[0])
