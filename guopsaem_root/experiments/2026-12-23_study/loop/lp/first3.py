"""온 판에서 첫 단어를 실제로 둔 뒤의 예측. 상대가 이기는 답이 예측과 맞는지 한 수 더 둬서 확인"""
import sys; sys.path[:0]=['lp','cross']; from viol import *
t0=time.time(); b=Bd([]); r0,_,_=b.solve(); F=collections.OrderedDict()
for w in b.ex['면']: F.setdefault(w[-1],w)
print('첫 단어 끝 글자',len(F)); C={}
def P(u,y):
    k=(frozenset(u),y)
    if k not in C: C[k]=Bd(u).solve()[0][y]
    return C[k]
for e,w in [x for x in F.items() if x[1] in sys.argv[1:]]:
    if time.time()-t0>70: print('시간 끝, 남음'); break
    r=Bd([w]).solve()[0]; x=Bd([w]).ex[e]; one=r[e]
    if one=='W' and r0[e]=='W':
        c=[v for v in x if r[v[-1]]=='L'] or x; c=c[:6]; g=next((v for v in c if P([w,v],v[-1])=='L'),None)
        if g is None: print(w,'| 둔 뒤',one,'| 확인 안 된 답들',c,flush=True)
        else: F[e]=(w,g); print(w,'← 상대의 답',g,flush=True); continue
    else: print(w,'| 온 판',r0[e],'둔 뒤',one,'출구',len(x),[v for v in x if P([w,v],v[-1])=='L'][:4],flush=True)
print('끝 %.0f초'%(time.time()-t0),'상대가 이기는 답이 한 수 더 둔 판에서도 맞는 첫 단어',sum(isinstance(v,tuple) for v in F.values()),'/',len(F))
