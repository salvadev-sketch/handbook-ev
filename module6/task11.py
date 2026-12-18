"""Task 11: lessons 6.54, 6.55, 6.57-6.60, 6.64 + Book 2 8.6, 8.7. Run via build.sh 11."""
import sys;sys.path.insert(0,'module6')
from common import *
import common, importlib
def build_task11(): return build('module6/task11.md')
if __name__=='__main__':
    for n in range(1,11):
        m=importlib.import_module('task%d'%n); getattr(m,'build_task%d'%n)()
    start=common.FIG[0]; Doc('task11_check.pdf').build(build_task11()); print('figures',start+1,'-',common.FIG[0])
