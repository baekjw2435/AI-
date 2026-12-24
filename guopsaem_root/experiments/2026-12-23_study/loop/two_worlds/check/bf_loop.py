import random,time,sys
from collections import Counter
from lc import lclose
rnd=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); rel=int(sys.argv[3]); t0=time.time(); C=Counter()
while time.time()-t0<T:
    NS=rnd.randint(3,6); NW=rnd.randint(5,12); n=[]; src=[]; dst=[]
    for _ in range(NW):
        s=frozenset(rnd.sample(range(NS),rnd.choice([1,1,1,1,2]))); d=rnd.choice(sorted(s)) if rnd.random()<.3 else rnd.randrange(NS)
        src.append(s); dst.append(d); n.append(rnd.choice([1,1,1,2]))
    OUT=[[k for k in range(NW) if s in src[k]] for s in range(NS)]; IN=[[k for k in range(NW) if dst[k]==s] for s in range(NS)]
    cur=rnd.randrange(NS); why={}; lab,R=lclose(NS,OUT,IN,src,dst,n,cur,rel=rel,why=why); memo={}
    def val(s,m):
        q=memo.get((s,m))
        if q is None:
            q=any(m[k] and not val(dst[k],m[:k]+(m[k]-1,)+m[k+1:]) for k in OUT[s]); memo[s,m]=q
        return q
    C['판']+=1; h=any(v[0]=='다' for v in why.values()); C['고리 쓴 판']+=h
    st=[(cur,tuple(n),0)]; seen=set()
    while st:
        s,m,d=st.pop()
        if (s,m) in seen: continue
        seen.add((s,m))
        if s in lab:
            C['비교']+=1; C['비교(다)']+= why[s][0]=='다'
            if val(s,m)!=bool(lab[s]): C['어긋남']+=1; C['어긋남 '+why[s][0]]+=1
            continue
        for k in OUT[s]:
            if m[k]: st.append((dst[k],m[:k]+(m[k]-1,)+m[k+1:],d+1))
print(rel,dict(C))
