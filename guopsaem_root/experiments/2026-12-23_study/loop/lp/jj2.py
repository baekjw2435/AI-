import sys; sys.argv=['x']; exec(open('lp/jjeok.py').read().split("show(['면사")[0])
u=['면사포구름','늠름','늠쩍','쩍쩍','쩍하면']
import os
pid=os.fork()
if pid==0:
    show(u+['면벚'],'벚',2); print('---',flush=True); os._exit(0)
b=Bd(u); r,bad,h=b.solve(); F={}
for w in b.ex['면']: F.setdefault(w[-1],w)
out=[]
for z,w in F.items():
    if time.time()-t0>45: out.append('시간끝'); break
    b2=Bd(u+[w]); r2=b2.solve()[0]; out.append((w,r[z],r2[z],[x for x in b2.ex[z] if r2[x[-1]]=='L'][:2]))
os.wait(); print('면에서 나가는 첫 단어: (단어, 두기 전 예측, 둔 뒤 예측, 상대의 답)'); [print('  ',o) for o in out]
