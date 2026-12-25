"""ctx.py 이름 : 남은 자리 가운데 '아래가 다 풀린 우리@꽝'의 수순을 적는다 (lp/이름.ctx, 한 줄이 한 자리: 묶음 대표 단어 쉼표)"""
import sys,pickle,os; sys.path[:0]=['.','lp','cross']; import eng,base
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); a=sys.argv[1]; bn=os.environ['BASE']; B,root,par=base.load(f'lp/{bn}.ck'); S=pickle.load(open(f'lp/{a}.state','rb')); OK=S['ok']
L=[x for x in S['live'] if x not in OK and B[x][1]==1 and e.S[B[x][0]]=='꽝']; L.sort(key=lambda x:len(base.path(par,x)))
open(f'lp/{a}.ctx','w').write('\n'.join(','.join(e.g[g][0] for g in base.path(par,x)) for x in L)+'\n')
for i,x in enumerate(L): print(i,S['tr'].get(x,0),' '.join(e.g[g][0] for g in base.path(par,x))[:190])
