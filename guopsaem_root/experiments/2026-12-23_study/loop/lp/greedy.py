"""A가 다시 써도 되게 봐줘도 B가 계속 이기는 '출발 글자'를 하나씩 늘린다"""
import sys,time,random; sys.path[:0]=['lp']; from rl import *
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); B=board(); A=B[3]; F1=[w for w in W if w in A and w[0]=='면']; tests=[x.split('+') for x in sys.argv[3].split(',')]
srcs=lambda w:[s for s in B[0] if s==w[0] or du(s)==w[0]]
def ok(XA,t):
    R=Rel(B,None,XA,20); r=True
    for p in tests:
        Y=['면'+x for x in p]
        if R.askb([w for w in F1 if w not in Y],'면',0,t)!='B승': r=False; break
    R.p.stdin.close(); R.p.wait(); return r
XA=set(A); t0=time.time(); print('모두 정확히 세면',ok(XA,8),'%.1f초'%(time.time()-t0),flush=True); G=collections.defaultdict(set)
for w in A: G[(w[0],w[-1])].add(w)
ks=[k for k in G if k[0]!='면' and k[0]!=k[1]]; random.shuffle(ks); ks.sort(key=lambda k:-len(G[k])); free=[]
i=0; blk=16
while i<len(ks) and time.time()-t0<T:
    ch=ks[i:i+blk]; X2=XA-set().union(*[G[k] for k in ch])
    if ok(X2,2.5): XA=X2; free+=ch; i+=blk; blk=min(32,blk*2)
    elif blk>1: blk=max(1,blk//4)
    else: i+=1; blk=2
print('본 묶음',i,'/',len(ks),'봐줘도 되는 묶음',len(free),'정확히 세야 하는 단어',len(XA),'/',len(A),'%.0f초'%(time.time()-t0)); print('세야 하는 것(본 것 가운데):',' '.join(sorted(a+b for a,b in ks[:i] if (a,b) not in free)))
import json; json.dump([list(k) for k in free],open(f'lp/free_{sys.argv[1]}.json','w'),ensure_ascii=False)
