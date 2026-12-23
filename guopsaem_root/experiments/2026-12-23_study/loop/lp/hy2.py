"""현 막은 판에서 여러 물음을 시간을 늘려 가며. hy2.py 총초 이름 "쓴단어들>글자" ... """
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc; import dumpq
T,name=float(sys.argv[1]),sys.argv[2]; U0=NM+G; B=[w for w in WW if w[-1]=='현' and w not in U0]; C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0; t0=time.time(); Q=sys.argv[3:]; t=1; key=[]; res={}
while time.time()-t0<T and len(res)<len(Q):
    for q in Q:
        if q in res or time.time()-t0>T: continue
        a,y=q.split('>'); us=[w for w in a.split(',') if w]; keep=[w[1:] for w in us if w[0]=='+']; us=[w for w in us if w[0]!='+']; U=U0+[w for w in B if w not in keep and w not in us]+us; C.L.sett(min(t,T-(time.time()-t0)+.5)); r=C.L.ask2(U,y)
        if r!='?': res[q]=r; key.append((C.L.id(),y,U,int(r=='W'))); print(q,'받는 쪽',{'W':'승','L':'패'}[r],'%.1f초'%C.L.sec,flush=True)
    t*=2
print('모름',[q for q in Q if q not in res]); dumpq.save(C.L,key,name)
