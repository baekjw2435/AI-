"""state-independent reduction of the real dictionary.
 S = active words. rules, iterated:
 A) isolated odd loop: x has one active loop l (playable only at x) and exactly one active non-loop in-word u -> u loses for whoever plays it (steal lemma). delete u
 B) x has no active word -> x is L*: any word into x wins ("terminal")
 C) node z with an active word into an L* node is W*: every active word INTO z loses -> delete; the other words of z are irrelevant -> delete those playable only at W* nodes
"""
from base import *
def reduce(words,start,log=None):
    S=set(words); log=log if log is not None else []
    nodes=set(w[-1] for w in S)|{start}
    Lst=set(); Wst={}
    def ow(x):
        c=conv(x); return [w for w in S if w[0]==x or w[0]==c]
    recv=collections.defaultdict(set)
    for x in nodes:
        recv[x].add(x); c=conv(x)
        if c: recv[c].add(x)
    while True:
        ch=False
        b=collections.defaultdict(list); inn=collections.defaultdict(list)
        for w in S: b[w[0]].append(w); inn[w[-1]].append(w)
        for x in sorted(nodes):
            o=b[x]+(b[conv(x)] if conv(x) else [])
            if x not in Lst and x not in Wst and not o: Lst.add(x); log.append((x,'L*','no active word')); ch=True
        for x in sorted(nodes):
            if x in Lst or x in Wst: continue
            o=b[x]+(b[conv(x)] if conv(x) else [])
            t=[w for w in o if w[-1] in Lst]
            if t: Wst[x]=t[0]; log.append((x,'W*',t[0])); ch=True
        if not ch:   # rule E: only an exclusive odd loop is left -> receiver plays it and the other has only losing words
            for x in sorted(nodes):
                if x in Lst or x in Wst: continue
                o=b[x]+(b[conv(x)] if conv(x) else [])
                if len(o)==1 and o[0][-1]==x and recv[o[0][0]]<={x} and x!=start: Wst[x]=o[0]; log.append((x,'W*','loop '+o[0])); ch=True
        if ch:
            for w in list(S):
                if w[-1] in Wst: S.discard(w); log.append((w,'del','into W* '+w[-1]))
                elif w[-1] not in Lst and all(z in Wst for z in recv[w[0]]): S.discard(w); log.append((w,'del','from W* '+w[0]))
            continue
        for x in sorted(nodes):
            if x in Lst or x in Wst or x==start: continue
            o=b[x]+(b[conv(x)] if conv(x) else [])
            lp=[w for w in o if w[-1]==x]
            en=[w for w in inn[x] if w not in lp]
            if len(lp)==1 and len(en)==1 and recv[lp[0][0]]<={x}:
                S.discard(en[0]); log.append((en[0],'del','last entry to isolated loop '+lp[0])); ch=True;break
        if not ch: return S,Lst,Wst,log
if __name__=='__main__':
    S,L,Ws,log=reduce(W,'면')
    for l in log:
        if l[1]!='del' or 'loop' in l[2]: print(*l)
    print(len(W),'->',len(S),'L*',L,'W*',Ws)
    print('first moves left',[w for w in out('면') if w in S],'deleted',[w for w in out('면') if w not in S])
