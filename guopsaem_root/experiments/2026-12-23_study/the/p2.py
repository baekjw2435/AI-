from sup import *
P2=['꾼둑','꾼둑꾼둑']; ALL=[sh(w) for w in FW]
t=time.time(); L.sett(3)
for x in ALL: print(x+L.ask2(U(x,P2),'면'),end=' ',flush=True)
print()
A=[a for a in ALL if a not in ('흉','벨벳','플란넬','후란넬','절정쟁')]; ok={(a,) for a in A if L.ask2(U(a,P2),'면')=='L'}
for k in (2,3):
    c=collections.Counter(); bad=[]
    for X in itertools.combinations(A,k):
        if time.time()-t>50: break
        L.sett(0.4); r=L.ask2(U(','.join(X),P2),'면'); c[r]+=1
        if r!='L': bad.append(','.join(X)+r)
    print(k,dict(c),' '.join(bad)[:900],'%.0f초'%(time.time()-t),flush=True)
L.sett(20); print('전체 17:',L.ask2(U(','.join(ALL),P2),'면'),L.last[:80])
