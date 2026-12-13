import pdfplumber,re,json,sys
import os
SRC=os.environ.get('B1_PDF',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'))
pdf=pdfplumber.open(SRC)
def fonts_of(cs): return {c['fontname'].split('+')[-1] for c in cs}
def parse(first,last):
    items=[]
    for pn in range(first,last+1):
        p=pdf.pages[pn-1]
        tabs=p.find_tables(); tb=[t.bbox for t in tabs]
        def intab(top,x): return any(b[1]-2<=top<=b[3]+2 and b[0]-2<=x<=b[2]+2 for b in tb)
        rows={}
        for c in p.chars:
            if intab(c['top'],c['x0']): continue
            rows.setdefault(round(((c['top']+c['bottom'])/2)/4),[]).append(c)
        for k in sorted(rows):
            cs=sorted(rows[k],key=lambda c:c['x0'])
            txt='';last_x=None
            for c in cs:
                t=c['text'].replace('(cid:127)','•')
                if last_x is not None and c['x0']-last_x>1.6 and not txt.endswith(' ') and t!=' ': txt+=' '
                txt+=t;last_x=c['x1']
            txt=txt.strip()
            if not txt: continue
            fn=sorted(fonts_of(cs))
            top=min(c['top'] for c in cs)
            if top<60 and re.match(r'^Module \d+ [–-]',txt): continue
            if top>790: continue
            size=round(cs[0]['size'],1)
            comic=any('Comic' in f for f in fn)
            items.append(dict(kind='line',pg=pn,top=top,x=round(cs[0]['x0']),size=size,bold=any('Bold' in f for f in fn),comic=comic,fonts=fn,text=txt,color=cs[0].get('non_stroking_color')))
        for t in tabs:
            items.append(dict(kind='table',pg=pn,top=t.bbox[1],rows=[[ (c or '').replace('\n',' ').strip() for c in r] for r in t.extract()]))
        for im in p.images:
            items.append(dict(kind='image',pg=pn,top=im['top'],bottom=im['bottom'],x0=im['x0'],x1=im['x1']))
    items.sort(key=lambda i:(i['pg'],i['top']))
    return items
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    it=parse(a,b)
    json.dump(it,open(f'b1_{a}_{b}.json','w'),ensure_ascii=False)
    from collections import Counter
    print(Counter((i.get('size'),i.get('bold'),tuple(i.get('fonts',[]))) for i in it if i['kind']=='line').most_common(10))
