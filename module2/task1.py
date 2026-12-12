import sys,json,re
sys.path.insert(0,'.')
import gen
gen.HDR_R='MODULE 2 – HIGH-VOLTAGE BATTERY SYSTEMS & BATTERY DIAGNOSIS'
gen.FTR_L='Module 2 · High-Voltage Battery Systems & Battery Diagnosis'
from gen import *
import b1compose as C
from b1compose import fig,b1flows,select
import b1blocks
BL=b1blocks.build(json.load(open('b1_354_396.json')))
def sl(a,b_,occ=0):
    ia=[i for i,x in enumerate(BL) if x.get('text','').startswith(a)][occ]
    ib=next(i for i in range(ia,len(BL)) if BL[i].get('text','').startswith(b_))
    return BL[ia:ib]
L21=sl('1. Introduction to the EV high','Lesson 2.1 Complete')
L22=sl('1. Introduction to lithium-ion electrochemistry','Lesson 2.2 Complete')
L23=sl('1. Technical objectives','16. Reference-image guidance')
T=lambda *r:dict(t='table',rows=[list(x) for x in r],pg=0)
isH3=lambda s:(lambda b:b['t']=='h3' and b['text']==s)
isP=lambda s:(lambda b:b['t'] in('para','h3','bullet') and b['text'].startswith(s))
isT=lambda s:(lambda b:b['t']=='table' and any(s in c for r in b['rows'] for c in r))
EQ={'P = V × I':['\\boxed{P=V\\times I}'],'(P) / (V) / (I)':[],'P ¦ I = ¦ V':['I=\\frac{P}{V}'],
 '150000 ¦ I = ¦ 400 ¦ I = 375A':['I=\\frac{150000}{400}','\\boxed{I=375A}'],'150000 ¦ I = ¦ 800 ¦ I = 187.5A':['I=\\frac{150000}{800}','\\boxed{I=187.5A}'],
 '2 ¦ P = I R ¦ loss':['\\boxed{P_{loss}=I^2R}'],'(P ) / (I) / (R) ¦ loss':[],'2 ¦ P = I R':['P=I^2R'],
 'E = V × Ah':['\\boxed{E=V\\times \\mathrm{Ah}}'],'(E) / (V) / (Ah)':[],
 'E = 400 × 150 ¦ E = 60, 000W h ¦ E = 60kW h':['E=400\\times150','E=60000\\ \\mathrm{Wh}','\\boxed{E=60\\ \\mathrm{kWh}}'],
 '+ − ¦ LiC → C + Li + e ¦ 6 6':['\\mathrm{LiC_6}\\ \\rightarrow\\ \\mathrm{C_6}+\\mathrm{Li^+}+e^-'],'+ − ¦ (LiC ) / (C ) / (Li ) / (e ) ¦ 6 6':[],'M O ¦ 2':[],
 '+ − ¦ M O + Li + e → LiM O ¦ 2 2 ¦ M':['\\mathrm{MO_2}+\\mathrm{Li^+}+e^-\\ \\rightarrow\\ \\mathrm{LiMO_2}'],
 '+ − ¦ C + Li + e → LiC ¦ 6 6':['\\mathrm{C_6}+\\mathrm{Li^+}+e^-\\ \\rightarrow\\ \\mathrm{LiC_6}'],
 'V = OCV − IR ¦ terminal internal':['\\boxed{V_{terminal}=\\mathrm{OCV}-I\\times R_{internal}}'],'(V ) / (OCV) / (I) / (R ) ¦ terminal internal':[],
 'V = 3.70 − (50 × 0.002) ¦ terminal ¦ V = 3.60V ¦ terminal':['V_{terminal}=3.70-(50\\times0.002)','V_{terminal}=3.70-0.10','\\boxed{V_{terminal}=3.60V}'],
 '1.5mΩ = 0.0015Ω':['1.5\\,\\mathrm{m\\Omega}=0.0015\\,\\Omega'],'2 ¦ P = 100 × 0.0015 ¦ P = 15W':['P=100^2\\times0.0015','\\boxed{P=15W}'],
 'ΔV = 3.62 − 3.30 ¦ ΔV = 0.32V':['\\Delta V=3.62-3.30','\\boxed{\\Delta V=0.32V}'],
 'ΔV ¦ R = ¦ I ¦ 0.32 ¦ R = ¦ 180 ¦ R = 0.00178Ω ¦ R = 1.78mΩ':['R=\\frac{\\Delta V}{I}=\\frac{0.32}{180}','R=0.00178\\,\\Omega','\\boxed{R=1.78\\,\\mathrm{m\\Omega}}'],
 'Cathode → Separator → Anode':['\\mathrm{Cathode}\\ \\rightarrow\\ \\mathrm{Separator}\\ \\rightarrow\\ \\mathrm{Anode}']}
TF={'LiC represents':'§LiC<sub>6</sub> represents lithiated graphite.','C represents the graphite':'§C<sub>6</sub> represents the graphite structure.',
 'represents a lithium ion':'§Li<super>+</super> represents a lithium ion.','represents an electron':'§e<super>−</super> represents an electron.',
 'For a simplified metal-oxide cathode':'§For a simplified metal-oxide cathode represented by MO<sub>2</sub>:',
 'V = measured terminal voltage':'§<i>V</i><sub>terminal</sub> = measured terminal voltage.','R = simplified internal':'§<i>R</i><sub>internal</sub> = simplified internal resistance.',
 'P = resistive power loss':'§<i>P</i><sub>loss</sub> = resistive power loss.'}
