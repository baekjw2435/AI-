"""단어 하나씩: B가 그 단어를 못 쓰게 했을 때도 이기는가 (다섯 단어 뺀 판). avw.py 초 단어..."""
import sys,time; sys.path[:0]=['.','lp']; from role import *
F=['팡청현','궐획','덕현','덕산현','균현']; B0=NM+G+F; T=float(sys.argv[1])
for g in sys.argv[2:]:
    R=Role('',set(g.split('+')),used0=B0,tt=11,live=200000); o=[]
    for w in ('늠름','첩첩'):
        r=R.ask([w],w[-1],0,T); o.append(w+{'B':'승','A':'깨짐','?':'?'}[r]+'%.1f초'%R.sec)
    print('못 쓰는',g,' '.join(o),flush=True)
