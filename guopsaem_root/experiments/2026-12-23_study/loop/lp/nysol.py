"""nysol.py 이름 바탕 : 잎 훑기로 푼 잎들과 아직 못 푼 잎에서 주요 말이 남아 있는지 견준다(글자별)"""
import sys,os,json,collections,re; sys.path[:0]=['.','lp','cross']; import hl
import numpy as np
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); E=os.environ; B=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in B for g in [e.gi[w]]*len(e.g[e.gi[w]])]; N=len(e.g); cap=np.array([len(g) for g in e.g]); S=e.S
def vec(p):
    v=np.zeros(N,int); np.add.at(v,np.array(pre+[int(t) for t in p]),1); return cap-v
W=[(int(m[1]),m[2]) for m in re.finditer(r'잎 훑기 (\d+) (\S)',open('lp/night9.log',errors='replace').read())]; W=sorted(set(W)); U=[json.loads(l) for l in open(f'lp/{A}.one')]; no=set(open('lp/nyleaf.no').read().split()); tr=collections.Counter(open('lp/nyleaf.try').read().split())
K=[e.gi[w] for w in ('첩첩','늠균','면억','겅겅','면긍','면쟁','형성면','객객','긍휼','휼방지쟁','벽이지벽','급첩')]
for s in sorted({c for _,c in W}):
    w=[x for x,c in W if c==s]; a=np.array([vec(path(x)) for x in w]); u=[d for d in U if S[d[1]]==s and str(d[0]) not in no]; b=np.array([vec(d[4]) for d in u]); print('■',s,'푼 잎',len(w),'못 푼 잎',len(u),'그중 물어 본 것',sum(tr[str(d[0])]>0 for d in u)); 
    for x,v in zip(w,a): print('  ',x,' '.join(f'{e.g[g][0]}{v[g]}' for g in K),'깊이',len(path(x)))
    fa=(a>0).mean(0); fb=(b>0).mean(0); d=fb-fa; q=np.argsort(-abs(d))[:12]; print('   푼/못 푼:',' | '.join(f'{e.g[g][0]} {fa[g]:.2f}/{fb[g]:.2f}' for g in q))
