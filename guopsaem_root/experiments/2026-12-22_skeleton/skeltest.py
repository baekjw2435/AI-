"""How often is the skeleton prediction right?  Random syllable subsets of the 2,280 list, truth from the exact solver t1."""
import random; from skel import *
F=open('dict.txt').read().split(); SY=sorted({w[-1] for w in F}|{w[0] for w in F}); from collections import Counter
from verify_v3 import conv
use=Counter(); [use.update([w[0],w[-1]]) for w in F]
top=[s for s,_ in use.most_common()]
def job(a):
    seed,n,pool=a; rng=random.Random(seed); S=set(rng.sample(top[:pool],n)); W=[w for w in F if w[0] in S and w[-1] in S]
    out=[]; m=ModelV3('\n'.join(W).encode(),len(W))
    for s in rng.sample(sorted({w[-1] for w in W}),min(6,len({w[-1] for w in W}))):
        v,c,_=m.position({'initial_syllable':s,'history':[]}); c2,st=m.normalize(v,c)
        if st!=-1: continue                       # only positions the old simplifications cannot decide
        try: tr=subprocess.run(['./t1','3','100000000'],input=text(m,v,c2),capture_output=True,text=True,timeout=1.5).stdout.split()[0]
        except subprocess.TimeoutExpired: tr='?'
        p=skeleton(W,s,1.5)[0]; own=any(m.edges[l][1]==v and c2[l]%2 for l in m.loops); out.append((len(W),tr,p,own))
    return n,pool,out
if __name__=='__main__':
    J=[(i*7+n+pool,n,pool) for i in range(400) for n,pool in ((22,60),(30,100),(40,160),(55,250))]
    T={}; t=time.time(); sizes={}
    with mp.Pool(2) as p:
        for n,pool,o in p.imap_unordered(job,J):
            for k,tr,pr,own in o:
                sizes.setdefault((n,pool),[]).append(k); T.setdefault((n,pool),Counter())[(tr,pr,'loop' if own else 'none')]+=1
            if time.time()-t>50: p.terminate(); break
    for q in sorted(T):
        c=T[q]; print(q,'words',min(sizes[q]),'-',max(sizes[q]),'n',sum(c.values()))
        for own in('loop','none'):
            r=sum(v for (t_,p_,o),v in c.items() if o==own and t_==p_); w={k:v for k,v in c.items() if k[2]==own and k[0]!=k[1]}; print('   ',own,'right',r,'other (truth,prediction)',w, 'truth L',sum(v for k,v in c.items() if k[2]==own and k[0]=='L'),'truth W',sum(v for k,v in c.items() if k[2]==own and k[0]=='W'))
