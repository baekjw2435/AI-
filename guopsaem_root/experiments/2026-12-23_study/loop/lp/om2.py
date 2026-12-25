"""om2.py 초 뿌리 "가정;가정" "쓴단어" : 그 자리의 답과 이기는 첫수"""
import sys,time; sys.path.insert(0,'lp'); A=sys.argv[1:]; sys.argv=['x']
from mongp0 import *
r0=A[1]; U=[w for w in A[3].split(',') if w]
for a in A[2].split(';'):
    lab={c:'W' for c in a}; t=time.time(); b,E=small(r0,U,lab)
    if E is None: print(a,'규칙만으로',b['ans'],b['why'].get(r0),flush=True); continue
    e=eng.Eng(U+sorted(E),'./lp/coreP12j',secs=float(A[0]),tt=14,opts='SEMI 0'); r=e.ask2([],r0); s=e.sec; n=e.nb; L=[]
    if r=='W' and n<3000000:
        e.sett(2) if hasattr(e,'sett') else 0
        for w in out[r0]:
            if w in e.gi:
                x=e.ask2([w],w[-1])
                if x=='L': L.append(w)
    print(a or '없음','판',len(b['live']),len(b['words']),r0,r,f'{s:.1f}초 {n}상자','이기는 수',L[:12],f'{time.time()-t:.0f}초',flush=True); e.p.kill()
