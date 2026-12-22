# (1) reruns wset (K=2) for the 12 first words with box14, keeps LOG + certificate; (2) cert.check; (3) own completeness check from the certified boxes only
import sys,os,time,json,collections
sys.dont_write_bytecode=True
from stair import *; import wset,cert
X12="면겅 면대칭 면역첩 면혜 면긍 면벚 면사포구름 면회객 면억 면쟁 면접시험 면착".split()
L=start(1.0,'1 5 1 1',exe='./box14'); idx=[]
for x in X12:
    n0=len(wset.LOG); w,n,done,d,u=wset.search(L,[x],2,200); idx.append((x,n0,len(wset.LOG)))
    print(x,'queries',n,'done',done,'unk',u,sorted(' '.join(sorted(s)) for s in w),flush=True)
p='c12.txt'; L.dumpall(p,[q[0] for q in wset.LOG]); t=time.time()
r=cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,wset.LOG); print('cert.check ok, queries',len(wset.LOG),'boxes',r,'%.0fs'%(time.time()-t))
# own part: parse the file myself
box={}
for l in open(p):
    a,k=l.split('|'); a=a.split(); box[int(a[0])]=(int(a[1]),int(a[2]),[tuple(map(int,t.split(','))) for t in a[4:]])
g=L.b.g; gi={w:i for i,(k,ws) in enumerate(g) for w in ws}; cap=[len(ws) for k,ws in g]; S=L.b.S
for x,a,b in idx:
    A={}; fw=[w for w in FW if w!=x]
    for bid,syl,used,want in wset.LOG[a:b]:
        assert syl=='면' and used[:len(fw)]==fw; D=used[len(fw):]; key=tuple(sorted(gi[w] for w in D)); A[key]=(bid,want)
    seen=set(); q=[()]; wins=set(); 
    for D in q:
        if D in seen: continue
        seen.add(D)
        if any(not (collections.Counter(w)-collections.Counter(D)) for w in wins): continue
        bid,want=A[D]            # KeyError = hole in the search
        y,res,c=box[bid]; f=cap[:]
        for w in fw: f[gi[w]]-=1
        for h in D: f[h]-=1
        assert min(f)>=0 and S[y]=='면' and res==want and all(lo<=f[h] and (hi<0 or f[h]<=hi) for h,lo,hi in c)
        if res: wins.add(D); continue
        if len(D)==2: continue
        for h,lo,hi in c:
            if lo>0 and g[h][1][0][0]!='면' and f[h]>0: q.append(tuple(sorted(D+(h,))))
    print(x,'positions',len(seen),'minimal W sets:',' | '.join(sorted(' '.join('/'.join(g[h][1]) for h in D) for D in wins)))
