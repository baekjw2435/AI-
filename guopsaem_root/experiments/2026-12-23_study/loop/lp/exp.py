"""~현 막은 판에서 한 자리를 답마다 나눠 푼다. exp.py 조각 조각수 총초 이름 "쓴단어,..>글자" : 그 글자의 답 w 마다 (쓴+w > w끝)"""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc; import dumpq
k,K,T,name,q=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5]; a,y=q.split('>'); us=[w for w in a.split(',') if w]; B=[w for w in WW if w[-1]=='현' and w not in set(NM+G)]; U=NM+G+[w for w in B if w not in us]+us; su=set(U); M=[w for w in WW if y in acc[w] and w not in su]
C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=14); C.vb=0; t0=time.time(); res={}; key=[]; t=.5; Q=M[k::K]
while time.time()-t0<T and len(res)<len(Q):
    for w in Q:
        if w in res or time.time()-t0>T: continue
        C.L.sett(min(t,T-(time.time()-t0)+.3)); r=C.L.ask2(U+[w],w[-1])
        if r!='?': res[w]=r; key.append((C.L.id(),w[-1],U+[w],int(r=='W')))
    t*=2
print(q,'조각',k,'지는 답',[w for w in Q if res.get(w)=='W'],'이기는 답',[w for w in Q if res.get(w)=='L'],'모름',[w for w in Q if w not in res],'%.0f초'%(time.time()-t0)); 
