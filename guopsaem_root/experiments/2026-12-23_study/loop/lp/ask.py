"""a형에서 정한 단어만 더 뺀 판의 물음들. ask.py 총초 이름(-면 저장 안 함) "뺄단어,..>글자" ..."""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc; import dumpq
T,name,Q=float(sys.argv[1]),sys.argv[2],sys.argv[3:]; C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=16); C.vb=0; t0=time.time(); t=2; res={}; key=[]
while time.time()-t0<T and len(res)<len(Q):
    for q in Q:
        if q in res or time.time()-t0>T: continue
        a,y=q.split('>'); U=NM+G+[w for w in a.split(',') if w]; assert all(w in WW for w in U) and len(set(U))==len(U); C.L.sett(min(t,T-(time.time()-t0)+.3)); r=C.L.ask2(U,y)
        if r!='?': res[q]=r; key.append((C.L.id(),y,U,int(r=='W'))); print(q,'받는 쪽',{'W':'승','L':'패'}[r],'%.1f초 (모두 %.0f초)'%(C.L.sec,time.time()-t0),flush=True)
    t*=2
print('모름',[q for q in Q if q not in res]); name=='-' or dumpq.save(C.L,key,name)
