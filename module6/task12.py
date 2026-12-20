"""Task 12: lessons 6.56, 6.61-6.63, 6.65-6.69. Run via build.sh 12."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, importlib
def build_task12(): return build('module6/task12.md')
if __name__=='__main__':
    for n in range(1,12):
        m=importlib.import_module('task%d'%n); getattr(m,'build_task%d'%n)()
    start=common.FIG[0]; Doc('task12_check.pdf').build(build_task12()); print('figures',start+1,'-',common.FIG[0])
