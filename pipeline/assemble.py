import json,re,sys
sys.path.insert(0,'.')
from gen import *
import fixsym
B=json.load(open('b2_blocks.json'))
# --- drop source artefacts
JUNK=re.compile(r'rsc-4/\S*|\S*\?purpose=fullsize\)?|\b[A-Za-z0-9_-]{28,}\b-?')
PLACEHOLDERS=[]
B2=[]
for b in B:
    if b['t']!='table':
        if 'image_group' in b['text']:
            PLACEHOLDERS.append((b['pg'],b['text'][:140])); continue
        b['text']=re.sub(r'\(\s*\)Δ','(Δ)',JUNK.sub('',b['text'])).strip()
        b['text']=re.sub(r'\s+',' ',b['text'])
        toks=b['text'].split()
        if b['t']=='para' and toks and len(toks)<=4 and all(len(t)>=8 and re.search(r'[a-z][A-Z]',t) and not re.search(r'\\|=',t) for t in toks): continue
        if not re.search(r'[A-Za-z0-9]',b['text']) : continue
        if re.fullmatch(r'Figure \d+',b['text']): continue
    B2.append(b)
B=B2
# --- pipe-text tables -> real tables
def pipe_rows(s):
    s=s.strip().lstrip('|').strip()
    if s.endswith('|'): s=s[:-1].strip()
    rows=[]
    for r in re.split(r'\s\|\s\|\s',s):
        cells=[c.strip() for c in r.strip().strip('|').split(' | ')]
        rows.append(cells)
    return rows
PT=[]
for b in B:
    if b['t']=='para' and b['text'].startswith('|'):
        rows=pipe_rows(b['text'])
        if PT and PT[-1]['t']=='table':
            PT[-1]['rows']+=rows
        else: PT.append(dict(t='table',rows=rows,pg=b['pg']))
    else: PT.append(b)
B=PT
# --- merge adjacent table fragments
M=[]
for b in B:
    if b['t']=='table' and M and M[-1]['t']=='table':
        rows=[r for r in b['rows'] if any(c.strip() for c in r)]
        if rows and rows[0]==M[-1]['rows'][0]: rows=rows[1:]
        M[-1]['rows']+=rows
    else:
        if b['t']=='table': b=dict(b,rows=[r for r in b['rows'] if any(c.strip() for c in r)])
        M.append(b)
B=M
# --- symbol repair
OVR={ (34,'= number of cells in series.'):['N_s','N_p'], (35,'= loaded terminal voltage.'):['V_{terminal}','V_{OC}','I','R_{internal}'],
 (37,'= instantaneous voltage.'):['v(t)','V_{peak}','f','t','\\phi'], (41,'= active power in watts.'):['P','V_L','I_L','PF'],
 (42,'= line-to-line voltage.'):['V_L','V_{ph}','I_L','I_{ph}'], (45,'= permittivity of the dielectric.'):['\\varepsilon','A','d'],
 (46,'= induced voltage across the inductor.'):['V_L','L','\\frac{di}{dt}'], (47,'= induced EMF in volts.'):['E','N','\\Phi','t'],
 (54,'= collector current.'):['I_C','I_B','\\beta'], (96,'= induced voltage.'):['V_L','L','\\frac{di}{dt}'],
 (101,'= accumulated charge.'):['Q','I(t)','t'], (103,'= change in terminal voltage.'):['\\Delta V','\\Delta I']}
auto={}
for i,b in enumerate(B):
    if b['t']=='bullet' and b['text'].startswith('=') and not B[i-1]['text'].startswith('='):
        j=i
        while j<len(B) and B[j]['t']=='bullet' and B[j]['text'].startswith('='): j+=1
        n=j-i; k=i-1; eqs=[]
        while k>0 and len(eqs)<4 and B[k]['t'] in('eq','para'):
            if B[k]['t']=='eq': eqs.insert(0,B[k]['text'])
            elif not B[k]['text'].startswith('Where') and len(B[k]['text'])>40: break
            k-=1
        vs=[]
        for e in eqs:
            for v in fixsym.varsof(e):
                if v not in vs: vs.append(v)
        key=(B[i]['pg'],B[i]['text'])
        sy=OVR.get(key, vs if len(vs)==n else None)
        if sy is None: print('UNRESOLVED',key,vs)
        else:
            for q in range(n): B[i+q]['sym']=sy[q]
