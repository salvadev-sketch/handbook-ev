import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib3
from lib3 import *
import lessons_e as L
def build(out='/home/claude/build/m3_task3.pdf'):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    FIGN[0]=16   # Tasks 1-2 used figures 1-16
    st=[]
    for fn in (L.lesson_3_9,L.lesson_3_10,L.lesson_3_11,L.lesson_3_12,L.lesson_3_13):
        st+=fn(); st.append(CondPageBreak(230))
    st.pop()
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 3 (Task 3 build)'
    d.build(fixbreaks(st)); return d
if __name__=='__main__':
    d=build(); print('pages',d.page,'figs',FIGN[0]-16)
