import pdfplumber, json, re
import sys,os
SRC=os.environ.get('B2_PDF',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sources','Book2_EV_Hybrid_Master_Technician_Handbook.pdf'))
FIRST,LAST=int(sys.argv[1]),int(sys.argv[2])
SYM={'W':'Ω','m':'µ','a':'α','b':'β','r':'ρ','p':'π','f':'φ','t':'τ','D':'Δ','w':'ω','q':'θ','l':'λ','e':'ε','h':'η','³':'³'}
def wordtext(w):
    t=w['text']
    if 'Symbol' in w['fontname'] or 'Zapf' in w['fontname']:
        t=''.join(SYM.get(ch,ch) for ch in t)
    return t.replace('(cid:127)','•')
def fixom(t):
    t=re.sub(r'\(\s*\)Ω','(Ω)',t)
    t=re.sub(r'(\d)([kM])\.Ω',r'\1 \2Ω.',t)
    t=re.sub(r'/\.Ω','/Ω.',t)
    t=re.sub(r'([A-Za-z0-9])([.,;:])Ω',lambda m:m.group(1)+' Ω'+m.group(2),t)
    t=re.sub(r'(\s)([.,;:])Ω',lambda m:m.group(1)+'Ω'+m.group(2),t)
    t=re.sub(r'\)Ω',')Ω',t)
    t=re.sub(r'([kM]) Ω',r'\1Ω',t)
    t=re.sub(r'  +Ω',' Ω',t)
    t=re.sub(r'\(\s*Ω\s*\)','(Ω)',t)
    return t
pdf=pdfplumber.open(SRC)
out=[]
for pn in range(FIRST,LAST+1):
    p=pdf.pages[pn-1]
    for c in p.chars:
        if 'Symbol' in c['fontname'] and c['text'] in SYM: c['text']=SYM[c['text']]
    tabs=p.find_tables()
    tb=[t.bbox for t in tabs]
    def intab(top,x):
        return any(b[1]-2<=top<=b[3]+2 and b[0]-2<=x<=b[2]+2 for b in tb)
    chars=[c for c in p.chars if c['top']<790 and c['text'].strip()!='' or (c['top']<790 and c['text']==' ')]
    rows={};symch=[]
    for c in chars:
        if intab(c['top'],c['x0']): continue
        if 'Symbol' in c['fontname'] and c['text'] not in ('(cid:127)',): symch.append(c);continue
        rows.setdefault(round(((c['top']+c['bottom'])/2)/4),[]).append(c)
    for c in symch:
        cy=(c['top']+c['bottom'])/2
        best=min(rows,key=lambda k:abs(k*4-cy),default=None)
        if best is not None and abs(best*4-cy)<9: rows[best].append(c)
        else: rows.setdefault(round(cy/4),[]).append(c)
    items=[]
    for k in sorted(rows):
        cs=sorted(rows[k],key=lambda c:c['x0'])
        txt='';last=None
        for c in cs:
            t=c['text']
            if 'Symbol' in c['fontname'] or 'Zapf' in c['fontname']:
                t=SYM.get(t,t)
            t=t.replace('(cid:127)','•')
            if last is not None and c['x0']-last>1.4 and not txt.endswith(' ') and t!=' ': txt+=' '
            txt+=t; last=c['x1']
        txt=fixom(txt.strip())
        base=[c for c in cs if 'Symbol' not in c['fontname']] or cs
        c0=base[0]
        items.append(dict(kind='line',pg=pn,x=round(cs[0]['x0']),top=min(c['top'] for c in base),size=round(c0['size'],1),bold='Bold' in c0['fontname'],text=txt))
    for t in tabs:
        rows_=[[ fixom((c or '').replace('\n',' ').strip()) for c in r] for r in t.extract()]
        items.append(dict(kind='table',pg=pn,top=t.bbox[1],rows=rows_))
    items.sort(key=lambda i:i['top'])
    out+=[i for i in items if not (i['kind']=='line' and re.fullmatch(r'\d{1,3}',i['text']) and i['top']>740)]
json.dump(out,open('b2_items_%d_%d.json'%(FIRST,LAST),'w'),ensure_ascii=False,indent=0)
print(len(out))