P21=[(isH3('High-voltage battery pack'),isP('Converts electrical energy into mechanical torque'),[T(('Stage','Function'),('High-voltage battery pack','Stores electrochemical energy and supplies DC power'),('HV contactors and protection system','Connects or disconnects the battery from the HV bus'),('DC link',"Provides the inverter's DC input supply"),('Traction inverter','Converts DC into controlled three-phase AC'),('Electric traction motor','Converts electrical energy into mechanical torque'))]),
 (isH3('Battery cell groups'),isP('Inverter, DC-DC converter, OBC'),[T(('Stage','Function'),('Battery cell groups','Electrochemical energy storage'),('Cell-monitoring circuits','Voltage and temperature acquisition'),('BMS control and protection','Monitoring, calculations, limits and fault management'),('Contactors and precharge system','Controlled HV connection'),('Vehicle HV distribution','Inverter, DC-DC converter, OBC and other HV loads'))])]
P22=[(lambda b:b['t']=='table' and b['rows'][0][0]=='Parameter' and 'Lithium-ion' in str(b['rows']),isT('Battery current'),[T(('Parameter','Discharging','Charging'),('Lithium-ion movement','Anode → Cathode','Cathode → Anode'),('Electron movement','Anode → external circuit → cathode','External charging circuit drives electrons towards the anode'),('Energy conversion','Chemical → Electrical','Electrical → Chemical'),('Battery current',"Out of the cell's positive terminal","Into the cell's positive terminal"))])]
P23=[(lambda b:b['t'] in('bullet','para') and b['text'].startswith('Internal fault'),lambda b:b['t']=='para' and b['text'].startswith('These symptoms are not unique'),
  [T(('Internal fault','Physical mechanism','Possible vehicle or diagnostic evidence'),('Separator damage','Electrode contact or localised short circuit','Abnormal heating, voltage loss, safety-related DTCs'),('Electrolyte degradation','Chemical decomposition or loss of electrolyte','Increased impedance, reduced power or capacity'),('Electrode degradation','Loss of active material or structural damage','Reduced usable capacity, voltage deviation'),('Current-collector or tab defect','Poor internal electrical connection','Excessive voltage drop and local heating'),('Internal gas generation','Side reactions and electrolyte decomposition','Cell swelling, pressure increase'),('Lithium plating','Metallic lithium deposits on the anode under unsuitable charging conditions','Capacity loss, increased safety risk'),('Internal micro-short','Unintended conductive path inside the cell','Abnormal self-discharge or voltage decline')),
   dict(t='para',text='These symptoms are not unique to one failure mechanism. They must be confirmed through a structured diagnostic process and the manufacturer\'s approved test procedures.',pg=0)]),
 (lambda b:b['t']=='table' and b['rows'][0][0]=='Component',isT('Safety features'),[T(('Component','What you must remember'),('Cathode','Positive electrode during discharge; active material determines much of the cell chemistry'),('Anode','Negative electrode during discharge; commonly graphite-based'),('Electrolyte','Provides the internal lithium-ion conduction path'),('Separator','Prevents direct electrode contact while allowing ionic movement'),('Aluminium collector','Normally used on the cathode side'),('Copper collector','Normally used on the anode side'),('Binder','Holds electrode particles together'),('Conductive additive','Improves electronic conductivity within the electrode'),('Enclosure','Protects and contains the cell assembly'),('Safety features','Help manage abnormal pressure or electrical conditions, depending on design'))])]
def drop(bl,pred): return [b for b in bl if not pred(b)]
DROPT=lambda b:b.get('text','').startswith(('Professional Technician Training','Technician level:'))
def build_task1():
    F=[]
    def h1(n,t):
        x='%s  %s'%(n,t);h=Paragraph(esc(x),S['h1']);h._toc=(0,x);return [h,Spacer(1,3)]
    F+=h1('2.1','High-Voltage Battery Architecture')
    F.append(fig('b1-005-002','An open EV battery pack: battery modules, orange high-voltage cabling and busbars are visible.',maxh=185))
    F+=b1flows(drop(L21,DROPT),'2.1',EQ,{},patches=P21,textfix=TF,after={'A module contains multiple cells':[('b1-006-003','Battery pack with several modules connected by orange busbars and high-voltage cabling.')]})
    F.append(PageBreak())
    F+=h1('2.2','Lithium-Ion Electrochemistry')
    F+=b1flows(drop(L22,DROPT),'2.2',EQ,{},patches=P22,textfix=TF)
    F.append(PageBreak())
    F+=h1('2.3','Battery Cell Construction')
    F+=b1flows(drop(L23,DROPT),'2.3',EQ,{},patches=P23,textfix=TF)
    return F
if __name__=='__main__':
    class D(Doc): pass
    st=build_task1()
    d=Doc('/home/claude/build/m2_task1.pdf');d.build(st)
    print('figs',C.FIGN[0])
