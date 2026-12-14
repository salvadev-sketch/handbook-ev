"""Task 7: lessons 6.31-6.33, 6.38-6.40 + Book 2 8.3-8.5. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3, task4, task5, task6
def build_task7(): return build('module6/task7.md')
if __name__=='__main__':
    for t in(task1.build_task1,task2.build_task2,task3.build_task3,task4.build_task4,task5.build_task5,task6.build_task6): t()
    start=common.FIG[0]; Doc('task7_check.pdf').build(build_task7()); print('figures',start+1,'-',common.FIG[0])
