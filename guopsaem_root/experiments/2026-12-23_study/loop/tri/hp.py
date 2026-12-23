"""어려운 쌍 {회객,역첩}(선택권 상수판) 들여다보기: 1~3수 뒤 자리들의 값"""
import sys,itertools,collections; sys.path[:0]=['.','cross','tri']; from hub6 import *; from clo import closure
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; keep=sys.argv[1].split(','); T=float(sys.argv[2]); end=time.time()+T
st=[w for w in W if w not in M|{'꾼둑','둑슨'} and (w[0]!='면' or w[1:] in keep)]
val,A,R,G=closure(st,'면',99,{'꾼':'W','둑':'L'},ban='쩍'); D=[w for w in W if w not in A]; A=set(A)
C=Climb('./core','LIVE 300000',tt=6); C.vb=0
out=lambda s,u:[w for w in W if w in A and w not in u and (w[0]==s or w[0]==du(s))]
from rf import du
def val2(p,s,t): return C.ask(D+list(p),s,t)
def rep(p,s,t):
    o=[]
    for w in out(s,set(p)):
        if time.time()>end: o.append((w,'시간')); continue
        o.append((w,val2(list(p)+[w],w[-1],t)))
    return o
for f in keep:
    a='면'+f; r=rep([a],a[-1],3); print(a,'→ B의 답:',' '.join(f'{w}:{ {"L":"이김","W":"짐"}.get(v,v)}' for w,v in r),flush=True)
    for w,v in r:
        if v=='?':
            r2=rep([a,w],w[-1],1.5); print('   ',a,w,'→ A의 답:',' '.join(f'{x}:{ {"L":"A이김","W":"A짐"}.get(v2,v2)}' for x,v2 in r2),flush=True)
print('상자',C.L.nb)