SYMQ={'A. Voltage — electrical potential difference':'V','B. Current — movement of electric charge':'I','C. Resistance — opposition to current flow':'R',
 'A. Electrical power':'P','B. Electrical energy':'E','A. Frequency':'f','B. Period':'T','A. Definition of capacitance':'C','A. What is an inductor?':'L'}
cur=None
for b in B:
    if b['t'] in('h2','h3'): cur=b['text']
    if b['t']=='bullet' and b['text'].strip().startswith('Symbol') and b['text'].strip().rstrip()in('Symbol:',): b['text']='Symbol: <<S>>'+SYMQ.get(cur,'?')
FORM={'Voltage':'V=I\\times R','Current':'I=\\frac{V}{R}','Resistance':'R=\\frac{V}{I}','Power':'P=V\\times I','Power loss':'P_{loss}=I^2R','Energy':'E=P\\times t',
 'Series resistance':'R_T=R_1+R_2+R_3','Parallel resistance (two resistors)':'\\frac{1}{R_T}=\\frac{1}{R_1}+\\frac{1}{R_2}',
 'Frequency':'f=\\frac{1}{T}','Period':'T=\\frac{1}{f}','Synchronous speed':'n_s=\\frac{60f}{p}','Single-phase active power':'P=V\\times I',
 'Balanced three-phase active power':'P=\\sqrt{3}\\times V_L\\times I_L\\times PF','Complete cycle':'360^\\circ=2\\pi\\ \\mathrm{radians}','Three-phase separation':'120^\\circ',
 'Capacitance':'C=\\frac{Q}{V}','Parallel-plate capacitance':'C=\\frac{\\varepsilon A}{d}','Capacitor stored energy':'E=\\frac{1}{2}CV^2','RC time constant':'\\tau=RC',
 'Inductor voltage':'V_L=L\\frac{di}{dt}','Inductor stored energy':'E=\\frac{1}{2}LI^2',"Faraday's Law":'E=-N\\frac{d\\Phi}{dt}','Transformer turns ratio':'\\frac{V_P}{V_S}=\\frac{N_P}{N_S}',
 'BJT current gain':'I_C\\approx\\beta I_B','MOSFET conduction loss':'P_{cond}=I^2R_{DS(on)}','IGBT conduction loss approximation':'P_{cond}\\approx V_{CE(sat)}\\times I_C',
 'Switching frequency':'f_s=\\frac{1}{T_s}','Duty cycle':'D=\\frac{T_{ON}}{T}\\times100\\%','Ideal chopper average voltage':'V_{average}=D\\times V_{input}','Switching losses':'P_{sw}=f_s(E_{on}+E_{off})'}
REPL=lambda s:{'W':'Ω'}.get(s,s)
def cellfix(c):
    c=c.strip()
    return {'W':'Ω','Vn':'V (DC)','An':'A (DC)','V~':'V (AC)','A~':'A (AC)'}.get(c,c)
def inline(t):
    t=esc(t)
    t=re.sub(r'\(\s*\)','(Ω)',t) if 'resistance (' in t else t
    return t
def bullet_text(b):
    t=b['text']
    if t.startswith('Symbol: <<S>>'): return '<b>Symbol:</b> <i>'+esc(t[13:])+'</i>'
    if 'sym' in b:
        return ('<i>'+esc(b['sym'].replace('\\varepsilon','ε').replace('\\Delta ','Δ').replace('\\Phi','Φ').replace('\\phi','φ').replace('\\beta','β').replace('\\frac{di}{dt}','di/dt').replace('_{','<sub>').replace('}','</sub>').replace('_','<sub>')+'')+'</i> '+esc(t) ) if False else None
    return esc(t)

