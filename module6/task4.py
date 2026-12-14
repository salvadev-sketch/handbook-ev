"""Task 4: lessons 6.17-6.20 + Book 2 section 9.9. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3
def build_task4(): return build('module6/task4.md')
if __name__=='__main__':
    task1.build_task1(); task2.build_task2(); task3.build_task3(); start=common.FIG[0]; Doc('task4_check.pdf').build(build_task4())
    print('figures',start+1,'-',common.FIG[0])
