# 고리 정리 닫힘을 주장 문장만 보고 다시 짠 것. W: [(출처 frozenset, 끝)], n: 수. 돌려줌: 이름표, 근거
def lclose(NS,OUT,IN,src,dst,n,cur,seed=None,rel=0,why=None,stop=None):
    lab=dict(seed or {})
    loops=[[k for k in OUT[s] if n[k]>0 and dst[k]==s] for s in range(NS)]; ex=[[k for k in OUT[s] if n[k]>0 and dst[k]!=s] for s in range(NS)]
    def oth(s): return all(t==s or t in lab for k in loops[s] for t in src[k])     # 고리의 다른 출처가 모두 이름표
    def region():
        R={cur}; q=[cur]
        while q:
            s=q.pop()
            if s in lab and s!=cur: continue
            for k in ex[s]:
                if dst[k] not in lab and dst[k] not in R: R.add(dst[k]); q.append(dst[k])
            for k in loops[s]: pass
        return R
    while True:
        ch=True
        while ch:
            ch=False
            for s in range(NS):
                if s in lab: continue
                w=[k for k in ex[s] if lab.get(dst[k])==0 and not (len(src[k])>1 and dst[k] in src[k])]
                if w: lab[s]=1; ch=True; why is not None and why.__setitem__(s,('나',w[0])); continue
                if all(lab.get(dst[k])==1 for k in ex[s]) and oth(s): lab[s]=sum(n[k] for k in loops[s])%2; ch=True; why is not None and why.__setitem__(s,('가',None))
        R=region(); f=None
        for s in range(NS):
            if s in lab or s not in R or sum(n[k] for k in loops[s])%2==0 or not oth(s): continue
            c=sum(n[k] for k in IN[s] if any(t!=s and t in R and t not in lab for t in src[k]))
            if c<=(0 if s==cur else 1)+rel and (stop is None or not stop(s,lab,R)): f=s; break
        if f is None: return lab,R
        lab[f]=1; why is not None and why.__setitem__(f,('다',None))
