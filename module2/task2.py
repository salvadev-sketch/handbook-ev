import sys,json,re
sys.path.insert(0,'.')
from task1 import *   # sets headers, imports gen/b1compose helpers
import task1
BL2=b1blocks.build(json.load(open('b1_386_441.json')))
def idx(pred,start=0):
    return next(i for i in range(start,len(BL2)) if pred(BL2[i]))
tx=lambda s:(lambda b:b.get('text','').startswith(s))
HDRDROP=('Lesson 2.','Module 2','Diagnosis','Battery Diagnosis','Technician level','Professional Technician','E6','hybrid/c/','Reference material','Reference note','The following pages in your uploaded')
def clean2(bl):
    out=[];skip=False
    for b in bl:
        t=b.get('text','')
        if b['t'] in('h1','h2','h3','para') and t.startswith(('Reference note','The following pages in your uploaded')): skip=True;continue
        if skip and b['t'] in('bullet','para'): continue
        skip=False
        if b['t'] in('h1','h2','h3') and t.startswith(HDRDROP): continue
        if b['t'] in('para','bullet') and t.strip()=='resistance': continue
        if b['t'] in('h1','h2','h3') and re.fullmatch(r'[\d. ]+V?|1 2 3 4|14.8 V|96 3',t.strip()):
            if t=='96 3': out.append(dict(t='para',text='§Pack notation: <b>96s3p</b> means 96 series groups, each containing 3 cells in parallel.',pg=b['pg']))
            continue
        out.append(b)
    return out
def norm28(bl):
    out=[]
    for b in bl:
        b=dict(b);t=b.get('text','')
        if b['t']=='h1' and re.match(r'^\d+\.\s',t): b['t']='h2'
        elif b['t']=='h1' and re.match(r'^\d+\.\d+\s',t): b['t']='h3'
        elif b['t']=='h2' and (t.startswith('Step ') or t.startswith('Worked diagnostic')): b['t']='h3'
        out.append(b)
    return out
i24=idx(tx('1. What does battery chemistry mean?'));e24=idx(tx('Reference material'),i24)
i25=idx(tx('Lesson 2.5 —'));i26=idx(tx('Lesson 2.6 —'));i27=idx(tx('Lesson 2.7 —'));i28=idx(tx('Lesson 2.8 —'))
S24=clean2(BL2[i24:e24]);S25=clean2(BL2[i25:i26]);S26=clean2(BL2[i26:i27]);S27=clean2(BL2[i27:i28]);S28=clean2(norm28(BL2[i28:]))
# drop trailing 'Lesson completion' sections
def cut(bl,pref='Lesson completion'):
    for k,b in enumerate(bl):
        if b['t'] in('h2','h1') and re.match(r'^\d+\.\s+'+pref,b.get('text','')): return bl[:k]
    return bl
