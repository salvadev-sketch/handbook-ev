import re,json,sys
sys.path.insert(0,'.')
from gen import *
import b1blocks
from PIL import Image as PI
IMGDIR='/home/claude/src/img/'
FIGN=[0]
USED=set()
BIG={'b1-229-008','b1-285-026','b1-231-009','b1-262-013','b1-342-053','b1-287-027','b1-262-014','b1-278-022','b1-274-018','b1-296-038','b1-297-039','b1-298-040','b1-299-041','b1-233-010'}
def fig(fname,cap,crop=None,maxh=None):
    maxh=maxh or (250 if fname in BIG else 175)
    if fname in USED: raise Exception('DUP IMAGE '+fname)
    USED.add(fname)
    FIGN[0]+=1
    import os as _os
    p=fname if fname.startswith('/') else IMGDIR+fname+'.png'
    if not _os.path.exists(p): p='/home/claude/src/img2/'+fname+'.png'
    if crop:
        im=PI.open(p).convert('RGB');w,h=im.size
        im=im.crop((0,int(h*crop[0]),w,int(h*crop[1])));p='/home/claude/build/crop_'+fname+'.png';im.save(p)
    return figure(p,'<b>Figure %d.</b> %s'%(FIGN[0],cap),maxh=maxh)
DOM=re.compile(r'^[a-z0-9-]+(\.[a-z0-9-]+)+$')
NARR=re.compile(r'^(This lesson will|We will |Level:|Focus:|Training approach:|Final lesson of|Electric & Hybrid Vehicle Electrical Principles)')
def callout(text):
    t=Table([[Paragraph('<b>'+esc(text)+'</b>',ParagraphStyle('co',parent=S['body'],fontSize=7.6,leading=10,spaceAfter=0))]],colWidths=[CW-4])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FFF4E5')),('LINEBEFORE',(0,0),(0,-1),2.2,ORANGE),('LEFTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
    return [t,Spacer(1,4)]
def select(blocks,start,end=None,drop=()):
    i0=next(i for i,b in enumerate(blocks) if b.get('text','').startswith(start))
    out=[];skip=False
    for b in blocks[i0:]:
        if end and b.get('text','').startswith(end) and b['t'] in('h1','h2'): break
        if b['t'] in('h1','h2'):
            skip=any(b['text'].startswith(d) for d in drop)
        if not skip: out.append(b)
    return out
CALL=('Important','Workshop relevance','Technician insight',"Technician's point",'Failure implications','Why this matters','Possible conclusion','Critical workshop safety','Key engineering result','Separator failure','Do not confuse','Technician','Why ','Warning','Safety','Note')
def fix_wrapped(rows):
    out=[]
    for r in rows:
        r=[x.strip() for x in r]
        first=r[0] if r else ''
        cont=(first=='' or first[0].islower()) and out and len(out)>=1
        if cont and any(r):
            prev=out[-1]
            for k in range(min(len(prev),len(r))):
                if r[k]: prev[k]=(prev[k]+' '+r[k]).strip()
        else: out.append(list(r))
    return out
INCOMPLETE=re.compile(r'\b(and|or|of|to|the|in|a|an|with|by|for|from|at|on|as|than|within|between|under|without|when|where|that|which|during|excessive|potentially|abnormal|possible|local|uneven|incorrect|internal|external|reduced|increased|poor|may|can|be|is|are|not|its|their|more|less|very)$',re.I)
def auto_spill(blocks):
    out=[];i=0
    while i<len(blocks):
        b=blocks[i]
        if b['t']=='table' and i+1<len(blocks) and blocks[i+1]['t']=='para' and len(blocks[i+1]['text'])<32 and blocks[i+1]['text'][:1].islower() and not (i+2<len(blocks) and blocks[i+2]['t']=='bullet'):
            rows=[list(r) for r in b['rows']];last=rows[-1]
            cand=[k for k,x in enumerate(last) if x and INCOMPLETE.search(x.strip())]
            k=cand[-1] if len(cand)==1 else (cand[0] if cand and last[0] and INCOMPLETE.search(last[0].strip()) else max(k for k,x in enumerate(last) if x))
            last[k]=(last[k]+' '+blocks[i+1]['text']).strip()
            out.append(dict(b,rows=rows));i+=2;continue
        out.append(b);i+=1
    return out
def merge_tables(blocks):
    out=[]
    for b in blocks:
        if b['t']=='table' and out and out[-1]['t']=='table':
            rows=[r for r in b['rows'] if any(x.strip() for x in r)]
            if rows and rows[0]==out[-1]['rows'][0]: rows=rows[1:]
            out[-1]=dict(out[-1],rows=out[-1]['rows']+rows)
        else: out.append(b)
    out=[dict(b,rows=fix_wrapped(b['rows'])) if b['t']=='table' else b for b in out]
    return out
