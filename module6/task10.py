"""Task 10: lessons 6.50-6.53. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3, task4, task5, task6, task7, task8, task9
def build_task10(): return build('module6/task10.md')
if __name__=='__main__':
    for t in(task1.build_task1,task2.build_task2,task3.build_task3,task4.build_task4,task5.build_task5,task6.build_task6,task7.build_task7,task8.build_task8,task9.build_task9): t()
    start=common.FIG[0]; Doc('task10_check.pdf').build(build_task10()); print('figures',start+1,'-',common.FIG[0])
