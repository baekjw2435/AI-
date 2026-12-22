"""Trusted conditional facts ("worlds") on the restricted board {면벚, 면사포구름}.  See claims + hand proofs in the docstrings of each world.
A world = (conditions on single words: used/free), boundary syllables with 1=receiver always wins, 2=receiver always loses, 3=opaque, special words.
Only LEGAL positions are meant (reached from 면 by legal play with the other 15 면-words used beforehand)."""
from pos import *
LINE='급수꾼 둑슨 슨몽 몽고주름'.split(); SIX='면벚 벚꽃잎 잎덧거름 늠쩍 쩍쩍 쩍하면'.split()
WORLDS=[
 dict(name='W3b',zero='면벚 늠름 늠균 늠급'.split(),one='면사포구름 늠쩍 쩍쩍 쩍하면'.split(),bd={'면':1,'름':2,'쩍':2},sp=[]),
 dict(name='W3c',zero='면벚 늠름 늠균'.split(),one='면사포구름 늠급 늠쩍 쩍쩍 쩍하면'.split()+LINE,bd={'면':1,'름':2,'쩍':2},sp=['급사면']+LINE),
 dict(name='W3',zero='면벚 늠름 늠균'.split(),one='면사포구름 늠급 늠쩍 쩍쩍 쩍하면'.split(),bd={'면':1,'름':3,'쩍':2},sp=['급사면']),
 dict(name='W2',zero='면사포구름 늠름 늠균 늠급'.split(),one=SIX+['창름'],ge1=['빠름'],bd={'면':1,'름':2,'쩍':3,'잎':1,'닢':1,'벚':3},sp=[]),
 dict(name='W2o',zero='면사포구름 늠름 늠균 늠급'.split(),one=SIX,bd={'면':1,'름':2,'쩍':3,'잎':3,'닢':3,'벚':3},sp=[]),
 dict(name='W1c',zero='면사포구름 늠름 늠균'.split(),one=SIX+['늠급','창름']+LINE,ge1=['빠름'],bd={'면':1,'름':2,'쩍':3,'잎':1,'닢':1,'벚':3},sp=['급사면']+LINE),
 dict(name='W1',zero='면사포구름 늠름 늠균'.split(),one=SIX+['늠급'],bd={'면':1,'름':3,'쩍':3,'잎':3,'닢':3,'벚':3},sp=['급사면']),
]
def compiled(b,names=None):
    o=[]
    for w in WORLDS:
        if names is not None and w['name'] not in names: continue
        c={}
        for x in w['zero']: assert len(b.g[b.gi[x]][1])==1,x; c[b.gi[x]]=(0,0)
        for x in w['one']: assert len(b.g[b.gi[x]][1])==1,x; c[b.gi[x]]=(1,1)
        for x in w['sp']: assert len(b.g[b.gi[x]][1])==1,x
        for x in w['one']: assert x in w['sp'] or w['bd'].get(x[-1]) in (1,2) or all(b.S[q] in w['bd'] for q in b.g[b.gi[x]][0][0]),(w['name'],x)
        for x in w.get('ge1',[]): assert w['bd'].get(x[-1]) in (1,2); c[b.gi[x]]=(1,len(b.g[b.gi[x]][1]))
        o.append(dict(name=w['name'],c=c,bd={b.ix[y]:v for y,v in w['bd'].items()},sp=[b.gi[x] for x in w['sp']]))
    return o
def setworlds(L,names=None):
    W=compiled(L.b,names); L.p.stdin.write(f"-11 {len(W)}\n"+''.join(f"{len(w['c'])} {' '.join(f'{g} {a} {b}' for g,(a,b) in w['c'].items())} {len(w['bd'])} {' '.join(f'{y} {v}' for y,v in w['bd'].items())} {len(w['sp'])} {' '.join(map(str,w['sp']))}\n" for w in W)); L.p.stdin.flush(); return W