def apply_patches(blocks,patches):
    for n_,(ps,pe,new) in enumerate(patches):
        i=next((k for k,b in enumerate(blocks) if ps(b)),None)
        if i is None: print('PATCH START NOT FOUND',n_,[x.get('rows',[[None]])[0][:1] if isinstance(new,list) and x['t']=='table' else '' for x in new][:1]); continue
        j=next((k for k in range(i,len(blocks)) if pe(blocks[k])),None)
        if j is None: print('PATCH END NOT FOUND',n_,[x.get('rows',[[None]])[0][:2] for x in new if x['t']=='table'][:1]); continue
        if callable(new): new=new(blocks[i:j+1])
        blocks=blocks[:i]+new+blocks[j+1:]
    return blocks
def rich(t):
    return Paragraph(t[1:],S['bul'],bulletText='•') if t.startswith('§') else None
SUBP=re.compile(r'^([QVPRINET]|SoC|SoH)\s?(remaining|reference|measured|loaded|loss|total|cell|pack|drop|effective|DC|AC|nominal|charger|vehicle|battery|mechanical|electrical|requested|permitted|discharge|charge|new|initial|error|original|current|OCV|terminal)\s*=\s*(.*)$')
def symfix(t):
    t=re.sub(r'\x00?\[?image_group\]?\x00?\s*\{.*?num_per_query[^}]*\}\x00?','',t,flags=re.S)
    t=t.replace('\x00','')
    t=re.sub(r'\s*< ?br ?>\s*',' ',t).strip()
    m=SUBP.match(t)
    if m and not t.startswith('§'):
        return '§<i>%s</i><sub>%s</sub> = %s'%(m.group(1),m.group(2),esc(m.group(3)))
    return t
