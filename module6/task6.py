"""Task 6: lessons 6.27-6.30, 6.41-6.42 + Book 2 8.2, 8.8. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3, task4, task5
def build_task6(): return build('module6/task6.md')
if __name__=='__main__':
    for t in(task1.build_task1,task2.build_task2,task3.build_task3,task4.build_task4,task5.build_task5): t()
    start=common.FIG[0]; Doc('task6_check.pdf').build(build_task6()); print('figures',start+1,'-',common.FIG[0])
