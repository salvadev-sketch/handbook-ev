import sys,re,json
sys.path.insert(0,'.')
from assemble import *
import b1compose as C
from b1compose import fig,select,b1flows,callout
import b1blocks
from reportlab.platypus.tableofcontents import TableOfContents
# ---------- Book 2 lessons
LES={};cur=None
for b in B:
    if b['t']=='h1':
        m=re.match(r'^(3\.\d+)\s*[—-]\s*(.+)',b['text']);cur=m.group(1);LES[cur]=[];LES[cur+'_t']=re.sub(r' \(Revised\)','',m.group(2))
    elif cur: LES[cur].append(b)
DROP=re.compile(r'^(Official lesson structure|This lesson follows the official five topics|Module 3 progress|Next official lesson|This lesson (covers|follows) (the )?five official topics|This lesson covers five official topics|The five official topics are|This next lesson develops|Lesson 3\.\d+ completed|- 3\.\d+\.\d)')
PROG=re.compile(r'(completed|You have now|Next official|next official|This next lesson|^- ?3\.|^\(3\.|^3\.\d+ completed)')
def clean_lesson(bl):
    out=[];skipb=False;prog=False
    for b in bl:
        if 'Module 3 progress' in b.get('text','') and b['t'] in('h3','para'): prog=True;continue
        if prog:
            if b['t']=='bullet' or (b['t']=='para' and PROG.search(b['text'])): continue
            prog=False
        if b['t'] in('para','h3') and DROP.match(b['text']): skipb=True;continue
        if skipb and b['t']=='bullet': continue
        skipb=False
        out.append(b)
    return out
for k in [x for x in LES if not x.endswith('_t')]: LES[k]=clean_lesson(LES[k])
# 3.12.3 -> pointer
b=LES['3.12'];i=next(i for i,x in enumerate(b) if x['t']=='h2' and x['text'].startswith('3.12.3'));j=next(j for j,x in enumerate(b) if x['t']=='h2' and x['text'].startswith('3.12.4'))
INTERM_B2=b[i:j]
LES['3.12']=b[:i+1]+[dict(t='para',text='Intermittent electrical faults are treated in full, with classification, reproduction methods, oscilloscope capture, harness movement and temperature testing, voltage-drop and CAN diagnosis and a complete workshop case, in Lesson 1.15.',pg=0)]+b[j:]
REN={'3.1':'1.1','3.2':'1.2','3.3':'1.3','3.4':'1.4','3.5':'1.5','3.6':'1.7','3.7':'1.8','3.8':'1.9','3.9':'1.10','3.10':'1.11','3.11':'1.12','3.12':'1.14','3.13':'1.16','3.14':'1.17','3.15':'1.19'}
def renum_blocks(k,bl):
    new=REN[k];out=[]
    for b in bl:
        b=dict(b)
        if b['t'] in('h2','h3') or (b['t'] in('para','bullet') and re.match(r'^3\.\d+(\.\d+)?\s',b['text'])):
            m=re.match(r'^3\.(\d+)(?:\.(\d+))?(\s.*)',b['text'])
            if m and b['t'] in('h2','h3'):
                sub=int(m.group(2)) if m.group(2) else None
                if sub is not None:
                    if k=='3.1': sub+=1
                    b['text']='%s.%d%s'%(new,sub,m.group(3))
        out.append(b)
    return out