def b1flows(blocks,L,eqmap,imgs,pre=None,rename=None,after=None,shift=0,patches=None,textfix=None,autospill=False):
    """blocks: selected b1 blocks; L: lesson number string like '1.6'; eqmap: dict joined->list latex or None to drop;
       imgs: dict (pg,ordinal)->(file,caption[,crop]) ; ordinal counts images on that page in selection."""
    blocks=merge_tables(apply_patches(blocks,patches or []))
    if autospill: blocks=auto_spill(blocks)
    if textfix:
        for b in blocks:
            if b['t'] in('para','bullet'):
                for k,v in textfix.items():
                    if re.sub(r'\s+',' ',b['text']).startswith(k): b['text']=v;break
    mm=[]
    for b in blocks:
        if b['t']=='bullet' and b['text'][:1].islower() and mm and mm[-1]['t'] in('para','num') and b['text'].strip()[:11]!='represents ':
            mm[-1]=dict(mm[-1],text=mm[-1]['text']+' '+b['text'])
        else: mm.append(b)
    blocks=mm
    for b in blocks:
        if b['t'] in('para','bullet'): b['text']=symfix(b['text'])
    blocks=[b for b in blocks if not (b['t'] in('para','bullet') and not b['text'].strip())]
    n=len(blocks);F=[];i=0;imgcount={};missing=[]
    while i<n:
        b=blocks[i];t=b['t']
        if t=='h1': i+=1;continue
        if t in('h2','h3') and rename:
            hit=next((v for k,v in rename.items() if b['text'].startswith(k)),None)
            if hit is not None:
                if hit: F.append(P(esc(hit[1]),hit[0]))
                i+=1;continue
        if t=='h2':
            m=re.match(r'^(\d+)\.\s+(.*)',b['text'])
            if m: F.append(P(esc('%s.%d  %s'%(L,int(m.group(1))-shift,m.group(2))),'h2'))
            else: F.append(P(esc(b['text']),'h3'))
        elif t=='h3':
            m=re.match(r'^(\d+)\.(\d+)\s+(.*)',b['text'])
            if m: F.append(P(esc('%s.%d.%s  %s'%(L,int(m.group(1))-shift,m.group(2),m.group(3))),'h3'))
            elif re.match(r'^Step \d',b['text']):
                tt=b['text']
                if i+1<n and blocks[i+1]['t']=='para' and blocks[i+1]['text'][:1].islower() and len(blocks[i+1]['text'])<45:
                    tt+=' '+blocks[i+1]['text'];i+=1
                F.append(P(esc(tt),'h3'))
            else:
                txt=b['text'];j=i+1
                while j<n and blocks[j]['t']=='h3' and not re.match(r'^\d+\.\d+\s',blocks[j]['text']) and blocks[j]['pg']-b['pg']<=1 and len(txt)<400 and len(txt)>=55 and txt[-1:] not in '.:?' and not blocks[j]['text'].startswith('Step ') and ': ' not in blocks[j]['text'][:45]:
                    txt+=' '+blocks[j]['text'];j+=1
                while j<n and blocks[j]['t'] in('bullet','para') and blocks[j]['text'][:1].islower() and (blocks[j]['t']=='bullet' or len(blocks[j]['text'])<200): txt+=' '+blocks[j]['text'];j+=1
                lab=txt.split(': ',1)[0] if ': ' in txt[:50] else None
                if lab and not txt.startswith(CALL):
                    F.append(Paragraph('<b>'+esc(lab)+':</b> '+esc(txt.split(': ',1)[1]),S['bul'],bulletText='•'));i=j-1;i+=1;continue
                if len(txt)<48 and txt.rstrip().endswith(':') or len(txt)<70 and ':' not in txt and not txt.endswith('.'):
                    F.append(P(esc(txt),'h3'))
                else:
                    if j<n and blocks[j]['t']=='para' and blocks[j]['text'][:1].islower() and txt[-1:] not in '.!?:':
                        txt+=' '+blocks[j]['text'];j+=1
                    F+=callout(txt)
                i=j-1
        elif t in('para','num'):
            txt=b['text']
            if DOM.match(txt) or NARR.match(txt) or re.match(r'^E\.\d+ (Complete|complete)',txt): i+=1;continue
            if txt.strip()=='Plain text': i+=1;continue
            if txt.startswith('Plain text ') or ' | v ' in txt:
                txt=txt.replace('Plain text ','',1) if txt.startswith('Plain text ') else txt
                txt=txt.replace(' | v ',' → ').replace(' | ',' → ')
                F+=callout(txt) if False else [Paragraph('<b>'+esc(txt)+'</b>',ParagraphStyle('fl',parent=S['body'],fontSize=7.2,leftIndent=8))]
            elif re.match(r'^\d+\.\s',txt) and re.search(r'\s\d+\.\s+[A-Z]',txt):
                items=re.split(r'\s+(?=\d+\.\s+[A-Z])',txt)
                for it in items:
                    mm=re.match(r'^(\d+)\.\s+(.*)',it)
                    F.append(Paragraph(esc(mm.group(2)) if mm else esc(it),S['bul'],bulletText=(mm.group(1)+'.') if mm else '•'))
            else:
                if len(txt)<4: i+=1;continue
                if txt.startswith('- '):
                    F.append(Paragraph(esc(txt[2:]),S['bul'],bulletText='•'));i+=1;continue
                F.append(P(txt[1:]) if txt.startswith('§') else P(esc(txt)))
                if after:
                    for k,specs in after.items():
                        if txt.startswith(k):
                            for sp in specs: F.append(fig(sp[0],sp[1],sp[2] if len(sp)>2 else None))
        elif t=='bullet': F.append(rich(b['text']) or Paragraph(esc(b['text']),S['bul'],bulletText='•'))
        elif t=='table':
            rows=[r for r in b['rows'] if any(c.strip() for c in r)]
            F+=tableflow(rows)
        elif t=='figure':
            F.append(fig(b['spec'][0],b['spec'][1]))
        elif t=='ftable':
            data=[b['rows'][0]]+[[r[0],mathcell(r[1])] for r in b['rows'][1:]]
            F+=tableflow(data,[(CW-4)*0.45,(CW-4)*0.55])
        elif t=='eqrun':
            key=' ¦ '.join(b['lines'])
            if key in eqmap:
                lst=eqmap[key]
                if lst:
                    parts=[]
                    for l in lst: parts+=eqflow(l)
                    F.append(KeepTogether(parts))
            else:
                missing.append((b['pg'],key)); F.append(P('<font color="red">[EQ?] '+esc(key)+'</font>'))
        elif t=='image':
            pg=b['pg'];k=imgcount.get(pg,0);imgcount[pg]=k+1
            spec=imgs.get((pg,k))
            if spec:
                F.append(fig(spec[0],spec[1],spec[2] if len(spec)>2 else None))
            else: print('UNMAPPED IMAGE',pg,k)
        i+=1
    for m in missing: print('MISSING EQ',m)
    G=[];k=0
    while k<len(F):
        f=F[k]
        if isinstance(f,Paragraph) and f.style.name in('h2','h3') and k+1<len(F):
            G.append(KeepTogether([f,F[k+1]]));k+=2
        else: G.append(f);k+=1
    return G
