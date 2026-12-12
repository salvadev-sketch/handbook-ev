import re, hashlib, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams['mathtext.fontset']='dejavusans'
UNITS0=['kWh','Wh','kW','kV','mV','rpm','Hz','ms','Ah','mF','µF','V','A','W','J','F','s','C','H','T']
def clean(src):
    s=src.strip().replace('\\\\','\\')
    boxed=False
    m=re.fullmatch(r'\\boxed\{(.*)\}',s)
    if m: s=m.group(1); boxed=True
    s=re.sub(r'\\text\{([^}]*)\}',lambda m:'\\mathrm{'+m.group(1).replace(' ','\\ ')+'}',s).replace('\\quad','\\;\\;\\;')
    # roman units after numbers
    s=re.sub(r'(?<=\d)(kWh|Wh|kW|kV|mV|rpm|Hz|ms|Ah|mF|V|A|W|J|F|s|C)(?![A-Za-z{\\_^])',lambda m:r'\,\mathrm{'+m.group(1)+'}',s)
    s=re.sub(r'\((kWh|kW|Wh|h|W|V|A)\)',lambda m:'(\\mathrm{'+m.group(1)+'})',s)
    s=s.replace('\\rho\\frac{L}{A}','\\frac{\\rho L}{A}')
    s=s.replace('\\frac','\\dfrac').replace('\\dfrac{1}{2}','\\frac{1}{2}')
    s=re.sub(r'(?<=\d)\\Omega',r'\\,\\Omega',s)
    s=re.sub(r'(?<=\d)\^\\circ',r'^{\\circ}',s)
    return s,boxed
def split_eq(src):
    """Split a run-on source line into [(latex, boxed), ...]"""
    t=src.strip().replace('\\\\','\\')
    out=[];i=0
    pat=re.compile(r'\\boxed\{')
    pos=0
    while True:
        m=pat.search(t,pos)
        if not m:
            rest=t[pos:].strip()
            if rest: out.append((rest,False))
            break
        pre=t[pos:m.start()].strip()
        if pre: out.append((pre,False))
        d=1;j=m.end()
        while d and j<len(t):
            d+= (t[j]=='{')-(t[j]=='}'); j+=1
        out.append((t[m.end():j-1],True)); pos=j
    return out
RUN=re.compile(r'(?<=[0-9A-Za-z}])(?=(?:\\frac\{1\}\{R_T\}|(?:Ah_T|SoC_\{new\}|SoH|[A-Za-z](?:_\{[A-Za-z0-9()]+\}|_[A-Za-z0-9])?))=)')
def runon(t):
    cuts=[];
    for m in RUN.finditer(t):
        i=m.start()
        if i==0: continue
        tok=t[i]
        prev=t[i-1]
        if tok.islower() and not (prev.isdigit() or prev=='}'): continue
        if t[i-1]=='_' : continue
        if tok.isupper() and prev.islower(): continue
        if tok in 'WAVJF' and (prev.isdigit() or prev==',') and t[i+1:i+2]=='=': continue
        cuts.append(i)
    parts=[];last=0
    for c in cuts: parts.append(t[last:c]);last=c
    parts.append(t[last:])
    return [p.strip() for p in parts if p.strip()]
def split_eq2(src):
    out=[]
    for l,b in split_eq(src):
        ps=runon(l)
        for k,p in enumerate(ps): out.append((p,b and k==len(ps)-1))
    return out
def render(src,size=15):
    s,boxed=clean(src)
    key=hashlib.md5((s+str(size)).encode()).hexdigest()[:12]
    path=f'eq/{key}.png'
    if not os.path.exists(path):
        fig=plt.figure(figsize=(0.1,0.1))
        fig.text(0,0,f'${s}$',fontsize=size,color='#111111')
        fig.savefig(path,dpi=300,bbox_inches='tight',pad_inches=0.04,transparent=True)
        plt.close(fig)
    return path,boxed
if __name__=='__main__':
    for t in [r'V=\\frac{W}{Q}',r'\\boxed{V=I\\times R}',r'I=\\frac{12}{6}\\boxed{I=2A}',r'\\frac{1}{R_T}=\\frac{1}{6}+\\frac{2}{6} =\\frac{3}{6}',r'P_{loss}=20^2\\times0.05',r'\\boxed{n_s=\\frac{60f}{p}}',r'R=\\rho\\frac{L}{A}']:
        print(t,render(t))
