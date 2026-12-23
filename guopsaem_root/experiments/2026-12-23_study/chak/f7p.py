import sys; from hub6 import *; import dumpq
C=Climb('./core','LIVE 400000',tt=6); C.vb=0; T0=time.time()
F7='면긍 면혜 면착 면플란넬 면후란넬 면벨벳 면흉'.split(); f=lambda k: [w for w in FW if w not in k]
def q(k,t):
    a=time.time(); r=C.ask(f(k),'면',t); print(' '.join(w[1:] for w in k if w not in F7) or '(7개)',r,'%.1f'%(time.time()-a),end=' | ',flush=True); return r
q(F7,5); ok=[]
for x in '면쟁 면억 면접시험 면회객 면역첩 면겅 면대칭 면벚 면사포구름'.split():
    if q(F7+[x],7)=='L': ok.append(x)
print('\n둘씩'); import itertools
for a,b in itertools.combinations(ok,2):
    if time.time()-T0>95: break
    q(F7+[a,b],5)
print(); dumpq.save(C.L,C.LOG,'h8/f7p'); print(len(C.LOG))
