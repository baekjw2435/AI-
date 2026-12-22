from g import *
from cl2 import LOOP,Sall,C0
SRC={w:[s for s in Sall if w in C0[s]] for w in W}   # syllables from which w is playable
def cascade(used,start,log=None):
    """alive words after: R1 (loop unused, only one other word ends in v -> that word loses, delete), R2 (syllable never receivable -> its words vanish)"""
    al={w for w in W if w not in used}
    # classes: treat syllables with the same move set as one vertex
    rep={}
    for s in Sall: rep[s]=min(t for t in Sall if C0[t]==C0[s])
    start=rep[start]
    while True:
        inn=collections.defaultdict(list)
        for w in al: inn[rep[w[-1]]].append(w)
        dele=set()
        for w in al:
            if not any(rep[s]==start or any(x is not w or True for x in inn[rep[s]] if not (x in LOOP and rep[x[-1]]==rep[s])) for s in SRC[w]): dele.add(w)
        if dele:
            al-=dele
            if log is not None: log.append(('R2 unreachable',sorted(dele)))
            continue
        hit=None
        for v in inn:
            if v==start: continue
            lp=[w for w in inn[v] if w in LOOP]; oth=[w for w in inn[v] if w not in LOOP]
            if len(lp)==1 and len(oth)==1: hit=(v,lp[0],oth[0]);break
        if not hit: break
        al.discard(hit[2])
        if log is not None: log.append(('R1',)+hit)
    inn=collections.defaultdict(list)
    for w in al: inn[rep[w[-1]]].append(w)
    lp=[w for w in inn[start] if w in LOOP]; oth=[w for w in inn[start] if w not in LOOP]
    return al,(len(lp)==1 and not oth),lp,oth
if __name__=='__main__':
    log=[];al,_,_,_=cascade(set(),'면',log); print('from 면: alive',len(al)); [print(x) for x in log]
    for w in moves('면'):
        log=[];al,win,lp,oth=cascade({w},w[-1],log)
        print(w,'alive',len(al),'receiver wins by steal' if win else '',lp,len(oth),oth[:12],'R1:',[x[3] for x in log if x[0]=='R1'])
