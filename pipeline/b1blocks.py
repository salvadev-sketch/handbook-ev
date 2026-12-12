import json,re
JUNK=re.compile(r'rattibha\.com|^E\.\d+ — .*(complete|Completed)\.?$|^Figure \d+$',re.I)
def build(items):
    B=[];prev=None;eqrun=[]
    def flush():
        nonlocal eqrun,prev
        if eqrun:
            B.append(dict(t='eqrun',lines=[x['text'] for x in eqrun],pg=eqrun[0]['pg'],top=eqrun[0]['top']));eqrun=[];prev=None
    for it in items:
        if it['kind']=='image':
            flush();B.append(dict(t='image',pg=it['pg'],top=it['top'],bottom=it['bottom'],x0=it['x0'],x1=it['x1']));prev=None;continue
        if it['kind']=='table':
            flush();B.append(dict(t='table',rows=it['rows'],pg=it['pg'],top=it['top']));prev=None;continue
        s=it['text']
        if JUNK.search(s): continue
        iseq=any('Liberation' in y for y in it['fonts']) and not any('Comic' in y for y in it['fonts'])
        if iseq: eqrun.append(it);continue
        flush()
        if it['size']>=17 and it['bold']: B.append(dict(t='h1',text=s,pg=it['pg']));prev=None;continue
        if it['size']>=12.5 and it['bold']: B.append(dict(t='h2',text=s,pg=it['pg']));prev=None;continue
        if it['size']>=10.5 and it['bold']: B.append(dict(t='h3',text=s,pg=it['pg']));prev=None;continue
        if s.startswith('•') and s[1:].strip()[:1].islower() and not s[1:].strip().startswith('represents') and prev and prev['t'] in('para','bullet','num'):
            prev['text']+=' '+s[1:].strip();continue
        if s.startswith('•'): B.append(dict(t='bullet',text=s[1:].strip(),pg=it['pg'],top=it['top']));prev=B[-1];continue
        if re.match(r'^\d+\.\s',s) and 'Helvetica' in it['fonts'] or (re.match(r'^\d+\.\s',s) and it['size']==10.0):
            B.append(dict(t='num',text=s,pg=it['pg'],top=it['top']));prev=B[-1];continue
        if prev and prev['t'] in('para','bullet','num') and ((it['pg']==prev['pg'] and 0<it['top']-prev['top']<=15.5) or (it['pg']!=prev['pg'] and prev['text'][-1:] not in '.:?!)' and s[:1].islower())):
            prev['text']+=' '+s;prev['top']=it['top'];prev['pg']=it['pg'];continue
        if s[:1].islower() and prev and prev['t'] in('bullet','para','num') and prev['pg']==it['pg'] and prev['text'][-1:] not in '.:?!)' and 0<it['top']-prev['top']<=45:
            prev['text']+=' '+s;prev['top']=it['top'];continue
        B.append(dict(t='para',text=s,pg=it['pg'],top=it['top']));prev=B[-1]
    flush()
    return B
def dump(f,maxc=999999):
    B=build(json.load(open(f)));out=[]
    for b in B:
        t=b['t']
        if t in('h1','h2','h3'): out.append('\n## '+b['text'])
        elif t=='eqrun': out.append('   [EQ p%d] '%b['pg']+' ¦ '.join(b['lines']))
        elif t=='image': out.append('   [IMG p%d y%d-%d]'%(b['pg'],b['top'],b['bottom']))
        elif t=='table': out.append('   [TABLE p%d] '%b['pg']+' // '.join(' | '.join(r) for r in b['rows'])[:600])
        elif t=='bullet': out.append(' - '+b['text'])
        elif t=='num': out.append(' # '+b['text'])
        else: out.append(b['text'])
    return '\n'.join(out)[:maxc]
if __name__=='__main__':
    import sys;print(dump(sys.argv[1]))
