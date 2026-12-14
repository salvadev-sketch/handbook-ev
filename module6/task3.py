"""Task 3: lessons 6.10, 6.13-6.16 + Book 2 6.10.5. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1, task2
def build_task3(): return build('module6/task3.md')
if __name__=='__main__':
    task1.build_task1(); task2.build_task2(); start=common.FIG[0]; Doc('task3_check.pdf').build(build_task3())
    print('figures',start+1,'-',common.FIG[0])
