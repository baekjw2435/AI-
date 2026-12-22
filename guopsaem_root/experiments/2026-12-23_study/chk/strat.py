"""이기는 쪽 전략 나무. strat.py 'X+쓴' [@음절] depth"""
from sup import *
def groups(syl,used):
    u=set(used); o=[]
    for (src,z),ws in L.b.g:
        if L.b.ix[syl] in src:
            f=[w for w in ws if w not in u]
            if f: o.append((f[0],len(f)))
    return o
def size(): return len(L.last.split(' :')[1].split())
def best(used,syl):
    """이기는 수 모두: (받침 크기, 단어)"""
    r=[]
    for w,n in groups(syl,used):
        if L.ask2(used+[w],w[-1])=='L': r.append((size(),w,n))
    return sorted(r)
def show(used,syl,ind,depth,pfx=''):
    r=L.ask2(used,syl)
    if r=='?': print('  '*ind+pfx+'?'); return
    if r=='W':
        b=best(used,syl); w=b[0][1]
        print('  '*ind+pfx+f'[{syl} W] 이기는 수: '+' '.join(f'{x}({s})' for s,x,n in b[:8])+(f' …{len(b)}' if len(b)>8 else ''))
        if depth>0 and b[0][0]>12: show(used+[w],w[-1],ind+1,depth-1,w+' ')
    else:
        g=groups(syl,used); print('  '*ind+pfx+f'[{syl} L {size()}] 나감 '+' '.join(w+(f'×{n}' if n>1 else '') for w,n in g))
        if depth>0:
            for w,n in g: show(used+[w],w[-1],ind+1,depth-1,w+' ')
if __name__=='__main__':
    q,_,e=sys.argv[1].partition('+'); syl=sys.argv[2]; L_=int(sys.argv[3]); show(U(q,[w for w in e.split(',') if w]),syl,0,L_)
