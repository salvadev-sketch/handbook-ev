import sys,re
sys.path.insert(0,'.')
from final import *
from reportlab.platypus.tableofcontents import TableOfContents
B2FIG={
 '3.1':{'It does not mean that 400 V':[('b1-005-001','An EV high-voltage battery pack with orange high-voltage cabling.')]},
 '3.7':{'H2:1.8.1':[('b1-262-013','Voltage drop in a faulty circuit: the supply side (hot side) and the return side (ground side) of a load, with a broken connection that causes a loss of voltage.')]},
 '3.8':{'H2:1.9.1':[('b1-226-006','Three-wire sensor connected to an ECU: supply voltage (VCC, +5 V or +12 V), signal wire (variable signal) and ground (0 V).')]},
 '3.12':{'H2:1.14.1':[('b1-262-014','Test or disconnection points (numbered) along a circuit containing a fuse box, switch or relay, solenoid and lamp, used to isolate an open or short circuit section by section.')]},
 '3.13':{'H2:1.16.4':[('b1-342-053','Vehicle low-voltage and high-voltage sections: VCU, ECU, storage battery, high/low-voltage regulator, inverter, PMSM and BMS with the power battery pack, linked by bus and busbar cables.')]},
}
def b2(k): return lesson_flows(LES[k],{},B2FIG.get(k))
def h1(n,title):
    t='%s  %s'%(n,title); h=Paragraph(esc(t),S['h1']); h._toc=(0,t); return [h,Spacer(1,3)]
def opening(spec): return [fig(spec[0],spec[1],spec[2] if len(spec)>2 else None)]
def build_all(out):
    seq=[]
    # 1.1
    f=h1('1.1',LES['3.1_t'])
    f+=b1flows(atom,'1.1',EQ1,{},rename=R_ATOM,after={'All matter is composed':[('b1-002-000','Model of the atom: nucleus (protons and neutrons) surrounded by electron shells.')]})
    f+=b2('3.1')
    f+=b1flows(rng,'1.1',EQ1,{},rename=R_RANGE)+b1flows(kir,'1.1',EQ1,{},rename=R_KIR)+b1flows(saf,'1.1',EQ1,{},rename=R_SAF)
    seq.append(f)
    for n,k in [('1.2','3.2'),('1.3','3.3'),('1.4','3.4'),('1.5','3.5')]: seq.append(h1(n,LES[k+'_t'])+b2(k))
    f=h1('1.6','Ground Circuits and Return Paths');f+=opening(('b1-224-005','Battery negative cable bonded to the vehicle body, the primary return path of a 12 V system (highlighted).'));f+=b1flows(G,'1.6',EQ8,{k:v for k,v in IM8.items() if k!=(224,0)},after=AF8);seq.append(f)
    for n,k in [('1.7','3.6'),('1.8','3.7'),('1.9','3.8'),('1.10','3.9'),('1.11','3.10'),('1.12','3.11')]: seq.append(h1(n,LES[k+'_t'])+b2(k))
    f=h1('1.13','Wiring, Connectors and Terminal Faults');f+=opening(OPEN12);f+=b1flows(WR,'1.13',EQ12,IM12);seq.append(f)
    seq.append(h1('1.14',LES['3.12_t'])+b2('3.12'))
    f15=h1('1.15','Intermittent Electrical Faults')+opening(OPEN11)
    interm=b1flows(IT,'1.15',EQ11,{k:v for k,v in IM11.items()})
    interm+=b1flows(KL,'1.15',{},{},rename={'15.':('h2','1.15.14  Key technical lessons')})
    extra=[x for x in INTERM_B2 if x['t'] in('h3','para','bullet','table')]
    i0=next(i for i,x in enumerate(extra) if x['t']=='h3' and x['text'].startswith('D.'));i1=next(i for i,x in enumerate(extra) if x['t']=='h3' and x['text'].startswith('E.'));i2=next(i for i,x in enumerate(extra) if x['t']=='h3' and x['text'].startswith('F.'))
    interm.append(P('1.15.15  Additional notes from the electrical-measurement lessons','h2'))
    interm+=lesson_flows(extra[i0:i1]+extra[i2:],{},None)
    seq.append(f15+interm)
    seq.append(h1('1.16',LES['3.13_t'])+b2('3.13'))
    seq.append(h1('1.17',LES['3.14_t'])+b2('3.14'))
    f=h1('1.18','Scan-Tool Integration with Electrical Diagnosis');f+=opening(OPEN13);f+=b1flows(SC,'1.18',{},{},shift=1);seq.append(f)
    seq.append(h1('1.19',LES['3.15_t'])+b2('3.15'))
    seq.append(h1('1.20','Workshop Diagnostic Cases')+b1flows(select(CS,'1. Introduction',None,drop=('14.',)),'1.20',EQ14,{}))
    st=[NextPageTemplate('full'),Spacer(1,150)]
    st.append(Paragraph('<font color="white" size="11">EV &amp; HYBRID MASTER TECHNICIAN HANDBOOK</font>',ParagraphStyle('c0',fontName='DV-B',leading=14)));st.append(Spacer(1,14))
    st.append(Paragraph('<font color="white" size="34">MODULE 1</font>',ParagraphStyle('c1',fontName='DV-B',leading=40)))
    st.append(Paragraph('<font color="white" size="22">Electrical Principles, Measurement &amp; Diagnosis</font>',ParagraphStyle('c2',fontName='DV',leading=28)))
    st.append(NextPageTemplate('two'));st.append(PageBreak())
    toc=TableOfContents();toc.levelStyles=[ParagraphStyle('t1',fontName='DV',fontSize=8.5,leading=13)];toc.dotsMinLevel=0
    st.append(Paragraph('Contents',S['h1']));st.append(toc);st.append(PageBreak())
    for f in seq: st+=f+[PageBreak()]
    Doc(out).multiBuild(st)
if __name__=='__main__':
    build_all('/home/claude/build/module1.pdf')
    print('figures',C.FIGN[0])
