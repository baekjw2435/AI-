# random positions INSIDE certified boxes, solved by the referee's solver (raw rules, own reductions)
import random,sys,subprocess,collections
cert,grp,syl,n,seed,secs=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; rng=random.Random(seed)
G=[l.split() for l in open(grp)]; S=open(syl).read().split(); L=[l for l in open(cert) if l[0]!='R' and l.strip()]; q=[];e=[];dn=[]
for l in rng.choices(L,k=n):
    a=l.split('|')[0].split(); iv={int(x):(int(b),int(c)) for x,b,c in (t.split(',') for t in a[4:])}; u=[]; p=rng.choice([0,0,0.02,0.1,0.4])
    for g,ws in enumerate(G):
        lo,hi=iv.get(g,(0,-1)); lo=max(lo,0); hi=len(ws) if hi<0 else min(hi,len(ws))
        k=sum(rng.random()>=p for _ in ws); k=min(max(k,lo),hi); u+=rng.sample(ws,len(ws)-k)
    q.append(f"{S[int(a[1])]} * "+' '.join(u)); e.append('LW'[int(a[2])]); dn.append(p)
o=subprocess.run(['./ref','dict.txt',secs,'22'],input='\n'.join(q)+'\n',capture_output=True,text=True).stdout.split('\n')
c=collections.Counter(); bad=[]
for x,y,z in zip(o,e,q):
    k='agree '+y if x[:1]==y else 'open' if x[:1]=='?' else 'DISAGREE' if x[:1] in 'WL' else 'ERR '+x; c[k]+=1
    if k=='DISAGREE': bad.append(z)
print(cert.split('/')[-1],dict(c),bad[:2])
