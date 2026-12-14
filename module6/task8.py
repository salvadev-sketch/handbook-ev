"""Task 8: lessons 6.34-6.37, 6.43 + Book 2 9.10. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3, task4, task5, task6, task7
def build_task8(): return build('module6/task8.md')
if __name__=='__main__':
    for t in(task1.build_task1,task2.build_task2,task3.build_task3,task4.build_task4,task5.build_task5,task6.build_task6,task7.build_task7): t()
    start=common.FIG[0]; Doc('task8_check.pdf').build(build_task8()); print('figures',start+1,'-',common.FIG[0])
