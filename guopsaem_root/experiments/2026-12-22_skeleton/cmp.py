import sys, subprocess, time, multiprocessing as mp; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-22_growth'); sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-22_theorems'); sys.dont_write_bytecode=True
import grow; from one_door import *
def text(m,v,c):
    E=[(src,t,c[g]) for g,(src,t) in enumerate(m.edges) if c[g]]
    return f"{len(m.names)} {len(E)} {v}\n"+'\n'.join(f"{len(src)} {' '.join(map(str,src))} {t} {k}" for src,t,k in E)+'\n'
def one(a):
    k,s,flag,secs=a; W=grow.sub(k); m=ModelV3('\n'.join(W).encode(),len(W)); v,c,_=m.position({'initial_syllable':s,'history':[]}); c,st=m.normalize(v,c)
    if st!=-1: return k,len(W),s,flag,'LW'[st],0,0
    t=time.time()
    try: o=subprocess.run(['./t2',str(flag),'100000000'],input=text(m,v,c),capture_output=True,text=True,timeout=secs).stdout.strip()
    except subprocess.TimeoutExpired: o='?'
    return k,len(W),s,flag,o,round(time.time()-t,1)
if __name__=='__main__':
    J=[(k,s,f,6) for k in (24,28,32) for s in '면쇄균겅틀형름꾼' for f in (3,7)]
    with mp.Pool(2) as p:
        for r in p.imap(one,J): print(*r,flush=True)
