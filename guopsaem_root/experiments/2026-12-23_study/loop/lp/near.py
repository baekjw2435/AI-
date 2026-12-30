"""near.py 자리작업 자리 : 풀린 '상대@면' 자리 가운데 이 자리와 쓴 단어가 가장 적게 다른 것을 보인다"""
import sys,os,pickle,collections; sys.path[:0]=['.','lp','cross']; import base,eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
A,x=sys.argv[1],int(sys.argv[2]); B,root,par=base.load(f"lp/{os.environ['BASE']}.ck"); S=pickle.load(open(f'lp/{A}.state','rb')); OK=S['ok']; y=B[x][0]
C=lambda p:collections.Counter(p); P=C(base.path(par,x)); R=[]
for z in OK:
    if B[z][0]==y and B[z][1]==B[x][1] and z in OK and z!=x:
        Q=C(base.path(par,z)); a=Q-P; b=P-Q; R.append((sum(a.values())+sum(b.values()),z,[e.g[g][0]+(f'({len(e.g[g])})' if len(e.g[g])>1 else '') for g in a.elements()],[e.g[g][0] for g in b.elements()]))
R.sort(key=lambda r:(r[0],r[1])); print('live',len(S['live']),'ok',len(OK),'이 자리',B[x][0],e.S[B[x][0]],B[x][1],x in S['live'],collections.Counter(B[z][1] for z in S['live'] if B[z][0]==y)); print('풀린 같은 글자 자리',len(R)); [print(*r) for r in R[:25]]
