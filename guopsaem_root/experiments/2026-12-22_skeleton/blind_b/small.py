import itertools
from test_core import *
def srch(syl,maxn,cond):
    pairs=[(a,b) for a in syl for b in syl]
    for n in range(1,maxn+1):
        for ws in itertools.combinations_with_replacement(pairs,n):
            if any(ws.count(p)>1 for p in ws if p[0]==p[1]): continue
            x=cond(list(ws))
            if x: return [''.join(w) for w in ws],x
    return None
# A: loop at 마, exactly one / two other words into 마, receiver of 마 loses
def f(k):
    def c(ws):
        if ('마','마') not in ws: return
        if sum(1 for w in ws if w[1]=='마' and w[0]!='마')!=k: return
        win,mv,to=game(ws)
        if not win('마',0): return 'receiver of 마 loses; words left into 마: %d'%k
    return c
print('re-enterable, 3 syll',srch('마가다',7,f(1)))
# R1 with two in-words from a start: entering by a is winning
def g(ws):
    if ('마','마') not in ws: return
    inn=[i for i,w in enumerate(ws) if w[1]=='마' and w[0]!='마']
    if len(inn)!=2: return
    win,mv,to=game(ws)
    for a in inn:
        if not win('마',1<<a): return 'playing %s wins although 마마 unused'%''.join(ws[a])
print('two in-words',srch('마가다',7,g))
# no loop: v never re-enterable but receiver loses
def h(ws):
    if ('마','마') in ws or not any(w[0]=='마' for w in ws) or any(w[1]=='마' for w in ws): return
    win,mv,to=game(ws)
    if not win('마',0): return 'no loop, receiver of 마 loses'
print('no loop',srch('마가다',5,h))
# dueum: loop 낙낙 at 낙, nothing else ends in 낙, but something ends in 락
def d(ws):
    if ('낙','낙') not in ws or any(w[1]=='낙' and w[0]!='낙' for w in ws): return
    win,mv,to=game(ws)
    if not win('낙',0): return 'receiver of 낙 loses, nothing but 낙낙 ends in 낙'
print('dueum steal',srch('낙락가',6,d))
def p(ws):
    win,mv,to=game(ws)
    for i,a in enumerate(ws):
        for j,b in enumerate(ws):
            if a[0]=='낙' and a[1]=='가' and b==('가','락'):
                for s in '낙락가':
                    if win(s,0)!=win(s,1<<i|1<<j): return 'start %s: %s, after deleting %s,%s: %s'%(s,win(s,0),''.join(a),''.join(b),win(s,1<<i|1<<j))
print('dueum pair',srch('낙락가',5,p))
# loop playable from another syllable: v=낙 vs start 락
