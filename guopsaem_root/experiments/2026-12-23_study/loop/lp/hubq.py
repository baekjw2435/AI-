"""한 판(NM+G+뺀 단어)에서 짧은 줄들을 돌아가며 묻는다. hubq.py 총초 뺀단어|- 줄.. (줄: 단어.단어.. → 마지막 글자를 받는 쪽)"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G
T=float(sys.argv[1]); cut=[w for w in sys.argv[2].split(',') if w and w!='-']; Q=[q.split('.') for q in sys.argv[3:]]; e=Eng(NM+G,'./core',tt=13,opts='LIVE 400000;NOISE 3;SEED 1'); t0=time.time(); res={}; t=.2
while time.time()-t0<T and len(res)<len(Q):
    for q in Q:
        k='.'.join(q)
        if k in res or time.time()-t0>T: continue
        e.sett(min(t,max(.1,T-time.time()+t0))); r=e.ask2(NM+G+cut+(q if len(q[0])>1 else []),q[-1][-1])
        if r!='?': res[k]=r; print(k,'→ 받는 쪽',{'W':'승','L':'패'}[r],'%.1f초 (모두 %.0f초)'%(e.sec,time.time()-t0),flush=True)
    t*=2
print('모름',[ '.'.join(q) for q in Q if '.'.join(q) not in res])
