"""pv2.py 이름 바탕 : 버티는 핵심 자리(바탕 답이 남지 않은 것)의 가장 싼 줄기. 확인 전이라도 아래로 정해진 답을 쓴다"""
import sys,os; exec(open('lp/dup.py').read().split("for x in sorted(x for x in spl")[0])
xs=[x for x in spl if x<n0 and V[x]<0 and L[x] and not any(z<n0 and V[z]<0 for z in K(x))]
SZ={}
def sz(x):
    if x not in SZ: SZ[x]=sub(x) if x in spl else 0
    return SZ[x]
for x in sorted(xs,key=lambda x:pq(x)[int(R[x])])[:int(os.environ.get('N','3'))]:
    g=int(R[x]); y=x; print('■',e.S[Y[x]],'LW'[g],x,'값',[round(v,1) for v in pq(x)],'나눔',sz(x),'쓴 단어',len(path(x)),'|',' '.join(e.g[t][0] for t in path(x)))
    for _ in range(int(os.environ.get('D','40'))):
        if y not in spl: print('   갈래',[round(v,1) for v in pq(y)],[round(v,1) for v in H.get(y,[])] if 'H' in globals() else ''); break
        q=[w for w in K(y) if st(w)<0]
        if not q: print('   끝'); break
        if g: q.sort(key=lambda w:pq(w)[0]); print('   이김',e.S[Y[y]],' '.join(f'{word(y,w)}({pq(w)[0]:.0f},{sz(w)})' for w in q[:8]),'… 남은',len(q),'이미 상대 이김',sum(st(w)==1 for w in K(y)))
        else: q.sort(key=lambda w:-pq(w)[1]); print('   짐  ',e.S[Y[y]],' '.join(f'{word(y,w)}({pq(w)[1]:.0f},{sz(w)})' for w in q[:9]),'… 남은',len(q),'막은 것',sum(st(w)==1 for w in K(y)))
        y=q[0]; g=1-g
