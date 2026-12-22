# Check with random syllable sets (from the 88 most-used), 3 seeds per size, 4 starts each, 8 s cap.
import grow as g, random, json, subprocess, os
from multiprocessing import Pool
def job(a):
    k,seed,i=a; rng=random.Random(1000*k+seed); K=rng.sample(g.order[:88],k); S=set(K)
    W=sorted({w for s in S for w in g.lines[s] if w[-1] in S and len(w)>=2}); M=g.ModelV3(('\n'.join(W)+'\n').encode(),len(W))
    out=[]
    try: v,cnt,_=M.position({'initial_syllable':K[i],'history':[]})
    except Exception: return (k,seed,len(W),'noline',0)
    core,st=M.normalize(v,cnt)
    if st!=-1: return (k,seed,len(W),'static',0)
    f=f'r_{k}_{seed}_{i}.txt'; open(f,'wb').write(M.numeric_input(v,cnt))
    r=subprocess.run(['/home/user/AI-/.work/fast/solver_v6',f,'--seconds','8','--tt-mb','1024','--threads','1','--init','3','--eps','0.5'],capture_output=True,text=True)
    j=json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1]); os.unlink(f)
    return (k,seed,len(W),j['result'],round(j['seconds'],2))
with Pool(3) as p: R=p.map(job,[(k,s,i) for k in (32,40,46,52,60) for s in range(3) for i in range(4)],chunksize=1)
for k in (32,40,46,52,60):
    for s in range(3):
        q=[r for r in R if r[0]==k and r[1]==s]; print(k,'words',q[0][2],[(r[3],r[4]) for r in q])
