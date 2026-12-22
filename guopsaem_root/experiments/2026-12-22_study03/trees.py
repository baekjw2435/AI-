"""INDEPENDENT RETURN TREES.  For every visit v (a word A may play at 면 or at 휼) find a tree T_v: whatever A plays, B hands 면 back (or A is stuck).
Compatibility: a word B uses in T_v is never usable by anybody in another tree.  Then B can answer every excursion in any order -> A loses if only these first words are used."""
import sys, random, time, json; from facts2 import conv
F=open('dict.txt').read().split(); BY={}
for w in F: BY.setdefault(w[0],[]).append(w)
PL={}
def pl(s):
    if s not in PL: PL[s]=[w for a in {s,conv(s)} for w in BY.get(a,())]
    return PL[s]
CR0=frozenset('넬슨 둑슨 몽꾼 벳짚 긍휼 혜휼'.split())
class Lim(Exception): pass
def find(y,used,forb,crit,d,rng,cnt,maxA):
    """tree (w, {a: subtree}) or None. forb: words B may not use; crit: words A must not be able to use."""
    cnt[0]-=1
    if cnt[0]<0: raise Lim
    C=[w for w in pl(y) if w not in used and w not in forb]
    M=[w for w in C if w[-1]=='면']
    if M: return (rng.choice(M),None)
    if d<=1: C=[w for w in C if all(a in used or a==w for a in pl(w[-1]))]
    C.sort(key=lambda w:(len(pl(w[-1]))+rng.random()*3))
    for w in C:
        U=used|{w}; A=[a for a in pl(w[-1]) if a not in U]
        if len(A)>maxA or any(a[-1]=='면' or a in crit for a in A): continue
        T={}
        for a in sorted(A,key=lambda a:len(pl(a[-1]))):
            t=find(a[-1],U|{a},forb,crit,d-1,rng,cnt,maxA)
            if t is None: break
            T[a]=t
        else: return (w,T)
    return None
def words(t,B,A):
    w,T=t; B.add(w)
    for a,s in (T or {}).items(): A.add(a); words(s,B,A)
def leaves(t): return 1 if not t[1] else sum(leaves(s) for s in t[1].values())
def deep(y,used,forb,crit,rng,budget,D=9,maxA=9):
    for d in range(1,D+1):
        cnt=[budget]
        try: t=find(y,used,forb,crit,d,rng,cnt,maxA)
        except Lim: return None
        if t: return t
    return None
def attempt(V,rng,budget,fix={}):
    """V: list of A-words to answer"""
    out={}; Bs=set(); As=set()
    for v in V:
        t=deep(v[-1],frozenset([v]),(Bs|As|CR0)-({'둑슨'} if '둑슨' not in Bs else set()),Bs|CR0,rng,budget)
        if t is None: return out,v
        B=set();A={v}; words(t,B,A); assert not(B&(Bs|As)) and not (A&Bs); out[v]=t; Bs|=B; As|=A
    return out,None
ORD='휼형 면쟁 면절정쟁 휼방지쟁 면억 면접시험 면착 면회객 면역첩'.split()
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2]); extra=sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3] else []; rng=random.Random(seed); t0=time.time(); best=0; n=0; fail={}
    while time.time()-t0<T:
        V=extra+ORD if rng.random()<.5 else ORD+extra; V=V[:]; 
        if rng.random()<.8: rng.shuffle(V)
        if fail and rng.random()<.6: V.sort(key=lambda v:-fail.get(v,0)+rng.random()*max(fail.values())*.3)
        o,f=attempt(V,rng,rng.choice((300,2000,8000))); n+=1
        if f: fail[f]=fail.get(f,0)+1
        if len(o)>best:
            best=len(o); print(seed,'%.0fs'%(time.time()-t0),best,'/',len(V),'못 찾은',f,flush=True)
            if f is None: json.dump(o,open(f'trees_{"_".join(extra) or "base"}.json','w'),ensure_ascii=False); print('성공',{v:leaves(t) for v,t in o.items()}); break
    print(seed,'시도',n,'막힌 곳',sorted(fail.items(),key=lambda t:-t[1])[:6])
