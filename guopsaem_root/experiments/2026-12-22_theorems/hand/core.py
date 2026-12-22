# readable live core with rules (1)-(3) + one-door rule, my own python implementation (word level)
import sys; sys.path.insert(0,'.')
from lists import *
from collections import Counter,defaultdict
def core(W,cur,onedoor=True,scc=False):
    """W: iterable of words. returns (labels, words left, log). vertex=held syllable; merged by playable set not done."""
    W=set(W); lab={}; log=[]
    starts={w[0] for w in W}
    def src(w): # syllables from which w is playable among reachable
        return [s for s in reach if w[0] in (s,conv(s))]
    while True:
        # reachable syllables through unlabelled ones
        reach={cur}; q=[cur]
        idx=defaultdict(list)
        for w in W: idx[w[0]].append(w)
        for s in q:
            for w in idx.get(s,[])+(idx.get(conv(s),[]) if conv(s) else []):
                if w[-1] not in reach: reach.add(w[-1]); q.append(w[-1])
        S={w:src(w) for w in W}; W={w for w in W if S[w]}
        ch=False
        by=defaultdict(list)
        for w in sorted(W):
            if len(S[w])==1: by[S[w][0],w[-1]].append(w)
        for (u,v),L in sorted(by.items()):
            if u==v and len(L)>1: 
                k=len(L)-len(L)%2; W-=set(L[:k]); log.append(('loops',L[:k])); ch=True
            elif u<v and (v,u) in by:
                R=by[v,u]; k=min(len(L),len(R)); W-=set(L[:k])|set(R[:k]); log.append(('pair',L[:k],R[:k])); ch=True
        if ch: continue
        suc=defaultdict(set); lp=Counter(); sh=Counter(); inn=defaultdict(list)
        for w in W:
            for s in S[w]:
                if s==w[-1]: (lp if len(S[w])==1 else sh)[s]+=1
                else: suc[s].add(w[-1])
            if any(s!=w[-1] for s in S[w]): inn[w[-1]].append(w)
        lab={}
        c=True
        while c:
            c=False
            for v in sorted(reach):
                if v in lab: continue
                t=[lab.get(x) for x in suc[v]]
                if 'L' in t: lab[v]='W'; c=True; log.append((v,'W','->L',[w for w in W if v in S[w] and lab.get(w[-1])=='L'][:2]))
                elif all(x=='W' for x in t) and not sh[v]: lab[v]='W' if lp[v] else 'L'; c=True; log.append((v,lab[v],'exits W, loops',lp[v]))
            if c: continue
            if onedoor:
                for v in sorted(reach):
                    if v in lab or v==cur or not lp[v] or sh[v]: continue
                    live=[w for w in inn[v] if any(s not in lab for s in S[w] if s!=v)]
                    if len(live)==1: lab[v]='W'; c=True; log.append((v,'W','ONE DOOR',live[0],[w for w in W if w[0]==w[-1]==v])); break
        if cur in lab: return lab,W,log
        n={w for w in W if lab.get(w[-1]) is None and any(s not in lab for s in S[w])}
        if n==W: return lab,W,log
        W=n
def show(W,cur):
    by=defaultdict(Counter)
    for w in W: by[w[0]][w[-1]]+=1
    return ' ; '.join(f"{s}:"+','.join(t+(str(c) if c>1 else '') for t,c in sorted(by[s].items())) for s in sorted(by))
if __name__=='__main__':
    for k in (20,24,28,32):
        l,W,log=core(load(k),'면'); print('==',k,'label',l.get('면'),'core',len(W)); 
        if k==20:
            for x in log: print('   ',x)
        print([x for x in log if 'ONE DOOR' in x]); print(show(W,'면'))
