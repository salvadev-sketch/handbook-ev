import json,sys,re
import blocks
def dump(f):
    B=blocks.build(json.load(open(f)));out=[]
    for b in B:
        t=b['t']
        if t in('h1','h2','h3'): out.append('\n## '+b['text'])
        elif t=='table': out.append('   [TABLE p%d] '%b['pg']+' // '.join(' | '.join(r) for r in b['rows'])[:700])
        elif t=='bullet': out.append(' - '+b['text'])
        elif t=='eq': out.append('   [EQ p%d] '%b['pg']+b['text'])
        else: out.append(b['text'])
    return '\n'.join(out)
if __name__=='__main__': print(dump(sys.argv[1]))