S24,S25,S26,S27,S28=[cut(x) for x in (S24,S25,S26,S27,S28)]
EQ2=dict(EQ)
def E(k,v): EQ2[k]=v
E('LiN i M n Co O ¦ x y z 2',['\\mathrm{LiNi_xMn_yCo_zO_2}']);E('x + y + z = 1',['x+y+z=1'])
E('V = V − IR ¦ terminal OCV',['V_{terminal}=V_{OCV}-I\\times R']);E('(V ) / (V ) / (I) / (R) ¦ terminal OCV',[])
E('LiF eP O ¦ 4',['\\mathrm{LiFePO_4}']);E('LiN i Co Al O ¦ x y z 2',['\\mathrm{LiNi_xCo_yAl_zO_2}']);E('LiM n O ¦ 2 4',['\\mathrm{LiMn_2O_4}'])
E('V = N × V ¦ pack s cell',['\\boxed{V_{pack}=N_s\\times V_{cell}}']);E('(V ) / (N ) / (V ) ¦ pack s cell',[])
E('400 ¦ N = ¦ s ¦ 3.7 ¦ N ≈ 108 ¦ s',['N_s=\\frac{400}{3.7}','\\boxed{N_s\\approx108}']);E('400 ¦ N = ¦ s ¦ 3.2 ¦ N = 125 ¦ s',['N_s=\\frac{400}{3.2}','\\boxed{N_s=125}'])
E('0.0015 Ω',[]);E('0.005 Ω',[]);E('0.0015 Ω',[])
E('2 ¦ P = I R ¦ 2 ¦ P = 100 × 0.0015 ¦ P = 15 W',['P=I^2R','P=100^2\\times0.0015','\\boxed{P=15W}'])
E('V = V + V + ⋯ + V ¦ total 1 2 n',['V_{total}=V_1+V_2+\\cdots+V_n']);E('V = N × V ¦ total s cell',['\\boxed{V_{total}=N_s\\times V_{cell}}']);E('(N ) / (V ) ¦ s cell',[])
E('V = 100 × 3.2 ¦ pack ¦ V = 320 V ¦ pack',['V_{pack}=100\\times3.2','\\boxed{V_{pack}=320V}'])
E('Q = N × Q ¦ total p cell',['\\boxed{Q_{total}=N_p\\times Q_{cell}}']);E('N ¦ p',[]);E('Q ¦ cell',[])
E('Q = 4 × 50 ¦ total ¦ Q = 200 Ah ¦ total',['Q_{total}=4\\times50','\\boxed{Q_{total}=200\\ \\mathrm{Ah}}'])
E('V = 96 × 3.7 = 355.2 V',['V_{pack}=96\\times3.7','\\boxed{V_{pack}=355.2V}']);E('Q = 3 × 50 = 150 Ah',['Q_{pack}=3\\times50','\\boxed{Q_{pack}=150\\ \\mathrm{Ah}}'])
E('V × Ah ¦ E = ¦ 1000 ¦ 355.2 × 150 ¦ E = ¦ 1000 ¦ E = 53.28 kW h',['E=\\frac{V\\times\\mathrm{Ah}}{1000}','E=\\frac{355.2\\times150}{1000}','\\boxed{E=53.28\\ \\mathrm{kWh}}'])
E('2 ¦ P = I R ¦ 2 ¦ P = 100 × 0.005 ¦ P = 50 W',['P=I^2R','P=100^2\\times0.005','\\boxed{P=50W}'])
E('Cells → Modules → Pack',['\\mathrm{Cells}\\rightarrow\\mathrm{Modules}\\rightarrow\\mathrm{Pack}'])
E('(V ) / (N ) / (V ) ¦ total s cell',[]);E('V = 12 × 3.7 ¦ total ¦ V = 44.4 V ¦ total',['V_{total}=12\\times3.7','\\boxed{V_{total}=44.4V}'])
E('Q = Q + Q + ⋯ + Q ¦ total 1 2 n',['Q_{total}=Q_1+Q_2+\\cdots+Q_n']);E('(Q ) / (N ) / (Q ) ¦ total p cell',[])
E('I ¦ total ¦ I = ¦ cell ¦ N ¦ p ¦ 120 ¦ I = ¦ cell ¦ 4 ¦ I = 30 A ¦ cell',['I_{cell}=\\frac{I_{total}}{N_p}','I_{cell}=\\frac{120}{4}','\\boxed{I_{cell}=30A}'])
E('N P N ¦ s p',['N_s\\,N_p'])
E('V = 4 × 3.7 ¦ pack ¦ V = 14.8 V ¦ pack',['V_{pack}=4\\times3.7','\\boxed{V_{pack}=14.8V}']);E('Q = 3 × 50 ¦ pack ¦ Q = 150 Ah ¦ pack',['Q_{pack}=3\\times50','\\boxed{Q_{pack}=150\\ \\mathrm{Ah}}'])
E('V × Ah ¦ E = ¦ 1000 ¦ 14.8 × 150 ¦ E = ¦ 1000 ¦ E = 2.22 kW h',['E=\\frac{V\\times\\mathrm{Ah}}{1000}','E=\\frac{14.8\\times150}{1000}','\\boxed{E=2.22\\ \\mathrm{kWh}}'])
E('N = N × N ¦ total s p',['N_{total}=N_s\\times N_p']);E('N = 4 × 3 ¦ total ¦ N = 12 cells ¦ total',['N_{total}=4\\times3','\\boxed{N_{total}=12\\ \\mathrm{cells}}']);E('(V) / (Q) / (E) / (P)',[])
E('E  = V × Ah ¦ W h ¦ V × Ah ¦ E  = ¦ kW h ¦ 1000',['E_{Wh}=V\\times\\mathrm{Ah}','E_{kWh}=\\frac{V\\times\\mathrm{Ah}}{1000}'])
E('355.2 × 150 ¦ E = ¦ 1000 ¦ E = 53.28 kW h',['E=\\frac{355.2\\times150}{1000}','\\boxed{E=53.28\\ \\mathrm{kWh}}'])
E('P = V × I',['P=V\\times I']);E('(P) / (V) / (I)',[]);E('P = 400 × 250 ¦ P = 100, 000 W = 100 kW',['P=400\\times250','\\boxed{P=100000\\ \\mathrm{W}=100\\ \\mathrm{kW}}'])
E('(100, 000) / (I = = 250 A) / (400)',['I=\\frac{100000}{400}','\\boxed{I=250A}']);E('(100, 000) / (I = = 125 A) / (800)',['I=\\frac{100000}{800}','\\boxed{I=125A}'])
E('R = R + R + ⋯ + R ¦ total 1 2 n',['R_{total}=R_1+R_2+\\cdots+R_n']);E('R = N × R ¦ total s cell',['R_{total}=N_s\\times R_{cell}']);E('R ¦ cell ¦ R = ¦ total ¦ N ¦ p',['R_{total}=\\frac{R_{cell}}{N_p}'])
E('R = 4 × 4 ¦ total ¦ R = 16 mΩ ¦ total',['R_{total}=4\\times4\\,\\mathrm{m\\Omega}','\\boxed{R_{total}=16\\,\\mathrm{m\\Omega}}']);E('4 ¦ R = ¦ total ¦ 4 ¦ R = 1 mΩ ¦ total',['R_{total}=\\frac{4\\,\\mathrm{m\\Omega}}{4}','\\boxed{R_{total}=1\\,\\mathrm{m\\Omega}}'])
E('2 ¦ P = 200 × 0.001 ¦ P = 40 W',['P=200^2\\times0.001','\\boxed{P=40W}'])
E('V = N × V ¦ pack s cell ¦ Q = N × Q ¦ pack p cell ¦ N = N × N ¦ total s p ¦ V × Q ¦ pack pack ¦ E  = ¦ kW h ¦ 1000 ¦ P = V × I ¦ 2 ¦ P = I R ¦ loss',['V_{pack}=N_s\\times V_{cell}','Q_{pack}=N_p\\times Q_{cell}','N_{total}=N_s\\times N_p','E_{kWh}=\\frac{V_{pack}\\times Q_{pack}}{1000}','P=V\\times I','P_{loss}=I^2R'])
E('V = N × V ¦ nominal s cell, nominal',['V_{nominal}=N_s\\times V_{cell,nominal}'])
E('V = 96 × 3.7 ¦ nominal ¦ V = 355.2 V ¦ nominal',['V_{nominal}=96\\times3.7','\\boxed{V_{nominal}=355.2V}']);E('V = 96 × 4.20 ¦ max ¦ V = 403.2 V ¦ max',['V_{max}=96\\times4.20','\\boxed{V_{max}=403.2V}']);E('V = 96 × 2.80 ¦ min ¦ V = 268.8 V ¦ min',['V_{min}=96\\times2.80','\\boxed{V_{min}=268.8V}'])
E('Q = N × Q ¦ pack p cell',['Q_{pack}=N_p\\times Q_{cell}']);E('Q = 3 × 50 ¦ pack ¦ Q = 150 Ah ¦ pack',['Q_{pack}=3\\times50','\\boxed{Q_{pack}=150\\ \\mathrm{Ah}}'])
E('(100 × 150) / (E = = 15 kWh) / (1000)',['E=\\frac{100\\times150}{1000}','\\boxed{E=15\\ \\mathrm{kWh}}']);E('(400 × 150) / (E = = 60 kWh) / (1000)',['E=\\frac{400\\times150}{1000}','\\boxed{E=60\\ \\mathrm{kWh}}'])
E('V × Q ¦ nominal nominal ¦ E = ¦ nominal ¦ 1000',['E_{nominal}=\\frac{V_{nominal}\\times Q_{nominal}}{1000}'])
E('355.2 × 150 ¦ E = ¦ 1000 ¦ E = 53.28 kWh',['E=\\frac{355.2\\times150}{1000}','\\boxed{E=53.28\\ \\mathrm{kWh}}']);E('V × Ah',['V\\times\\mathrm{Ah}']);E('E = ∫ V(t)I(t) dt ¦ Wh',['E=\\int V(t)\\,I(t)\\,dt'])
E('E = 54 kWh ¦ usable ¦ E = 60 − 54 ¦ reserve ¦ e s e v e ¦ E = 6 kWh ¦ r e s er v e',['E_{usable}=54\\ \\mathrm{kWh}','E_{reserve}=60-54','\\boxed{E_{reserve}=6\\ \\mathrm{kWh}}'])
E('P = 400 × 250 ¦ P = 100, 000 W ¦ P = 100 kW',['P=400\\times250','P=100000\\ \\mathrm{W}','\\boxed{P=100\\ \\mathrm{kW}}']);E('P ¦ I = ¦ V',['I=\\frac{P}{V}'])
E('120, 000 ¦ I = ¦ (400) / (I = 300 A)',['I=\\frac{120000}{400}','\\boxed{I=300A}']);E('120 000 ¦ 120, 000 ¦ I = ¦ (350) / (I ≈ 343 A)',['I=\\frac{120000}{350}','\\boxed{I\\approx343A}'])
E('P = 400 × 150 ¦ P = 60 kW',['P=400\\times150','\\boxed{P=60\\ \\mathrm{kW}}'])
E('I ¦ C-rate = ¦ Q ¦ nominal',['\\mathrm{C\\!-\\!rate}=\\frac{I}{Q_{nominal}}']);E('300 ¦ C-rate = ¦ (150) / (C-rate = 2C)',['\\mathrm{C\\!-\\!rate}=\\frac{300}{150}','\\boxed{\\mathrm{C\\!-\\!rate}=2C}'])
E('I = C-rate × Q ¦ nominal',['I=\\mathrm{C\\!-\\!rate}\\times Q_{nominal}']);E('I = 1.5 × 150 ¦ I = 225 A',['I=1.5\\times150','\\boxed{I=225A}'])
E('V = OCV − IR ¦ terminal internal',['V_{terminal}=\\mathrm{OCV}-I\\times R_{internal}'])
E('V = 400 − (200 × 0.05 ¦ terminal ¦ V = 400 − 10 ¦ terminal ¦ V = 390 V ¦ terminal',['V_{terminal}=400-(200\\times0.05)','V_{terminal}=400-10','\\boxed{V_{terminal}=390V}'])
E('2 ¦ P = I R ¦ loss',['P_{loss}=I^2R']);E('2 ¦ P = 200 × 0.05 ¦ loss ¦ P = 40, 000 × 0.05 ¦ loss ¦ P = 2, 000 W ¦ loss',['P_{loss}=200^2\\times0.05','P_{loss}=40000\\times0.05','\\boxed{P_{loss}=2000W}'])
E('P = V × I ¦ P = 360 × 250 ¦ P = 90 kW',['P=V\\times I','P=360\\times250','\\boxed{P=90\\ \\mathrm{kW}}'])
E('V = N × V ¦ s cell',[]);E('Q = N × Q ¦ p cell',[]);E('(V × Ah) / ( E = ) / (1000) / ( P = V × I ) ¦ kWh',[]);E('(P) / ( I = ) / (V) / (I) / ( C = ) / (Q ) / ( I = C × Q ) ¦ nominal nominal',[]);E('2 ¦ P = I R ¦ loss ¦ V = OCV − IR ¦ terminal',[])
TF2=dict(TF)
TF2['V total']='§<i>V</i><sub>total</sub> = total series voltage.'
TF2['N s =']='§<i>N</i><sub>s</sub> = number of series-connected cells.'
TF2['V cell =']='§<i>V</i><sub>cell</sub> = nominal voltage of one cell.'
for k,v in {'V = terminal voltage under discharge':'§<i>V</i><sub>terminal</sub> = terminal voltage under discharge.','V = open-circuit voltage':'§<i>V</i><sub>OCV</sub> = open-circuit voltage.',
 'V = nominal pack voltage':'§<i>V</i><sub>pack</sub> = nominal pack voltage.','N = number of series-connected cells':'§<i>N</i><sub>s</sub> = number of series-connected cells.','V = nominal voltage of one cell':'§<i>V</i><sub>cell</sub> = nominal voltage of one cell.',
 'N = number of cells connected in series':'§<i>N</i><sub>s</sub> = number of cells connected in series.','N = number of cells connected in parallel':'§<i>N</i><sub>p</sub> = number of cells connected in parallel.',
 'Q = capacity of one cell in Ah':'§<i>Q</i><sub>cell</sub> = capacity of one cell in Ah.','Q = total capacity in Ah':'§<i>Q</i><sub>total</sub> = total capacity in Ah.','N = number of parallel-connected cells':'§<i>N</i><sub>p</sub> = number of parallel-connected cells.',
 'Q = capacity of one cell':'§<i>Q</i><sub>cell</sub> = capacity of one cell.','V total = total series voltage':'§<i>V</i><sub>total</sub> = total series voltage.','N s = number of series-connected cells':'§<i>N</i><sub>s</sub> = number of series-connected cells.','V cell = nominal voltage of one cell':'§<i>V</i><sub>cell</sub> = nominal voltage of one cell.'}.items(): TF2[k]=v
