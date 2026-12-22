"""격자 오르기: 길목 단어 모음 H의 부분집합을 남긴 판을 작은 것부터 푼다. python3 lat.py exe Pk '수순' '길목단어들' 총초 [단계초]"""
from pos import *
def climb(L,U,Z,lim,tmax,tend):
    t0=time.time(); T=0.05
    while Z and time.time()-t0<lim and time.time()<tend:
        L.sett(T); n=[]
        for y in Z:
            if time.time()-t0>lim or time.time()>tend: n.append(y); continue
            if L.ask2(U,y)=='?': n.append(y)
        if len(n)>0.8*len(Z):
            if T>=tmax and len(n)==len(Z): return n
            T=min(tmax,T*2)
        Z=n
    return Z
if __name__=='__main__':
    exe,k,h,H,tot,step=sys.argv[1],sys.argv[2],sys.argv[3].split(),sys.argv[4].split(),float(sys.argv[5]),float(sys.argv[6])
    L=start(1,'1 5 1 1',exe=exe); S=[s for s in L.b.S if s!='면']; t=time.time(); tend=t+tot
    u,s=P[k]; U=REM+u+h; y=h[-1][-1] if h else s
    for i in range(len(H)+1):
        for Y in itertools.combinations(H,i):
            ex=[w for w in H if w not in Y]; Z=climb(L,U+ex,S,step*(1 if i<len(H) else 3),2,tend)
            L.sett(1); r=L.ask2(U+ex,y)
            print('%4.0f초'%(time.time()-t),'남긴',' '.join(Y) or '없음','모름',len(Z),''.join(Z)[:60],'| 목표',y,r,L.last[L.last.index(' p '):][:28],L.nb,flush=True)
    while time.time()<tend and r=='?':
        L.sett(10); r=L.ask2(U,y); print('%4.0f초'%(time.time()-t),'목표',y,r,L.last[L.last.index(' p '):][:28],L.nb,flush=True)
