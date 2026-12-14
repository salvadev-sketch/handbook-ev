"""Task 2: lessons 6.5, 6.6, 6.7, 6.9 (Book 1 pp 2166-2214). Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, task1
def build_task2(): return build('module6/task2.md')
if __name__=='__main__':
    task1.build_task1(); start=common.FIG[0]; Doc('task2_check.pdf').build(build_task2())
    print('figures',start+1,'-',common.FIG[0])
