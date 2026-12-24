# 독립 검사기: 모든 상자를 국소 검사, 거짓 의존을 빼는 고정점(자식이 검사 통과 상자일 때만)
import pickle,sys,time
from base import *
c,s0,v0,r0,bx=pickle.load(open(sys.argv[1],'rb')); t0=time.time()
bx=[(s,v,l,u) for s,v,(l,u) in bx]+[(s0,v0)+tuple(r0)]
by=collections.defaultdict(list)
for i,b in enumerate(bx): by[b[0],b[1]].append(i)
def fits(b,k,ch):   # b에서 k를 한 번 쓴 뒤가 ch 안에 드는가
    l,u=b[2],b[3]
    for q,a in ch[2].items():
        x=l.get(q,0)
        if q==k: x=max(x,1)-1
        if x<a: return False
    for q,a in ch[3].items():
        x=min(u.get(q,c[q]),c[q])-(q==k)
        if x>a: return False
    return True
state={}
import sys as _s; _s.setrecursionlimit(1000000)
def ok(i):
    # 한 수마다 남은 단어가 줄므로 순환은 참조 순서일 뿐이다; 여기서는 순환이 나오면 실패로 본다(더 엄격)
    if i in state: return state[i]
    state[i]=False; s,v,l,u=b=bx[i]
    if v==1:
        r=False
        for k in OUT[s]:
            if c[k]>0 and l.get(k,0)>=1:
                for j in by[dst[k],0]:
                    if fits(b,k,bx[j]) and ok(j): r=True; break
            if r: break
    else:
        r=True
        for k in OUT[s]:
            if c[k]>0 and min(u.get(k,c[k]),c[k])>0:
                if not any(fits(b,k,bx[j]) and ok(j) for j in by[dst[k],1]): r=False; break
    state[i]=r; return r
R=ok(len(bx)-1)
print(sys.argv[1],SL[s0],'LW'[v0],'뿌리 통과',R,'본 상자',len(state),'통과',sum(state.values()),'전체',len(bx),round(time.time()-t0,1),'초')
l,u=r0; print('필요 단어',sum(l.values()),'쓰였어야 할 것',{g[k][0]:x for k,x in u.items()},'~꽝 묶음 필요',[g[k] for k in l if dst[k]==ix['꽝']],'춤가락 수',c[gi['춤가락']],'쇄수룩 필요',l.get(gi['쇄수룩']))
print('첫 수',[nm(k) for k in OUT[s0] if l.get(k,0)>=1 and any(fits(bx[-1],k,bx[j]) and state.get(j) for j in by[dst[k],0])])