def figblk(name,cap): return dict(t='figure',spec=('/home/claude/build/diag_%s.png'%name,cap))
isTbl=lambda f:(lambda b:b['t']=='table' and f(b['rows']))
P24=[(isTbl(lambda r:r[0][0]=='Characteristic' and 'NMC' in r[0]),isTbl(lambda r:any('Main diagnostic' in c for row in r for c in row)),[T(('Characteristic','NMC','LFP','NCA','LMO'),('Cathode material','Nickel, manganese, cobalt oxide','Lithium iron phosphate','Nickel, cobalt, aluminium oxide','Lithium manganese oxide'),('Crystal structure','Layered','Olivine','Layered','Spinel'),('Typical nominal cell voltage','3.6–3.7 V','3.2–3.3 V','3.6–3.7 V','Around 3.7 V'),('Energy density','High','Lower in many comparable designs','Very high in many designs','Moderate'),('Power capability','Good','Good','Good','Good'),('Thermal stability','Requires careful management','Generally favourable','Requires careful management','Relatively favourable'),('Cycle-life potential','Formulation-dependent','Often high','Formulation-dependent','Can be more limited'),('SoC estimation by OCV','Useful under suitable conditions','More difficult over flat plateau','Useful under suitable conditions','Depends on cell design'),('Main diagnostic focus','Voltage, resistance and temperature','SoC estimation and cold charging','Temperature and voltage control','Capacity degradation and resistance'))])]
P27=[(isTbl(lambda r:r[0]==['Cell','Cell','Cell','Cell']),lambda b:b['t']=='para' and b['text'].startswith('Illustrative four-cell'),[figblk('series','Series connection: the positive terminal of each cell is joined to the negative terminal of the next, so the cell voltages add (schematic prepared for this handbook from the lesson values).')]),
 (isTbl(lambda r:r[0][:2]==['Cell 1','Cell 2'] and len(r)==3 and len(r[0])==4),isTbl(lambda r:r[0][:2]==['Cell 1','Cell 2'] and len(r)==3 and len(r[0])==4),[figblk('parallel','Parallel connection: all positive terminals share one rail and all negative terminals the other, so the capacities add while the voltage stays that of one cell (schematic prepared from the lesson values).')]),
 (isTbl(lambda r:r[0][:2]==['Group 1','Group 2']),isTbl(lambda r:r[0][:2]==['Group 1','Group 2']),[figblk('seriespar','Series-parallel (4s3p) arrangement: three cells in parallel form each group, and four groups are connected in series (schematic prepared from the lesson values).')])]
