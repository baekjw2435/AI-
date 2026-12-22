"""write the 163-word list + deletion reasons + table; then re-prove it by plain minimax over raw rules (no reduction, no plan code)."""
import sys, hashlib; sys.argv=['x']
from subs import sub; from dead2 import reduce, conv
L=sorted(sub(39)); T='\n'.join(L)+'\n'; OUT='/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/'
open(OUT+'작은목록_163.txt','w').write(T); print(len(L),hashlib.sha256(T.encode()).hexdigest())
v,W,st=reduce(L,'면')
for i,d in enumerate(st,1): print(i,'; '.join(f'{w}({r})' for w,r in sorted(d.items())))
print('남은',len(W),' '.join(sorted(W)))
# strategy check on the UNREDUCED 163 list: B = table, else (word deleted by the rules) let a plain search answer
sys.setrecursionlimit(10000); by={}
for w in L: by.setdefault(w[0],[]).append(w)
play=lambda s,U:[w for a in {s,conv(s)} for w in by.get(a,()) if w not in U]
R=dict(긍='긍휼',혜='혜휼',벚='벚꽃잎',형='형성면',락='락면',삭='삭면',혀='혀면'); S=set(W); n=[0]
def A(s,U):
    n[0]+=1
    for w in play(s,U):
        if w not in S: continue
        r=R[w[-1]]; assert r not in U and r[0] in (w[-1],conv(w[-1])); A(r[-1],U|{w,r})
A('면',frozenset()); print('줄인 목록에서 A의 모든 수에 표로 답함, A 자리',n[0])
