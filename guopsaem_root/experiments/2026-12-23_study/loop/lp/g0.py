"""면을 뺀 판 G0(면으로 가는 단어는 모두 지는 수라고 놓음): 닫힘, 핵심 크기, 각 글자의 값(고리 모두 남음)"""
import sys,time; sys.path[:0]=['lp','cross']; from exp import *
Sy,ix,g,A=board(); ex=collections.defaultdict(list)
for k,L in g:
    for i in k[0]:
        if Sy[k[1]]!='면' and Sy[i]!='면': ex[Sy[i]].append((Sy[k[1]],L))
def clo(loopW):
    val={'면':'W'}; 
    if loopW: val.update({s:'W' for s in Sy if any(t==s for t,L in ex[s])})
    ch=True
    while ch:
        ch=False
        for s in Sy:
            if s in val: continue
            if any(val.get(t)=='L' for t,L in ex[s]): val[s]='W'; ch=True
            elif all(val.get(t)=='W' for t,L in ex[s]): val[s]='L'; ch=True
    return val
for lw in (0,1):
    val=clo(lw); un=[s for s in Sy if s not in val]; print('고리=승' if lw else '그냥 닫힘','| 승',''.join(s for s in val if val[s]=='W'),'| 패',''.join(s for s in val if val[s]=='L'),'| 미정',len(un),''.join(un))
val=clo(0); un=[s for s in Sy if s not in val]; W0=[w for w in A if w[-1]!='면' and w[0]!='면']; print('G0 단어',len(W0))
D=Duo(board(),24,0,1,0); u=[w for w in A if w[-1]=='면' or w[0]=='면']; o=[]; t0=time.time()
for s in sorted(un,key=lambda s:sum(len(L) for t,L in ex[s])):
    if time.time()-t0>38: break
    r=D.ask(u,s,1.2); o.append(s+r)
print('고리 다 남은 G0에서 값:',' '.join(o))
