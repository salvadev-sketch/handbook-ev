"""Task 1: lessons 6.1–6.4 + Book 2 section 8.1. Run from the build folder."""
import sys;sys.path.insert(0,'module6')
from common import *
def build_task1(): return build('module6/task1.md')
if __name__=='__main__':
    Doc('task1_check.pdf').build(build_task1())
