import sys; sys.path[:0]=['lp']; from role import *
F=['팡청현','궐획','덕현','덕산현','균현']; T={l.split()[0]:l.split()[1] for l in open('lp/nx_5.q')}
for nm,bz,bw in [('막음 없음','',[]),('팡 막음','팡',[]),('궐 막음','궐',[])]:
    R=Role(bz,bw,used0=NM+G+F); c=collections.Counter(); bad=[]; t0=time.time()
    for y in list(T):
        if time.time()-t0>14 or y not in R.ix: continue
        for b in (0,1):
            r=R.ask([],y,b,.05); want='B' if (T[y]=='W')==bool(b) else 'A'; k=r if r=='?' else ('맞음' if r==want else '틀림'); c[r,k]+=1
            if k=='틀림': bad.append(y+'AB'[b]+r)
    print(nm,dict(c),'틀린 것:',' '.join(bad)[:400],flush=True)
