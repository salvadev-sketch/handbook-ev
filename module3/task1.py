import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3 import *
import lessons_a,lessons_b
def build(out='/home/claude/build/m3_task1.pdf'):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    st=[]
    for fn in (lessons_a.lesson_3_1,lessons_a.lesson_3_2,lessons_b.lesson_3_3,lessons_b.lesson_3_4):
        st+=fn(); st.append(PageBreak())
    st.pop()
    res=fixbreaks(st)
    d=Doc(out); d.title='EV & Hybrid Master Technician Handbook – Module 3 (Task 1 build)'
    d.build(res); return d
if __name__=='__main__':
    d=build(); print('pages',d.page,'figs',FIGN[0])
