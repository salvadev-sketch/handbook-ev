import json,re
GREEK={'rho','varepsilon','tau','phi','Phi','mu','omega','theta','Delta','eta','lambda','pi'}
def varsof(latex):
    s=latex.replace('\\\\','\\')
    s=re.sub(r'\\(boxed|frac|times|quad|sqrt|sin|cos|text|mathrm|left|right|circ|approx|ln|exp)','  ',s)
    toks=re.findall(r'\\([A-Za-z]+)|([A-Za-z](?:_\{[^}]*\}|_[A-Za-z0-9])?)',s)
    out=[]
    for g,v in toks:
        t=('\\'+g) if g else v
        if g and g not in GREEK: continue
        if t not in out: out.append(t)
    return out
if __name__=='__main__':
    B=json.load(open('b2_blocks.json'))
    for i,b in enumerate(B):
        if b['t']=='bullet' and b['text'].startswith('=') and not B[i-1]['text'].startswith('='):
            j=i
            while j<len(B) and B[j]['t']=='bullet' and B[j]['text'].startswith('='): j+=1
            n=j-i
            k=i-1
            while k>0 and not B[k]['t']=='eq': k-=1
            eqs=[];m=k
            while m>0 and B[m]['t'] in('eq','para') and len(eqs)<4:
                if B[m]['t']=='eq': eqs.insert(0,B[m]['text'])
                elif not B[m]['text'].startswith(('Where','Important','For ','The ')) and len(B[m]['text'])>40: break
                m-=1
            vs=[]
            for e in eqs:
                for v in varsof(e):
                    if v not in vs: vs.append(v)
            flag='OK ' if len(vs)==n else 'BAD'
            print(flag,B[i]['pg'],n,vs,'|',[B[x]['text'][:28] for x in range(i,j)])
