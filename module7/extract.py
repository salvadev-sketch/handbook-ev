"""Extract Book 2 Module 9 (PDF pages 683-857) into text/table items for Module 7.
Usage: python3 extract.py OUT.json FIRST LAST"""
import json,re,sys,os
import pdfplumber
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,'..','sources','Book2_EV_Hybrid_Master_Technician_Handbook.pdf')
SYM={'W':'Ω','m':'µ','D':'Δ','p':'π','w':'ω','q':'θ','f':'φ','h':'η','r':'ρ','t':'τ'}
def extract(first,last):
    out=[]
    pdf=pdfplumber.open(SRC)
    for pn in range(first,last+1):
        p=pdf.pages[pn-1]
        for ch in p.chars:
            if 'Symbol' in ch['fontname']: ch['text']=SYM.get(ch['text'],ch['text'])
        tabs=p.find_tables()
        boxes=[t.bbox for t in tabs]
        items=[]
        for l in p.extract_text_lines(layout=False,strip=True):
            mid=(l['top']+l['bottom'])/2
            if any(b[1]-1<=mid<=b[3]+1 and b[0]-2<=l['x0']<=b[2]+2 for b in boxes): continue
            c=l['chars'][0]; t=l['text'].replace('(cid:127)','•').strip()
            if re.fullmatch(r'\d{1,4}',t) and l['top']>740: continue
            items.append(dict(kind='line',pg=pn,x=round(l['x0']),top=l['top'],size=round(c['size'],1),bold='Bold' in c['fontname'],text=t))
        for t in tabs:
            rows=[[re.sub(r'\s+',' ',c or '').strip() for c in r] for r in t.extract()]
            items.append(dict(kind='table',pg=pn,top=t.bbox[1],rows=rows))
        out+=sorted(items,key=lambda i:i['top'])
        p.flush_cache()
    return out
if __name__=='__main__':
    json.dump(extract(int(sys.argv[2]),int(sys.argv[3])),open(sys.argv[1],'w'),ensure_ascii=False)