for k in REN: LES[k]=renum_blocks(k,LES[k])
# ---------- E.1 extras (Book 1)
E1=b1blocks.build(json.load(open('b1_30_46.json')))
EQ1={'(U sable Energy) / (Range = × 100) / (Consumption)':['Range=\\frac{\\mathrm{Usable\\ energy}}{\\mathrm{Consumption}}\\times100'],
 '(60) / (Range = × 100) / (15) ¦ Range = 400km':['Range=\\frac{60}{15}\\times100','\\boxed{Range=400\\ km}'],
 '∑ I = ∑ I ¦ in out':['\\boxed{\\sum I_{in}=\\sum I_{out}}'],
 '10 = 4 + I ¦ 2 ¦ I = 10 − 4 ¦ 2 ¦ I = 6A ¦ 2':['10=4+I_2','I_2=10-4','\\boxed{I_2=6A}'],
 '∑ V = 0':['\\boxed{\\sum V=0}'],'12 − 5 − 7 = 0':['12-5-7=0'],
 '2 ¦ P = I R ¦ loss':['P_{loss}=I^2R'],'0.02Ω':[],
 '2 ¦ P = I R ¦ loss ¦ 2 ¦ P = 50 × 0.02 ¦ loss ¦ P = 2500 × 0.02 ¦ loss ¦ P = 50W ¦ loss':['P_{loss}=I^2R','P_{loss}=50^2\\times0.02','P_{loss}=2500\\times0.02','\\boxed{P_{loss}=50W}'],
 '(P ) / (η = × 100%) / (P ) ¦ out in':['\\eta=\\frac{P_{out}}{P_{in}}\\times100\\%'],
 '(900) / (η = × 100) / (1000) ¦ η = 90%':['\\eta=\\frac{900}{1000}\\times100','\\boxed{\\eta=90\\%}']}
atom=select(E1,'2. Atomic Structure','4. Voltage')
rng=select(E1,'9.3 Calculating','10. Series Circuits')
kir=select(E1,"12. Kirchhoff",'14. Electrical Fundamentals in Automotive')
saf=select(E1,'16. Electrical Safety','17. Professional')

R_ATOM={'2. Atomic':('h2','1.1.1  Atomic structure, charge and electrical materials'),'2.1':('h3','A. Free electrons in metallic conductors'),'3. Conductors':None,
 '3.1':('h3','B. Conductors'),'3.2':('h3','C. Insulators'),'3.3':('h3','D. Semiconductors')}
R_RANGE={'9.3':('h2','1.1.7  Theoretical driving range')}
R_KIR={'12. Kirchhoff':('h2',"1.1.8  Kirchhoff's laws"),'12.1':('h3',"A. Kirchhoff's Current Law (KCL)"),'12.2':('h3',"B. Kirchhoff's Voltage Law (KVL)"),'13. Electrical Power':('h2','1.1.9  Electrical power losses and efficiency'),
 '13.1':('h3','A. Resistive losses'),'13.2':('h3','B. Electrical efficiency')}
R_SAF={'16. Electrical Safety':('h2','1.1.10  Electrical safety fundamentals'),'16.1':('h3','A. Low-voltage electrical safety'),'16.2':('h3','B. High-voltage EV safety')}

import assemble
assemble.FIGF=lambda sp: fig(sp[0],sp[1],sp[2] if len(sp)>2 else None)
def bf(blocks,L,eqmap,imgs,**kw): return b1flows(blocks,L,eqmap,imgs,**kw)
# ---------- Book 1 lessons
def load(f): return b1blocks.build(json.load(open(f)))
# E.8 ground
G=load('b1_223_237.json')
G=select(G,'1. Understanding an electrical ground',None,drop=('16.','18.'))
EQ8={'V = I × R':['\\boxed{V=I\\times R}'],'V = 20 × 0.08 = 1.6V ¦ drop':['V_{drop}=20\\times0.08','\\boxed{V_{drop}=1.6V}'],
 '2 ¦ P = I R ¦ 2 ¦ P = 20 × 0.08 = 32W':['P=I^2R','P=20^2\\times0.08','\\boxed{P=32W}'],
 'V = 0.35 − 0.20 = 0.15V ¦ offset':['V_{offset}=0.35-0.20','\\boxed{V_{offset}=0.15V}'],
 'V = 2.50 + 0.20 = 2.70V':['V=2.50+0.20','\\boxed{V=2.70V}'],
 'V ¦ R = ¦ I ¦ (0.72) / (R = = 0.04 Ω) / (18)':['R=\\frac{V}{I}=\\frac{0.72}{18}','\\boxed{R=0.04\\Omega}'],
 '2 ¦ P = I R ¦ 2 ¦ P = 18 × 0.04 = 12.96W':['P=I^2R','P=18^2\\times0.04=324\\times0.04','\\boxed{P=12.96W}']}
