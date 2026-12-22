"""EXACT return game: from 면 with used set U, A plays x; can B force 면 back (or a stuck A) with real word consumption, never handing A anything else that escapes?
 forced(y,U): B to move at y. B wins the return game if some legal w -> 면, or -> p where every legal A word z leads to y' with forced(y',...). depth-limited, exact consumption."""
import sys, time; from facts2 import *; from dead2 import reduce
W=reduce(F,'면')[1]; by={}
for w in W: by.setdefault(w[0],[]).append(w)
tw={}
out=lambda s,U:[w for a in {s,conv(s)} for w in by.get(a,()) if w not in U]
CNT=[0]
def forced(y,U,d,memo):
    if d==0: return None
    k=(y,U,d)
    if k in memo: return memo[k]
    CNT[0]+=1; C=sorted(out(y,U),key=lambda w:(w[-1]!='면',len(out(w[-1],U)),w)); r=None; seen=set()
    for w in C:
        p=w[-1]; 
        if (p,) in seen: continue
        seen.add((p,))
        if p=='면': r=(w,{}); break
        if p==y and len(out(y,U))>6: continue
        V=U|{w}; A=out(p,V)
        if len(A)>8: continue
        sub={}; ok=True; st=set()
        for z in A:
            if z[-1]=='면': pass
            f=forced(z[-1],V|{z},d-1,memo)
            if f is None: ok=False; break
            sub[z]=f
        if ok: r=(w,sub); break
    memo[k]=r; return r
def lines(f,h=()):
    w,sub=f
    if not sub: return [h+(w,)]
    return [l for z,g in sub.items() for l in lines(g,h+(w,z))]
if __name__=='__main__':
    opened=[w for w in W if w[0]=='면']; tw={'면절정쟁','면후란넬'}
    for x in opened:
        if x in tw: continue
        for d in range(1,8):
            f=forced(x[-1],frozenset([x]),d,{})
            if f: break
        print(x,'되돌리기',f'{d}수' if f else '없음(7수 안)',[' '.join(l) for l in lines(f)][:4] if f else '',flush=True)
    # one 꾼 chain already spent
    used=frozenset('면억 억지꾼 꾼둑 둑슨 슨몽 몽탄면'.split()); print('꾼 길을 한 번 쓴 뒤 (면억으로)')
    for x in opened:
        if x in tw or x in used: continue
        for d in range(1,8):
            f=forced(x[-1],used|{x},d,{})
            if f: break
        print('  ',x,f'{d}수' if f else '없음(7수 안)',[' '.join(l) for l in lines(f)][:4] if f else '',flush=True)
