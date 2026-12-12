import json,re
def build(items):
    B=[];prev=None
    for it in items:
        if it['kind']=='table':
            B.append(dict(t='table',rows=it['rows'],pg=it['pg']));prev=None;continue
        s=it['text']
        if not s: continue
        if it['size']>=16: B.append(dict(t='h1',text=s,pg=it['pg']));prev=None;continue
        if it['bold'] and it['size']>=11: 
            B.append(dict(t='h2' if re.match(r'^\d+\.\d+\.\d+',s) else 'h3',text=s,pg=it['pg']));prev=None;continue
        if s.startswith('•'):
            B.append(dict(t='bullet',text=s[1:].strip(),pg=it['pg'],x=it['x'],top=it['top']));prev=B[-1];continue
        if '\\\\' in s or re.fullmatch(r'[^ ]+=[^ ]+',s):
            B.append(dict(t='eq',text=s,pg=it['pg']));prev=None;continue
        # paragraph / continuation
        if prev and prev['t'] in('para','bullet') and ((it['pg']==prev['pg'] and 0<it['top']-prev['top']<=13.5) or (it['pg']!=prev['pg'] and prev['text'][-1:] not in '.:?!)' and s[:1].islower())):
            prev['text']+=' '+s;prev['top']=it['top'];prev['pg']=it['pg'];continue
        B.append(dict(t='para',text=s,pg=it['pg'],x=it['x'],top=it['top']));prev=B[-1]
    return B
if __name__=='__main__':
    B=build(json.load(open('b2_items.json')))
    json.dump(B,open('b2_blocks.json','w'),ensure_ascii=False)
    from collections import Counter;print(Counter(b['t'] for b in B))
    for i,b in enumerate(B):
        if b['t']=='bullet' and (b['text'].startswith('=') or b['text'].endswith('Symbol:') or b['text'] in('Symbol:','Symbol: ')):
            print(i,b['pg'],b['text'][:60])