IM8={(224,0):('b1-224-005','Battery negative cable bonded to the vehicle body: the primary return path of a 12 V system (highlighted).'),
 (226,0):('b1-261-012','Three-wire pressure sensor: sensor ground, sensor signal and 5 V reference (Vref) conductors, with the connector face shown inset.'),
 (227,0):('b1-227-007','Corrosion at a battery terminal and post: contamination of this kind raises contact resistance in the supply and return path.'),
 (229,0):('b1-229-008','Ground-distribution diagram from a wiring manual: several ECU, sensor and coil ground circuits share common ground points (arrowed).'),
 (231,0):('b1-231-009','Voltage-drop test of a ground path: a good connection gives a low reading, while a corroded ground strap gives a high reading under load.'),
 (233,0):('b1-233-010','Low-side switching: the ECU transistor (Q1) completes the return path of the relay coil, with flyback diode D1 across the coil.')}
AF8={'Ground-loop problems are particularly':[('b1-351-061','Ground loop in a 12 V system: a gauge and a component share the vehicle chassis, creating a circulating-current loop between ground points.')]}
# E.11 intermittent
IT=load('b1_270_281.json')
IT=select(IT,'1. Understanding intermittent',None,drop=('14.',))
EQ11={'V = I × R ¦ drop ¦ 0.12 Ω':['V_{drop}=I\\times R'],'V = 1 × 0.12 = 0.12V ¦ drop':['V_{drop}=1\\times0.12','\\boxed{V_{drop}=0.12V}'],
 'V = 10 × 0.12 = 1.2V ¦ drop':['V_{drop}=10\\times0.12','\\boxed{V_{drop}=1.2V}'],'V = 2.5V ¦ signal':['V_{signal}=2.5V'],'V = 0V ¦ signal':['V_{signal}=0V'],
 'V = V − V ¦ diff CAN−H CAN−L':['V_{diff}=V_{\\mathrm{CAN-H}}-V_{\\mathrm{CAN-L}}']}
IM11={(272,0):('b1-272-016','Cracked solder joint on a circuit board: a thermal- and vibration-related cause of intermittent contact.'),
 (272,1):('b1-272-017','Corrosion on the terminals of a multi-pin connector after moisture ingress.'),
 (274,0):('b1-274-018','Crankshaft position (CKP) signal on an oscilloscope: the circled region shows a signal dropout that a multimeter would not display.'),
 (275,0):('b1-275-019','Technician carrying out a harness movement (wiggle) test while monitoring the circuit.'),
 (276,0):('b1-276-020','Thermal-imaging camera used to examine an electronic unit while the fault is reproduced.'),
 (277,0):('b1-277-021','Intermittent voltage-drop test: meters on the hot (supply) side and the ground side of a circuit while the load operates.'),
 (278,0):('b1-278-022','CAN bus oscilloscope capture showing CAN-H and CAN-L at dominant and recessive levels. The voltages are those annotated on the trace; actual levels depend on the network.')}
OPEN11=('b1-271-015','ECU harness connector: vibration or poor terminal retention at connectors of this kind can produce intermittent contact.')
KL=load('b1_282_306.json');KL=select(KL,'15. Key technical lessons','E.12')
# E.12 wiring
WR=load('b1_282_306.json')
WR=[b for b in WR if b['pg']<=302]
WR=select(WR,'1. Automotive wiring architecture',None,drop=('16.','18.','A. Conductor','Important relationship','Worked calculation'))
EQ12={'L ¦ R = ρ ¦ A':['\\boxed{R=\\rho\\frac{L}{A}}'],'(R) / (ρ) / (L) / (A)':[],'2 ¦ 0.0172 Ω ⋅ mm /m':[],
 '5 ¦ R = 0.0172 × ¦ 2.5 ¦ R = 0.0344 Ω':['R=0.0172\\times\\frac{5}{2.5}','\\boxed{R=0.0344\\Omega}'],
 'V = IR ¦ drop ¦ V = 15 × 0.0344 ¦ drop ¦ V = 0.516V ¦ drop':['V_{drop}=I\\times R','V_{drop}=15\\times0.0344','\\boxed{V_{drop}=0.516V}'],
 'V = IR ¦ drop ¦ 2 ¦ P = I R ¦ 0.08 Ω':['V_{drop}=I\\times R','P=I^2R'],'V = 12 × 0.08 = 0.96V ¦ drop':['V_{drop}=12\\times0.08','\\boxed{V_{drop}=0.96V}'],
 '2 ¦ P = 12 × 0.08 ¦ P = 11.52W':['P=12^2\\times0.08','\\boxed{P=11.52W}']}
