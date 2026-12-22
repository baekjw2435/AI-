"""second level of the tree: 면 X, reply Y -> who wins at the received syllable?  small budgets, 2,280 words"""
import sys, subprocess, json, time, multiprocessing as mp
sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-22_theorems'); sys.dont_write_bytecode=True
from one_door import *
F=open('dict.txt').read().split(); m=ModelV3('\n'.join(F).encode(),len(F))
wg={}
for w in F: wg.setdefault(m.word_group(w),[]).append(w)
def pos(s,h): v,c,_=m.position({'initial_syllable':s,'history':h}); return v,c
def text(v,c):
    E=[(src,t,c[g]) for g,(src,t) in enumerate(m.edges) if c[g]]
    return f"{len(m.names)} {len(E)} {v}\n"+'\n'.join(f"{len(src)} {' '.join(map(str,src))} {t} {k}" for src,t,k in E)+'\n'
def run(v,c,cap,secs,flag=3):
    c2,st=close(m,v,c)
    if st!=-1: return 'LW'[st],0
    try: o=subprocess.run(['./t1',str(flag),str(cap)],input=text(v,c2),capture_output=True,text=True,timeout=secs).stdout.split()
    except subprocess.TimeoutExpired: return '?',-1
    return o[0],int(o[1])
def reps(s,h):
    v,c=pos(s,h); c2,st=close(m,v,c); return st,[wg[g][0] for g in m.available[v] if c2[g]], [wg[g][0] for g in m.available[v] if c[g] and not c2[g]]
def job(a):
    s,h,secs=a; v,c=pos(s,h); t=time.time(); r=run(v,c,10**7,secs); return h,r,round(time.time()-t,1)
if __name__=='__main__':
    secs=int(sys.argv[1]); J=[]
    st,fm,dead=reps('면',[]); print('면 live first moves',fm,'deleted',dead)
    for x in fm:
        st,r,d=reps('면',[x]); print(x,'status',st,'live replies',r,'| cancelled or dead replies',d)
        if st==-1: J+=[('면',[x,y],secs) for y in r]
    print(len(J),'positions'); sys.stdout.flush()
    with mp.Pool(2) as p:
        for h,r,t in p.imap(job,J): print(h,r,t,flush=True)
