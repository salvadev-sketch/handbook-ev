"""Task 9: lessons 6.44-6.49 + Book 2 9.11 (sensor DTC categories). Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2, task3, task4, task5, task6, task7, task8
def build_task9(): return build('module6/task9.md')
if __name__=='__main__':
    for t in(task1.build_task1,task2.build_task2,task3.build_task3,task4.build_task4,task5.build_task5,task6.build_task6,task7.build_task7,task8.build_task8): t()
    start=common.FIG[0]; Doc('task9_check.pdf').build(build_task9()); print('figures',start+1,'-',common.FIG[0])