P28=[(lambda b:b['t']=='h2' and b['text'].startswith('12. Essential formulas'),lambda b:True,[dict(t='h2',text='12. Essential formulas for workshop calculations',pg=0),
 dict(t='ftable',rows=[['Quantity','Formula'],['Nominal pack voltage','V_{pack}=N_s\\times V_{cell}'],['Pack capacity','Q_{pack}=N_p\\times Q_{cell}'],['Nominal energy','E_{kWh}=\\frac{V\\times\\mathrm{Ah}}{1000}'],['Power','P=V\\times I'],['Current from power','I=\\frac{P}{V}'],['C-rate','\\mathrm{C\\!-\\!rate}=\\frac{I}{Q_{nominal}}'],['Current from C-rate','I=\\mathrm{C\\!-\\!rate}\\times Q_{nominal}'],['Resistive heat','P_{loss}=I^2R'],['Loaded terminal voltage','V_{terminal}=\\mathrm{OCV}-I\\times R']],pg=0)])]
isB=lambda p:(lambda b:b['t']=='bullet' and p in b['text'])
P25=[(isTbl(lambda r:r[0][0] in ('Cylindrical','Characteristic')),isB('enclosure and busbars'),[T(('Characteristic','Cylindrical','Pouch','Prismatic'),('Enclosure','Rigid metal can','Flexible laminate','Rigid metal case'),('Internal assembly','Commonly wound','Stacked or wound','Stacked or wound'),('Mechanical protection','Good individual-cell protection','Requires external support','Good individual-cell protection'),('Packaging','Spaces between round cells','Efficient flat packaging','Efficient rectangular packaging'),('Swelling behaviour','Usually contained by can until abnormal pressure develops','Thickness expansion can be visible','Internal pressure can affect enclosure'),('Terminals','Top and bottom or design-specific','External tabs','Usually larger terminal posts'),('Cooling','Side, bottom or other designed interfaces','Broad flat surfaces','Broad surfaces or designed cooling interfaces'),('Main inspection concerns','Can damage, venting, welds','Swelling, seal damage, tabs','Swelling, terminals, enclosure and busbars'))])]
P26=[(isTbl(lambda r:r[0][0]=='Architecture'),isB('structure considerations'),[T(('Architecture','Main feature','Important consideration'),('Cell-to-module-to-pack','Cells grouped into modules','More modular construction'),('Cell-to-pack','Cells integrated directly into pack','Reduced module-level structure'),('Cell-to-body','Battery integrated with vehicle structure','Complex structural repair considerations'))])]
P27+=[(isTbl(lambda r:r[0][0]=='Fault' and len(r[0])==3 and 'Diagnostic consideration' in r[0]),isB('voltage diagnostic tests'),[T(('Fault','Possible effect','Diagnostic consideration'),('Open series connection','Interrupts the series current path','Pack may fail to operate or report a circuit fault'),('High-resistance series connection','Voltage drop and local heating','Compare voltage behaviour under load using approved procedures'),('Open parallel branch','Reduced group capacity and current capability','Other parallel cells may continue supplying current'),('High-resistance parallel branch','Unequal current sharing','May produce local heating and accelerated ageing'),('Cell-group imbalance','Unequal group voltage','Can restrict charging or discharging'),('Sensing-wire fault','Incorrect reported group voltage','Compare measurement data with OEM diagnostic tests'))]),
 (isTbl(lambda r:r[0][0]=='Configuration'),isB('Depends on the complete'),[T(('Configuration','Voltage','Capacity','Current behaviour'),('Series','Increases','Approximately unchanged','Same current passes through each cell'),('Parallel','Approximately unchanged','Increases','Current is shared between branches'),('Series-parallel','Increases through series groups','Increases through parallel cells','Depends on the complete arrangement'))])]
