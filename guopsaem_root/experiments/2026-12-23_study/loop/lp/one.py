"""~현 ~획 막은 판(E)에 단어 몇 개를 되살린 판: 정한 시간 동안 252글자 중 몇이 풀리나. one.py 조각 조각수 판마다초 "되살릴 묶음" ... (묶음=쉼표로 이은 단어)"""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
k,K,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); u0=NM+G; B=[w for w in WW if w[-1] in '현획' and w not in set(u0)]
o=collections.Counter(y for w in WW if w not in set(u0) for y in acc[w]); 
for g in sys.argv[4:][k::K]:
    kp=set(g.split(',')); U=u0+[w for w in B if w not in kp]; C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=14); C.vb=0; Sy=sorted({w[-1] for w in WW if w not in set(U)}&set(C.L.b.ix),key=lambda s:(o[s],s)); res={}; t0=time.time(); t=.05
    while time.time()-t0<T and len(res)<len(Sy):
        for s in Sy:
            if s in res or time.time()-t0>T: continue
            C.L.sett(t); r=C.L.ask2(U,s)
            if r!='?': res[s]=r
        t*=2
    print(g,'→ 풀림 %d/%d'%(len(res),len(Sy)),'획',res.get('획','?'),'현',res.get('현','?'),'%.0f초'%(time.time()-t0),flush=True)
