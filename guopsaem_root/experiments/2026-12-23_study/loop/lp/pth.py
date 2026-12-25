"""pth.py 이름 [이상한도] : 아래가 다 풀렸는데 남은 자리를 '글자 누가 한도 수순(쉼표)'로 적는다 (lp/이름.pth). BASE 필요"""
import sys,pickle,os; sys.path[:0]=['.','lp','cross']; import eng,base
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); a=sys.argv[1]; mt=float(sys.argv[2]) if len(sys.argv)>2 else 0; B,root,par=base.load(f"lp/{os.environ['BASE']}.ck"); S=pickle.load(open(f'lp/{a}.state','rb')); OK=S['ok']
L=[x for x in S['live'] if x not in OK and all(z in OK for g,z in B[x][2]) and S['tr'].get(x,0)>=mt]; L.sort(key=lambda x:-S['tr'].get(x,0))
open(f'lp/{a}.pth','w').write('\n'.join(f"{e.S[B[x][0]]} {'우리' if B[x][1] else '상대'} {S['tr'].get(x,0)} {','.join(e.g[g][0] for g in base.path(par,x))}" for x in L)+'\n'); print(len(L))
