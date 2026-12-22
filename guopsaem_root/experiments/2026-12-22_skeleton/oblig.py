"""Raw rules only. Build a complete reply strategy for B against every legal A move from 면, ending either in a proved win or in a listed position 'B holds a syllable whose loop word is unused'. Fewest listed positions."""
import sys; from functools import lru_cache
sys.setrecursionlimit(100000)
F=open('dict.txt').read().split()
def conv(s):
    o=ord(s)-0xAC00; i,r=divmod(o,588); v=r//28
    if i==5 and v in(2,6,7,12,17,20): return chr(0xAC00+11*588+r)
    if i==5 and v in(0,1,8,11,13,18): return chr(0xAC00+2*588+r)
    if i==2 and v in(6,12,17,20): return chr(0xAC00+11*588+r)
    return s
by={}
for w in F: by.setdefault(w[0],[]).append(w)
def raw(s): return by.get(s,[])+(by.get(conv(s),[]) if conv(s)!=s else [])
def mv(s,U): return [w for w in raw(s) if w not in U]
SY={w[-1] for w in F}
excl={s:[w for w in raw(s) if w[-1]==s and not any(t!=s and w[0] in (t,conv(t)) for t in SY)] for s in SY}
def loop(s,U): return [w for w in excl.get(s,[]) if w not in U]
def entries(s,U): return [w for w in F if w[-1]==s and w not in U and w not in excl[s]]
def proved(s,U): # receiver of s wins by the loop theorem
    return len(loop(s,U))==1 and not entries(s,U)
INF=10**6
# best(s,U,d): B to move at s; returns (cost, plan). lose(s,U,d): A to move at s.
def B(s,U,d,top=False):
    L=len(loop(s,U))==1
    if proved(s,U): return 0,('정리',s)
    best=(1,('목록',s,frozenset(U))) if L else (INF,None)
    if d<=0: return best
    for w in mv(s,U):
        if len(loop(w[-1],U|{w}))==1: continue          # do not hand A a syllable whose loop is unused
        c=A(w[-1],U|{w},d-1,best[0])
        if c[0]<best[0]: best=(c[0],('수',w,c[1]))
        if best[0]==0: break
    return best
def A(s,U,d,lim=INF):
    tot=0; P=[]; seen={}
    for w in mv(s,U):
        k=(w[0],w[-1])
        if k in seen: P.append((w,('같음',seen[k]))); continue
        seen[k]=w; c=B(w[-1],U|{w},d-1)
        tot+=c[0]; P.append((w,c[1]))
        if tot>=lim: return INF,None
    return tot,P
if __name__=='__main__':
    D=int(sys.argv[1]); obl=[]
    def show(P,ind):
        for w,p in P:
            t='  '*ind+f'A {w} → '
            q=p
            if q[0]=='같음': print(t+f'{q[1]}과 같음'); continue
            if q[0]=='정리': print(t+f'B가 {q[1]}: 고리 정리로 B 승'); continue
            if q[0]=='목록': obl.append((q[1],tuple(sorted(q[2])))); print(t+f'B가 {q[1]} [자리 {len(obl)}]'); continue
            print(t+f'B {q[1]}'+('  (A는 낼 단어 없음)' if not q[2] else '')); show(q[2],ind+1)
    c,P=A('면',frozenset(),D); print('목록 수',c); show(P,0); print(len(obl),len(set(obl)))
