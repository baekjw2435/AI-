from real import *
import sys,time
t0=time.time(); t=[l.split() for l in open('../c/stuck3.txt')]; t=[x for x in t if '잎자욱' not in x[1].split(',')]; print('잎자욱 없는 자리',len(t))
cache={}; C=collections.Counter(); left=[]; mm=0
for strict in (True,False):
    left=[]; C=collections.Counter()
    for a,b in t:
        ws=b.split(','); e=a[1]=='W'; hit=None
        for i in range(len(ws)+1):
            q=tuple(ws[:i]); y=ix['면'] if not i else dst[gi[ws[i-1]]]
            if (q,strict) not in cache: lab,R=Pos(q).label(y,strict=strict); cache[q,strict]=lab.get(y)
            v=cache[q,strict]
            if v is not None:
                ex=e if (len(ws)-i)%2==0 else not e
                if bool(v)!=ex: mm+=1; print('어긋남',strict,SL[y],v,ex,q)
                elif hit is None: hit=(SL[y]+'LW'[v],ws[i-1] if i else '')
        if hit: C[hit]+=1
        else: left.append((a,ws[-1]))
    print('엄격' if strict else '보통','끝남',sum(C.values()),C.most_common(8),'남음',len(left),left[:12],'어긋남',mm,round(time.time()-t0,1))
