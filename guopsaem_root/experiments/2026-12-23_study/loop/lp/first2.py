import sys; sys.path[:0]=['lp','cross']; from viol import *
t0=time.time(); w=sys.argv[1]; b=Bd([w]); r,bad,_=b.solve(); y=w[-1]; seen=set(); print('==',w,'받은 상대 예측',r[y],'지는 고리',''.join(bad))
for v in sorted(b.ex[y],key=lambda v:r[v[-1]]!='L'):
    if v[-1] in seen: continue
    seen.add(v[-1])
    if time.time()-t0>50: print('시간 끝'); break
    b2=Bd([w,v]); r2,bad2,_=b2.solve(); z=v[-1]; a=[x for x in b2.ex[z] if r2[x[-1]]=='L']
    if r2[z]=='L': print('  상대',v,'→ A 패로 예측'); continue
    if r[z]=='L' or 0: print('  상대',v,'→ A 승으로 예측, 지는 고리',''.join(sorted(bad2)),'A의 답',a[:6])
