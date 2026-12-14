import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib3
from lib3 import *
import lessons_c,lessons_d
def build(out='/home/claude/build/m3_task2.pdf'):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    FIGN[0]=7   # Task 1 used figures 1-7; assembly renumbers across the module
    st=[]
    for fn in (lessons_c.lesson_3_5,lessons_c.lesson_3_6,lessons_d.lesson_3_7,lessons_d.lesson_3_8):
        st+=fn(); st.append(PageBreak())
    st.pop()
    res=fixbreaks(st)
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 3 (Task 2 build)'
    d.build(res); return d
if __name__=='__main__':
    d=build(); print('pages',d.page,'figs',FIGN[0]-7)
