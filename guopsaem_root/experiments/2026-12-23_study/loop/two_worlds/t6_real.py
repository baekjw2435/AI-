# real dictionary: static world-2 boxes (cascade) checked with boxchk against the pickle's own src relation
import pickle
from collections import Counter
from boxchk import check
from cancel import *
game=[(S[k],last[k],len(g[k])) for k in G]
KK,KZ=gi['꽝꽝'],gi['꽝쇄']; NIL=(0,0)
def static(usedK):
    n=[len(x) for x in g]; 
    for w in usedK+['춤가락']: n[gi[w]]-=1
    R=[k for k in KG if n[k]>0]; bx=[(K0,'L',{KK:NIL,KZ:NIL},{})]; W={};L={}
    base={KK:NIL,KZ:NIL}
    def shiftin(c,k):  # child's lower bound moved over one move of group k
        c=dict(c)
        if k in c and c[k][0]>0: c[k]=(c[k][0]+1,c[k][1])
        return c
    for k in R:
        for s in S[k]:
            if s not in W: bx.append((s,'W',{**base,k:(1,len(g[k]))},{k:0})); W[s]=len(bx)-1
    ch=True
    while ch:
        ch=False
        for s in range(len(SL)):
            if s in W or s in L or s==K0: continue
            ks=[k for k in G if s in S[k] and last[k]!=K0]
            kk=[k for k in KG if s in S[k]]
            if all(last[k] in W for k in ks) :
                C=dict(base)
                for k in ks:
                    for h,r in shiftin(bx[W[last[k]]][2],k).items():
                        a=C.get(h,(0,len(g[h]))); C[h]=(max(a[0],r[0]),min(a[1],r[1]))
                for k in kk: C[k]=NIL
                bx.append((s,'L',C,{k:W[last[k]] for k in ks})); L[s]=len(bx)-1; ch=True
        for s in range(len(SL)):
            if s in W or s in L or s==K0: continue
            c=[(len(bx[L[last[k]]][2]),k) for k in G if s in S[k] and last[k] in L and n[k]>0]
            if c:
                _,k=min(c); C=shiftin(bx[L[last[k]]][2],k); C[k]=(max(1,C.get(k,(0,0))[0]),C.get(k,(0,len(g[k])))[1])
                bx.append((s,'W',C,{k:L[last[k]]})); W[s]=len(bx)-1; ch=True
    return bx,W,L
for u in ['꿍꽝','멩꽝','학산꽝','둑지꽝']:
    bx,W,L=static([u]); e=check(game,bx)
    allc={h for b in bx for h in b[2] if h not in (KK,KZ) and b[2][h][0]>0}
    print(u,'boxes',len(bx),'W',len(W),'L',len(L),'local errors',len(e),e[:3],'distinct witness groups needed',len(allc),'empty',sum(any(a>b for a,b in c[2].values()) for c in bx))
    if u=='꿍꽝':
        print('witnesses:',' '.join('%s(%d)'%(g[h][0],len(g[h])) for h in sorted(allc)))
        for s in sorted(L): print('L',SL[s],'conditions:',[ (g[h][0],r) for h,r in bx[L[s]][2].items() if h not in (KK,KZ)][:9],len(bx[L[s]][2])-2)
        Zb=[k for k in G if Z in S[k]]
        print('쇄 moves that lose at once:',[g[k] for k in Zb if last[k] in W],' others:',[g[k] for k in Zb if last[k] not in W])
