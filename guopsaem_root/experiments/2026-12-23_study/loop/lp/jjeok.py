import sys,time; sys.path[:0]=['lp','cross']; from viol import *
t0=time.time()
def show(u,y,d,ind=0):
    b=Bd(u); r,bad,h=b.solve(); g=[w for w in b.ex[y] if r[w[-1]]=='L']; lp=[w for w in b.ex[y] if w[-1]==y]
    print('  '*ind+f"{u[-1]} 뒤 {y}: 예측 {r[y]} 지는 고리 {''.join(sorted(bad))} 출구 {len(b.ex[y])} 좋아 보이는 답 {g[:6]} 고리 {lp}",flush=True)
    if d==0 or time.time()-t0>50: return
    ch={}
    for w in (g+lp) or b.ex[y]: ch.setdefault(w[-1],w)
    for z,w in list(ch.items())[:8]: show(u+[w],z,d-1,ind+1)
show(['면사포구름','늠름','늠쩍'],'쩍',2)
