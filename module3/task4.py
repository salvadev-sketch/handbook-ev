import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib3
from lib3 import *
import lessons_g,lessons_h
def build(out='/home/claude/build/m3_task4.pdf'):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    FIGN[0]=22   # Tasks 1-3 used figures 1-22
    st=[]
    for fn in (lessons_g.lesson_3_14,lessons_g.lesson_3_15,lessons_h.lesson_3_16,lessons_h.lesson_3_17):
        st+=fn(); st.append(PageBreak())
    st.pop()
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 3 (Task 4 build)'
    d.build(fixbreaks(st)); return d
if __name__=='__main__':
    d=build(); print('pages',d.page,'figs',FIGN[0]-22)
