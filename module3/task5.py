import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib3
from lib3 import *
import lessons_g as L
def build(out='/home/claude/build/m3_task5.pdf'):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    FIGN[0]=28   # Tasks 1-4 used figures 1-28
    st=[]
    for fn in (L.lesson_3_18,L.lesson_3_19,L.lesson_3_20,L.lesson_3_21):
        st+=fn(); st.append(CondPageBreak(230))
    st.pop()
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 3 (Task 5 build)'
    d.build(fixbreaks(st)); return d
if __name__=='__main__':
    d=build(); print('pages',d.page,'figs',FIGN[0]-28)
