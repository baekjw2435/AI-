# Theorem 3: play the written strategy of Y against EVERY word of X, raw rules, on a full-size list. Leaves = X stuck, or T1 with its hypothesis checked.
import sys; sys.path.insert(0,'.'); sys.setrecursionlimit(10000)
from lists import *; from thm3 import viol,Pset,maximal,outs
from collections import Counter
class Walk:
    def __init__(s,L):
        s.L=list(L); s.P=Pset(L); s.byf={}; s.stat=Counter(); s.maxd=0
        for w in s.L: s.byf.setdefault(w[0],[]).append(w)
    def legal(s,h,used):
        c=conv(h); return [w for w in s.byf.get(h,[])+(s.byf.get(c,[]) if c else []) if w not in used]
    def t1(s,h,used):
        """hypothesis of T1 at holder h: odd number of loops; no way back to h (둑지꽝 may be deleted when it is itself a T1-losing move)"""
        rem=[w for w in s.L if w not in used]
        ban=set()
        if h=='겅' and '둑지꽝' not in used:
            assert '꽝꽝' not in used and sum(w[0]==w[-1]=='꽝' for w in rem)==1 and all(w[0]=='꽝' for w in rem if w[-1]=='꽝' and w!='둑지꽝'); ban.add('둑지꽝')
        loops=[w for w in rem if w[-1]==h and w[0]==h]; assert len(loops)%2==1,(h,loops)
        seen={h}; q=[h]
        for x in q:
            for w in s.legal(x,used):
                if w in ban or w in loops: continue
                assert w[-1]!=h,('way back',h,w)
                if w[-1] not in seen: seen.add(w[-1]); q.append(w[-1])
        s.stat['T1 leaf '+h]+=1
    def reply(s,h,used):
        fresh='둑슨' not in used
        A={w[-1]:w for w in s.legal(h,used)}
        if h=='첩': return '첩첩'
        if h=='몽': return '몽탄면' if '몽탄면' not in used else '몽둥이춤'
        if h=='꾼': return A['둑']
        if h=='둑': return '둑슨'
        if h=='름': return '늠름'
        if h=='객' and h not in s.P: return '객꾼' if fresh else '객객'
        if h in s.P: return [w for w in s.legal(h,used) if w[-1]=='면'][0]
        if h=='균': return A['탁'] if (not fresh and '탁' in A and '탁' not in s.P) else '균핵균'
        if h=='탁': return A['꾼']
        raise AssertionError('no rule for '+h)
    def X(s,h,used,d):  # X to move, must lose
        s.stat['X nodes']+=1; s.maxd=max(s.maxd,d); ms=s.legal(h,used)
        if not ms: s.stat['X stuck']+=1; return
        for w in ms:
            u=used|{w}; t=w[-1]; s.stat['X words tried']+=1
            if t=='꽝' or (t=='겅' and w=='면겅'): s.t1(t,u); continue
            r=s.reply(t,u); assert r in s.legal(t,u),(sorted(u),t,r)
            s.X(r[-1],u|{r},d+2)
if __name__=='__main__':
    from core import core
    F=load('full'); from add1 import X as X39
    B=[w for w in F if w not in X39]
    tests=[(k,load(k)) for k in(16,20,24,28)]+[('max2868',sorted(maximal(F))),('core of 2909',sorted(core(B,'면')[1]))]
    for n,L in tests:
        v=viol(L); W=Walk(L); W.X('면',frozenset(),0); print(n,len(L),'hyp ok' if not v else v,dict(W.stat),'longest line',W.maxd,flush=True)
    for n,L in [(32,load(32)),('full',F)]:
        try: Walk(L).X('면',frozenset(),0); print(n,'strategy survives?!')
        except (AssertionError,KeyError,IndexError) as e: print(n,'strategy breaks:',str(e)[:200])
