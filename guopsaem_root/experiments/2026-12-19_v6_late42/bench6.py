import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
S='/home/user/AI-/.work/fast/solver_v6'
G='/home/user/AI-/.work/game1218/'
T=json.load(open('testset.json'))
def path(n):
    for d in ('late','more'):
        p=G+d+'/'+n+'/in.txt'
        if os.path.exists(p): return p
strats={k:v.split() for k,v in (x.split('=',1) for x in sys.argv[1].split(';'))}
cap=sys.argv[2]
def run(job):
    k,n=job
    r=subprocess.run([S,path(n),'--seconds',cap,'--tt-mb','256','--threads','1']+strats[k],capture_output=True,text=True)
    j=json.loads(r.stdout.strip().split('\n')[-1])
    return k,n,j['result'],j['seconds']
jobs=[(k,n) for k in strats for n in T]
res={}
with ThreadPoolExecutor(3) as ex:
    for k,n,r,s in ex.map(run,jobs):
        res.setdefault(k,[]).append((n,r,s))
for k,rows in res.items():
    solved=[x for x in rows if x[1]!='unknown']
    bad=[x for x in rows if x[1]!='unknown' and T[x[0]]!='unknown' and T[x[0]]!=x[1]]
    within2=sum(1 for x in solved if x[2]<=2)
    print(f"{k}\tsolved {len(solved)}/{len(rows)}\twithin2s {within2}\tsum_s {sum(x[2] for x in rows):.1f}\tconflicts {len(bad)}",flush=True)
json.dump(res,open('bench6_'+sys.argv[3]+'.json','w'),ensure_ascii=False)
