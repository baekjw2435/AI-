"""dup.py 이름 바탕 : 버티는 자리의 가장 싼 증명에서 같은 갈래를 겹쳐 센 정도를 잰다(합과, 한 번씩만 센 합)"""
import sys,os; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
KN_=KN; det={}
def st(x):      # 아래로 정해진 답(아직 확인 전)도 쓴다
    if V[x]>=0: return int(V[x])
    if x in det: return det[x]
    r=-1
    if x in spl:
        q=[st(z) for z in K(x)]; r=1 if 0 in q else 0 if all(v==1 for v in q) else -1
    det[x]=r; return r
M={}
def pq(x):
    if x in M: return M[x]
    s=st(x)
    if s==0: r=(0,99)
    elif s==1: r=(99,0)
    elif x not in spl: r=P.get(x,(3.1,1.4) if R[x] else (1.4,3.1))
    else: q=[pq(z) for z in K(x) if st(z)<0]; r=(sum(b for a,b in q),min(a for a,b in q))
    M[x]=r; return r
def lvs(x,g,d,seen):
    if st(x)>=0 or (x,g) in seen: return
    seen.add((x,g))
    if x not in spl: d[x]=pq(x)[g]; return
    q=[z for z in K(x) if st(z)<0]
    if g: lvs(min(q,key=lambda z:pq(z)[0]),0,d,seen)
    else: [lvs(z,1,d,seen) for z in q]
for x in sorted(x for x in spl if x<n0 and V[x]<0 and L[x]):
    kb=[z for z in K(x) if z<n0 and V[z]<0]
    if kb and R[x]==1: 
        c=[(pq(z)[0],z) for z in K(x) if st(z)<0 and z>=n0]
        if not c: continue
        v,z=min(c); d_={}; lvs(z,0,d_,set()); print(e.S[Y[x]],'W',x,'다른 수',word(x,z),'합',round(v,1),'한 번씩',round(sum(d_.values()),1),'갈래',len(d_),'나눔',sub(x),[round(t,1) for t in sorted(d_.values(),reverse=True)[:8]])
    else:
        g=int(R[x]); d_={}; lvs(x,g,d_,set()); print(e.S[Y[x]],'LW'[g],x,'정면','합',round(pq(x)[g],1),'한 번씩',round(sum(d_.values()),1),'갈래',len(d_),'나눔',sub(x),[round(t,1) for t in sorted(d_.values(),reverse=True)[:8]],'상태',st(x))