IM12={(284,0):('b1-284-024','Stranded copper conductor with insulation removed at the end.'),
 (285,0):('b1-285-025','Insulated conductor with a single solid core, for comparison with stranded wire.'),
 (285,1):('b1-285-026','Conductor sizes: AWG and metric (mm\u00b2) cross-sections drawn to scale, with diameters in mm.'),
 (287,0):('b1-287-027','Exploded view of a multi-pin connector: housing, terminal position assurance (TPA), connector position assurance (CPA), seals, lever, slides and dress cover.'),
 (288,0):('b1-288-028','Male and female terminal contacts on a carrier strip.'),
 (289,0):('b1-289-029','The two crimp zones of a terminal: conductor crimp and insulation crimp.'),
 (290,0):('b1-290-030','Crimped terminals showing the conductor and insulation crimp barrels.'),
 (290,1):('b1-290-031','Poor crimp (cross) compared with a correct crimp (tick) on sealed terminals.'),
 (291,0):('b1-291-032','Crimped bullet-type terminals.'),
 (292,0):('b1-292-033','Terminal test probes of different sizes used when checking terminal tension and retention.'),
 (293,0):('b1-293-034','Wiring harness secured at a body bracket: inspect for chafing, heat damage and insulation wear.'),
 (293,1):('b1-293-035','Harness passing through a rubber grommet: inspect for insulation wear and moisture ingress.'),
 (294,0):('b1-294-036','Damaged wire-harness section.'),
 (295,0):('b1-295-037','Secure crimp-splice repair being made with a crimping tool.'),
 (296,0):('b1-296-038','Twisted-pair CAN cable: CAN High and CAN Low conductors, foam-skin insulation, braided shield and PVC jacket.'),
 (297,0):('b1-297-039','Shielded multi-core cable construction: copper conductors, insulation, aluminium foil, woven mesh and sheath.'),
 (298,0):('b1-298-040','High-voltage shielded power cable: conductor, silicone insulation, mylar and aluminium-foil shields and braid.',(0.14,1.0)),
 (299,0):('b1-299-041','High-voltage connector with interlock: plug, socket, keying, interlock switch and HV interlock signal line.'),
 (300,0):('b1-300-042','Probing a connector terminal with a multimeter during wiring diagnosis.')}
AF12={'Stranded construction reduces':[],}
OPEN12=('b1-283-023','Cut end of an insulated automotive cable showing the stranded copper conductor.')
# E.13 scan tool
SC=load('b1_317_333.json')
SC=select(SC,'2. The scan tool',None,drop=('16.','17.'))
OPEN13=('b1-316-047','Diagnostic link connector (OBD-II) with its terminal cavities visible: the physical point where the scan tool connects to the vehicle network.')
# E.14 cases
CS=load('b1_334_351.json')
CS=select(CS,'1. Introduction',None,drop=())
EQ14={'V = I × R ¦ d':['V_{drop}=I\\times R'],'R  ↓ when T ↑ ¦ NT C':['R\\downarrow\\ \\mathrm{when}\\ T\\uparrow']}
def show_eqs(bl,mapping):
    for b in bl:
        if b['t']=='eqrun':
            k=' ¦ '.join(b['lines'])
            if k not in mapping: print('NOEQ',b['pg'],repr(k))
if __name__=='__main__':
    for nm,bl,mp in [('G',G,EQ8),('IT',IT,EQ11),('WR',WR,EQ12),('SC',SC,{}),('CS',CS,EQ14)]:
        print(nm,len(bl)); show_eqs(bl,mp)
    print([ (b['pg'],b['text'][:50]) for b in CS if b['t'] in('h2','h1')])