P28.insert(0,(isTbl(lambda r:r[0][0]=='Mistake'),lambda b:b.get('text','').strip()=='motor output',[T(('Mistake','Correct technical understanding'),('Treating Ah as kWh','Ah is charge capacity; kWh is energy'),('Treating nominal voltage as constant','Battery voltage changes during operation'),('Assuming gross energy equals usable energy','The BMS normally maintains operating reserves'),('Assuming high voltage means high power','Current capability is equally important'),('Ignoring C-rate','C-rate indicates electrical loading relative to capacity'),('Assuming reduced power means failed cells','BMS power restrictions can be normal protection'),('Using nominal voltage to calculate instantaneous power','Use actual voltage and current at the same time'),('Ignoring conversion losses','Battery-side power differs from grid input and motor output'))]))
P26.append((lambda b:b['t']=='bullet' and b['text'].strip()=='Construction',lambda b:b['t']=='bullet' and 'insulation and system thermal' in b['text'],[T(('Construction level','Main responsibility','Important diagnostic areas'),('Cell','Electrochemical energy storage','Voltage, capacity, resistance, temperature'),('Cell group','Electrical configuration','Group voltage, current sharing, imbalance'),('Module','Mechanical, electrical and thermal cell assembly','Busbars, sensing, temperature and cooling'),('Pack','Complete HV energy-storage system','Contactors, pre-charge, BMS, insulation and thermal management'))]))
def build_task2():
    F=[]
    h1=lambda n,t:(lambda h:[h,Spacer(1,3)])(Paragraph(esc('%s  %s'%(n,t)),S['h1']))
    for n,t,bl,pt in [('2.4','Battery Cell Chemistries: NMC, LFP, NCA and LMO',S24,P24),('2.5','Battery Cell Formats: Cylindrical, Pouch and Prismatic',S25,P25),('2.6','Cell, Module and Pack Construction',S26,P26),('2.7','Series and Parallel Configurations',S27,P27),('2.8','Pack Voltage, Capacity, Energy and Power',S28,P28)]:
        F+=h1(n,t);F+=b1flows(bl,n,EQ2,{},patches=pt,textfix=TF2);F.append(PageBreak())
    return F
if __name__=='__main__':
    st=build_task2();Doc('/home/claude/build/m2_task2.pdf').build(st);print('figs',C.FIGN[0])
