"""판 하나에서 글자 z로 들어오는 단어를 모두 뺐을 때 몇 글자가 풀리는지. zban.py 뺀단어,.. 판당초 나눔 몇째 [글자들]"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G,Sy
cut=[w for w in sys.argv[1].split(',') if w!='-']; T=float(sys.argv[2]); n,k=int(sys.argv[3]),int(sys.argv[4]); Z=(sys.argv[5] if len(sys.argv)>5 else ''.join(s for s in Sy if s!='면'))[k::n]
def score(ban):
    e=Eng(list(dict.fromkeys(NM+G+cut+ban)),'./lp/coreP2',tt=11,opts='LIVE 300000;NOISE 3;SEED 1'); t0=time.time(); left=[s for s in Sy if s!='면']; W_=0; t=.02
    while left and time.time()-t0<T:
        r2=[]
        for s in left:
            if time.time()-t0>T: r2.append(s); continue
            e.sett(t); r=e.ask2([],s)
            if r=='?': r2.append(s)
            else: W_+=r=='W'
        left=r2; t*=2.5
    e.p.kill(); return 252-len(left),W_
if k==0: print('그대로',score([]),flush=True)
for z in Z:
    b=[w for w in WW if w[-1]==z and w not in NM]; 
    if not b: continue
    s=score(b); print(z,len(b),*s,flush=True)
print('끝',flush=True)
