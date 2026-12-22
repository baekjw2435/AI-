# How fast does solving time grow with list size? Nested sub-lists: the k most-used syllables (user's usage ranking),
# words = words of the 949 list whose start line and end syllable are both kept. Same 15 start syllables at every size. Search only, 60 s cap, 1 thread.
import sys, json, subprocess, time
from multiprocessing import Pool
sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
B='/home/user/AI-/.work/research/guopsaem_root/'
rank=[l.split('\t') for l in open(B+'replay/results_2026-12-10/syllable_usage/remaining189_rank_KO.tsv',encoding='utf-8').read().splitlines()[1:] if l.strip()]
lines={}
for l in open(B+'source/list_2026-12-17_rare135_removed.txt',encoding='utf-8'):
    if ':' in l:
        s,r=l.split(':',1); lines[s.strip()]=[w.strip() for w in r.split(',') if w.strip()]
use=[(int(r[2]),r[1]) for r in rank if r[1] in lines]
order=[s for n,s in sorted(use,key=lambda t:(-t[0],t[1]))]
def sub(k):
    K=set(order[:k]); return sorted({w for s in K for w in lines[s] if w[-1] in K and len(w)>=2})
def job(a):
    k,s,cap=a; W=sub(k); M=ModelV3(('\n'.join(W)+'\n').encode(),len(W))
    try: v,cnt,_=M.position({'initial_syllable':s,'history':[]})
    except Exception as e: return dict(k=k,words=len(W),s=s,res='noline',sec=0)
    core,st=M.normalize(v,cnt)
    if st!=-1: return dict(k=k,words=len(W),s=s,res='static',sec=0)
    f=f'in_{k}_{s}.txt'; open(f,'wb').write(M.numeric_input(v,cnt))
    r=subprocess.run(['/home/user/AI-/.work/fast/solver_v6',f,'--seconds',str(cap),'--tt-mb','2048','--threads','1','--init','3','--eps','0.5'],capture_output=True,text=True)
    j=json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1])
    return dict(k=k,words=len(W),s=s,res=j['result'],sec=j.get('seconds'))
if __name__=='__main__':
    print('order',' '.join(order[:60]),flush=True); starts=order[:15]
    print([(k,len(sub(k))) for k in (16,20,24,28,32,36,40,44,50,60,88,len(order))],flush=True)
    if len(sys.argv)>1:
        with open('grow.jsonl','a') as f, Pool(3) as p:
            for k in map(int,sys.argv[2:]):
                R=[r for r in p.imap_unordered(job,[(k,s,float(sys.argv[1])) for s in starts])]
                for r in R: f.write(json.dumps(r,ensure_ascii=False)+'\n')
                f.flush(); print(k,R[0]['words'],'solved',sum(r['res'] in('win','loss') for r in R),'static',sum(r['res'] in('static','noline') for r in R),'unknown',sum(r['res']=='unknown' for r in R),'secs',sorted(round(r['sec'],2) for r in R if r['res'] in('win','loss')),flush=True)
