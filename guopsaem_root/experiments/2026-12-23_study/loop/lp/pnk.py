import sys; sys.path[:0]=['lp','cross']; import pht; from pht import *; pht.EXE='lp/pn2'
for w in sys.argv[2:]:
    R=run('a형 '+w+' 쓰임',NM+G+[w],0,float(sys.argv[1]),[w[-1]],{},float(sys.argv[1])+20); print(R,flush=True)
