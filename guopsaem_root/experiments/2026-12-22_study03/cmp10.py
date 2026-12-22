import sys, random, time; seed=int(sys.argv[1]); sys.argv=['x']
from subs import D,acc,order; from cmp import *; from collections import defaultdict
CF={'기본':('16','80','/dev/null','0'),'예약표':('16','80','/dev/null','60'),'예약+모자람.5':('16','80','/dev/null','60','0.5'),'예약+모자람1':('16','80','/dev/null','60','1'),'예약+모자람2':('16','80','/dev/null','60','2')}
def run(inp,cf,secs,nodes='3000000'): return subprocess.run(['./t10',str(secs),nodes,*CF[cf]],input=inp,capture_output=True,text=True).stdout.strip()
if __name__=='__main__':
    rng=random.Random(seed); t=time.time(); tot=defaultdict(list)
    while time.time()-t<85:
        K=set(['면'])|set(rng.sample(order[1:110],rng.randint(30,60))); W=[w for w in D if w[-1] in K and any(acc(w,s) for s in K)]; s=rng.choice(sorted(K))
        m=ModelV3('\n'.join(W).encode(),len(W))
        try: v,c,_=m.position({'initial_syllable':s,'history':[]})
        except Exception: continue
        c,st=m.normalize(v,c)
        if st!=-1: continue
        inp=text(m,v,c); R={}
        for cf in CF:
            o=run(inp,cf,3); sec=float(o.split('sec=')[1].split()[0]) if 'sec=' in o else 0; R[cf]=(o[0],int(o.split('expanded=')[1].split()[0]) if 'expanded=' in o else 0,sec)
        if len({r[0] for r in R.values()}-{'?'})>1: print('답이 다름!',R)
        if max(r[1] for r in R.values())<300: continue
        for cf in CF: tot[cf].append(R[cf])
    for cf,L in tot.items(): print(cf,'문제',len(L),'풀림',sum(r[0]!='?' for r in L),'패',sum(r[0]=='L' for r in L),'시간 %.0f'%sum(r[2] for r in L),'펼친 자리',sum(r[1] for r in L))