def symhtml(s):
    s=s.replace('\\varepsilon','ε').replace('\\Delta ','Δ').replace('\\Phi','Φ').replace('\\phi','φ').replace('\\beta','β').replace('\\rho','ρ').replace('\\tau','τ').replace('\\pi','π')
    s=s.replace('\\frac{di}{dt}','di/dt')
    s=re.sub(r'_\{([^}]*)\}',r'<sub>\1</sub>',s); s=re.sub(r'_([A-Za-z0-9])',r'<sub>\1</sub>',s)
    return '<i>'+s+'</i>'
def btxt(b):
    t=b['text']
    if t.startswith('Symbol: <<S>>'): return '<b>Symbol:</b> '+symhtml(t[13:])
    t=t.replace('resistance ( )','resistance (Ω)')
    if 'sym' in b and t.startswith('='): return symhtml(b['sym'])+' '+esc(t)
    return esc(t)
FIGF=None
def lesson_flows(blocks,renum,figs=None):
    figs=figs or {}
    F=[];i=0;n=len(blocks);pend=[]
    def hd(t):
        for old,new in renum.items():
            if t.startswith(old+' ') or t.startswith(old+'.'): return new+t[len(old):]
        return t
    while i<n:
        b=blocks[i];t=b['t']
        if t=='h1': i+=1;continue
        if t=='h2': F.append(P(esc(hd(b['text'])),'h2'))
        elif t=='h3': F.append(P(esc(hd(b['text'])),'h3'))
        elif t=='para' and re.match(r'^(Example|Worked example|Workshop case|Case)\b[^.]{0,70}$',b['text']) and len(b['text'])<80:
            F.append(P(esc(b['text']),'h3'))
        elif t=='para':
            txt=b['text']
            if re.fullmatch(r'(Where|Given|Required|Solution|Formula|Substitution|Calculation|Answer|Interpretation|Check|Example|Characteristics|Workshop example|Technician.s interpretation)[^.]{0,30}:',txt):
                F.append(P(esc(txt),'lab'))
            else: F.append(P(esc(txt)))
        elif t=='bullet': F.append(Paragraph(btxt(b),S['bul'],bulletText='•'))
        elif t=='eq':
            grp=eqflow(b['text'])
            j=i+1
            if j<n and blocks[j]['t']=='para' and blocks[j]['text'].startswith('Where'):
                grp.append(P('Where:','lab')); j+=1
                while j<n and blocks[j]['t']=='bullet' and blocks[j]['text'].startswith('='):
                    grp.append(Paragraph(btxt(blocks[j]),S['bul'],bulletText='•')); j+=1
                i=j-1
            F.append(KeepTogether(grp))
        elif t=='table':
            rows=b['rows']
            if rows and rows[0][:2]==['Parameter','Formula'] or (rows and len(rows[0])==2 and rows[0][1]=='Formula'):
                data=[rows[0]]
                for r in rows[1:]:
                    lab=r[0].strip()
                    data.append([lab, mathcell(FORM[lab]) if lab in FORM else r[1]])
                    if lab not in FORM: print('NO FORMULA FOR',lab)
                F+=tableflow(data,[(CW-4)*0.5,(CW-4)*0.5])
            else:
                rows=[[cellfix(c) for c in r] for r in rows]
                F+=tableflow(rows)
        # figure anchors
        key=b.get('text') or ''
        if t=='h2':
            for k,v in figs.items():
                if k.startswith('H2:') and key.startswith(k[3:]): pend.extend(v)
        elif t=='para' and pend:
            for sp in pend: F.append(FIGF(sp))
            pend=[]
        for k,v in figs.items():
            if not k.startswith('H2:') and t in('para','bullet') and key.startswith(k):
                for sp in v: F.append(FIGF(sp))
        i+=1
    return F
