"""Task 5: lessons 6.21-6.26. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3, task4
def build_task5(): return build('module6/task5.md')
if __name__=='__main__':
    task1.build_task1(); task2.build_task2(); task3.build_task3(); task4.build_task4(); start=common.FIG[0]; Doc('task5_check.pdf').build(build_task5())
    print('figures',start+1,'-',common.FIG[0])
