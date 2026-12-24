"""gadget.py : 둑 뒤 세계에서 '고리로 차례를 고를 수 있는 자리'로 강제로 갈 수 있는 길을 찾고, 그 자리로 되돌아올 수 있는 문 단어를 센다"""
import sys; sys.path[:0]=['.','lp','cross']
from lp.minb import minboard,labels,EX,IN,acc
K8='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(',')
D0=['둑슨','슨몽']; used0=frozenset(K8+D0)
def board(b,root): A,lam,why,lv=minboard(root,set(b),{'꽝':'W'},()); return A,lam
import functools
def loops(z,U): return [w for w in EX[z] if w[-1]==z and list(acc[w])==[z] and w not in U]
def gates(z,U,A,lam): return [w for w in IN[z] if w not in U and not (w[-1]==z and list(acc[w])==[z]) and any(s in A for s in acc[w]) ]
best={}
def me(z,U,d,A,lam,path):
    """내가 z에 있음. 돌려주는 값: (문 단어 모음 크기, 문 모음, 길) 가운데 가장 작은 것"""
    r=None
    if len(loops(z,U))%2==1:
        g=frozenset(gates(z,U,A,lam)); r=(len(g),g,path+['['+z+' 고리 '+'/'.join(loops(z,U))+']'])
    if d==0: return r
    for w in EX[z]:
        if w in U or lam.get(w[-1])=='W': continue
        if lam.get(w[-1])=='L': return (0,frozenset(),path+[w+'!'])
        q=opp(w[-1],U|{w},d-1,A,lam,path+[w])
        if q and (r is None or q[0]<r[0]): r=q
    return r
def opp(z,U,d,A,lam,path):
    G=frozenset(); P=[]; n=0
    mv=[w for w in EX[z] if w not in U and lam.get(w[-1])!='W']
    if len(mv)>4: return None
    for w in mv:
        if lam.get(w[-1])=='L': return None
        q=me(w[-1],U|{w},d,A,lam,[w])
        if q is None: return None
        G|=q[1]; P.append(' '.join(q[2]))
    return (len(G),G,path+['{'+' | '.join(P)+'}'])
if __name__=='__main__':
    for root,U in [('몽',used0),('락',used0|{'몽둥이춤','춤가락'})]:
        A,lam=board(U,root); A=A
        res=[]
        if len(loops(root,U))%2: g=gates(root,U,A,lam); print(root,'자체 고리 문',len(g),g)
        for w in EX[root]:
            if w in U or lam.get(w[-1])=='W': continue
            for d in (1,2):
                q=opp(w[-1],U|{w},d,A,lam,[w]) if lam.get(w[-1])!='L' else (0,(),[w])
                if q: res.append((q[0],d,' '.join(q[2]),sorted(q[1])))
        res.sort(key=lambda x:x[:2]); print('==',root,len(A)); [print(r[0],r[1],r[2][:300],r[3][:16]) for r in res[:12]]
