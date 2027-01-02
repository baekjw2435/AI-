import json,sys,collections; sys.setrecursionlimit(1000000)
C=json.load(open(sys.argv[1])); B=C['board']; kd=lambda w:w[0]+w[-1]; cnt=collections.Counter(kd(w) for w in {w for v in B.values() for w in v}); K={s:sorted({kd(w) for w in v}) for s,v in B.items()}; A=set(C['allowed']); P=C['policy']
key=lambda s,u:s+'|'+','.join(sorted(f"{k}:{n}" for k,n in u))
N={}  # state -> need, dep, maxuse per kind, Osay (kinds O can say below)
def go(s,t,u):
    k=(s,t,u)
    if k in N: return N[k]
    d=dict(u)
    if t:
        g=P[key(s,u)]; assert g in K[s] and g in A and d.get(g,0)<cnt[g]; d[g]=d.get(g,0)+1; r=go(g[-1],0,tuple(sorted(d.items()))); mu=dict(r[2]); mu[g]=mu.get(g,0)+1; N[k]=(r[0]|{g},r[1]+1,mu,r[3],g)
    else:
        need=frozenset(); dep=0; mu={}; os=set(K[s])
        for g in K[s]:
            if d.get(g,0)<cnt[g]:
                e=dict(d); e[g]=e.get(g,0)+1; r=go(g[-1],1,tuple(sorted(e.items()))); need|=r[0]; dep=max(dep,r[1]); os|=r[3]
                for q,n in r[2].items(): mu[q]=max(mu.get(q,0),n)
        N[k]=(need,dep,mu,frozenset(os),None)
    return N[k]
r=go(C['start'],int(C['first']=='P'),()); R=collections.defaultdict(set); [R[s,t].update(k for k,_ in u) for s,t,u in N]
m1=m2=0; a1=a2=0; L1=set(); L2=set(); multi=0; conf=collections.defaultdict(set); conf2=collections.defaultdict(set); onlyO=0
for (s,t,u),(need,dep,mu,os,g) in N.items():
    d=dict(u); q=need&R[s,t]; o={k for k in os if k in d}; z=q|o; m1=max(m1,len(q)); m2=max(m2,len(z)); a1+=len(q); a2+=len(z); c=(s,t,tuple(sorted(q))); e=(s,t,tuple(sorted((k,d.get(k,0),k in q) for k in z))); L1.add(c); L2.add(e); onlyO+=bool(z-q)
    if t: conf[c].add(g); conf2[e].add(g)
print(C['name'],'| states',len(N),'| kinds',len(r[0]),'words at least (sum over kinds of most P uses in a line)',sum(r[2].values()),'| line',r[1],'| memory max',m1,'mean %.2f'%(a1/len(N)),'merged',len(L1),'| with words O is relied on to have spent: max',m2,'mean %.2f'%(a2/len(N)),'merged',len(L2))
print('  merged P-turn classes',len(conf),'whose members say different words',sum(len(x)>1 for x in conf.values()),'| after the repair',len(conf2),sum(len(x)>1 for x in conf2.values()),'| states relying on a spent word the report does not count',onlyO)
