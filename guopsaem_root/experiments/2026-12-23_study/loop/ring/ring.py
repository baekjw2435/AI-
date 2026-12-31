"""ring.py : 되돌이 묶기. 상대가 `홈`(기본 면)을 받아 진다는 것을, 정해진 답(들어오는 단어 g와 되돌리는 단어 h의 짝)을 모두 뺀 작은 판에서 푼다.
정리: S는 글자 모임(홈 포함), 짝 (g_i,h_i)는 g_i: S→x_i, h_i: x_i→S 이고 h_i 의 출발 글자는 모두 S 밖. S에서 홈이 아닌 글자의 단어는 모두 짝에 들거나 늘 이기는 글자로 간다.
작은 판(짝을 모두 뺀 판)의 증명에서 N = {h_i 의 출발 글자, 홈 말고 S의 글자, 홈 말고 g_i 의 출발 글자}가 '진다'고 한 적이 없으면, 짝을 얼마나 되돌려 넣든 같은 답이다.
N의 글자마다 모르는 글자(HOLE)로 가는 단어를 하나씩 붙여 '진다'를 막는다."""
import sys,os,time,collections,subprocess; import numpy as np; sys.path[:0]=['.','lp','cross']; import eng; from naive import W as WW,acc
from scipy.optimize import milp,LinearConstraint,Bounds; from scipy.sparse import coo_matrix
class Board:
    def __init__(s,base):
        s.base=list(base); s.val,s.sup,ex,al=eng.static(base); s.S=sorted(x for x in ex if x not in s.val); s.ix={x:i for i,x in enumerate(s.S)}; g=collections.OrderedDict()
        for w in al:
            if w[-1] in s.ix and any(x in s.ix for x in acc[w]): g.setdefault((tuple(acc[w]),w[-1]),[]).append(w)
        s.g=list(g.values()); s.src=[[s.ix[x] for x in k[0] if x in s.ix] for k in g]; s.to=[s.ix[k[1]] for k in g]; s.cap=[len(v) for v in s.g]; s.out=collections.defaultdict(list); s.inn=collections.defaultdict(list)
        for i in range(len(s.g)):
            for x in s.src[i]: s.out[x].append(i)
            s.inn[s.to[i]].append(i)
def canon(b,home,tl=20,ban='',must='',wS=0.01,wF=1.0):
    """S와 짝을 고른다. 모자란 들어옴(rest)의 수를 가장 적게 한다. 홈이 아닌 S 글자의 남은 단어는 무게 wF"""
    n=len(b.S); m=len(b.g); h=b.ix[home]; re={h}; fr=[h]
    while fr: q=list({b.to[g] for y in fr for g in b.out[y] if b.to[g] not in re}); re|=set(q); fr=q
    U=sorted(re); k={y:i for i,y in enumerate(U)}; nU=len(U); GG=[g for g in range(m) if b.to[g] in k and any(x in k for x in b.src[g])]; nv=nU; zi={}; ri={}
    for g in GG:
        zi[g]=nv; nv+=1
        for x in b.src[g]:
            if x in k: ri[g,x]=nv; nv+=1
    kk=nv; nv+=nU; I=[];J=[];D=[];lo=[];hi=[]
    def add(d,a,c):
        r=len(lo); lo.append(a); hi.append(c)
        for q,z in d.items(): I.append(r); J.append(q); D.append(z)
    EN=collections.defaultdict(list); RR=collections.defaultdict(list)
    for g in GG:
        t=b.to[g]; c=b.cap[g]; xs=[x for x in b.src[g] if x in k]; EN[t].append(g)
        for x in xs: add({zi[g]:1,k[x]:-1},0,np.inf); add({ri[g,x]:1,k[t]:-c},-np.inf,0); RR[x].append(g)
        add({ri[g,x]:1 for x in xs},0,c)
        for s_ in xs:
            for x in xs: add({ri[g,x]:1,k[s_]:c},-np.inf,c)
    for x in U:
        e={zi[g]:b.cap[g] for g in EN[x]}; M=sum(e.values())
        if not M: continue
        d=dict(e); d.update({ri[g,x]:-1 for g in RR[x]}); d[k[x]]=d.get(k[x],0)-M; d[kk+k[x]]=-1; add(d,-np.inf,0); d=dict(e); d[k[x]]=M; d[kk+k[x]]=-1; add(d,-np.inf,M)
    c=np.zeros(nv); c[kk:]=1; c[:nU]=wS; lb=np.zeros(nv); ub=np.ones(nv); lb[k[h]]=1
    for (g,x),i in ri.items(): ub[i]=b.cap[g]
    ub[kk:]=np.inf
    for z in ban:
        if z in b.ix and b.ix[z] in k: ub[k[b.ix[z]]]=0
    for z in must:
        if z in b.ix and b.ix[z] in k: lb[k[b.ix[z]]]=1
    it=np.zeros(nv); it[:nU]=1; r=milp(c,constraints=LinearConstraint(coo_matrix((D,(I,J)),shape=(len(lo),nv)).tocsr(),lo,hi),bounds=Bounds(lb,ub),integrality=it,options=dict(time_limit=tl))
    if r.x is None: return None
    S={U[i] for i in range(nU) if r.x[i]>.5}; P=[]; rest=[]; left=collections.Counter({g:b.cap[g] for g in range(m)}); ents=[]
    for x in U: # 들어옴마다 답을 하나씩 물린다(홈 밖에서 들어온 것 먼저). 두 글자가 나눠 쓰는 답은 늘임길로 맞춘다
        ents+=[(g,x) for g in b.inn[x] if any(y in S for y in b.src[g]) for _ in range(b.cap[g])]
    ents.sort(key=lambda q:b.src[q[0]]==[h]); slot={}; own=[[] for _ in ents]
    for i,(g,x) in enumerate(ents):
        if x not in S: own[i]=[(v,j) for v in sorted(b.out[x],key=lambda v:(len(b.src[v]),b.to[v]!=h)) if b.to[v] in S and not any(y in S for y in b.src[v]) for j in range(b.cap[v])]
    def aug(i,seen):
        for q in own[i]:
            if q in seen: continue
            seen.add(q)
            if q not in slot or aug(slot[q],seen): slot[q]=i; return True
        return False
    for i in range(len(ents)): aug(i,set())
    got={i:q[0] for q,i in slot.items()}
    for i,(g,x) in enumerate(ents):
        if i in got: P.append((g,got[i]))
        else: rest.append(g)
    return r.fun,S,P,rest,r.status
def check(b,home,S,P,rest):
    """정리의 조건을 따로 다시 본다. 돌려줌: '진다'고 해서는 안 되는 글자 N"""
    h=b.ix[home]; use=collections.Counter(g for p in P for g in p); assert all(c<=b.cap[g] for g,c in use.items()); ent=collections.Counter(g for g,_ in P)+collections.Counter(rest); assert h in S
    for g,v in P: x=b.to[g]; assert any(y in S for y in b.src[g]) and x not in S and x in b.src[v] and b.to[v] in S and not any(y in S for y in b.src[v]),(b.g[g],b.g[v])
    for s in S:
        for g in b.out[s]: assert ent[g]==b.cap[g],(b.S[s],b.g[g])
    N={x for _,v in P for x in b.src[v]}|(S-{h})|{x for g,_ in P for x in b.src[g]}; N.discard(h); return N
def small(b,home,S,P,rest,N,back=0):
    """작은 판을 풀이기 입력으로 적는다. 홈이 아닌 S 글자의 남은 단어 f: s→t 는 s에서 지우고, 홈에서 t의 그림자 글자 t'(t의 단어를 그대로 쓰되 '진다'는 못 함)로 가는 단어로 옮긴다"""
    h=b.ix[home]; left=list(b.cap)
    for g,v in P: left[g]-=1; left[v]-=1
    ne=len(b.S); src=[list(x) for x in b.src]; G=[]; sh={}; names=list(b.S); rc=collections.Counter(rest); mv={g for g in rc if any(y in S and y!=h for y in b.src[g])}
    for g in mv: sh.setdefault(b.to[g],None)
    for t in sh: sh[t]=ne; ne+=1; names.append(b.S[t]+"'")
    for g in range(len(b.g)):
        if left[g]<=0: continue
        if g in mv: G.append((sorted(set(y for y in src[g] if y not in S)|{h}),sh[b.to[g]],left[g],g)); continue
        G.append((src[g]+[sh[x] for x in src[g] if x in sh],b.to[g],left[g],g))
    for g in mv:      # 옮긴 단어의 출발 글자가 그림자 글자이기도 하면 그림자에서도 낼 수 있어야 한다(그림자를 받는 쪽은 우리이고, 우리는 옮긴 단어를 못 쓰니 빼 둔다)
        pass
    NN=set(N)|{sh[t] for t in sh}
    hole=ne; ne+=1; names.append('?')
    for x in sorted(NN): G.append(([x],hole,1,-1))
    L=[f"{len(s_)} {' '.join(map(str,s_))} {t} {c} {c}" for s_,t,c,_ in G]
    return f"{ne} {len(L)}\n"+'\n'.join(L)+'\n',hole,G,names
if __name__=='__main__':
    import argparse; a=argparse.ArgumentParser(); a.add_argument('--base',default=''); a.add_argument('--home',default='면'); a.add_argument('--secs',type=float,default=30); a.add_argument('--tl',type=float,default=20); a.add_argument('--ban',default=''); a.add_argument('--must',default=''); a.add_argument('--exe',default='lp/coreZ69'); a.add_argument('--opt',default=''); a.add_argument('--wS',type=float,default=.01); a=a.parse_args(); t0=time.time()
    b=Board([w for w in a.base.split(',') if w]); print('글자',len(b.S),'묶음',len(b.g),'단어',sum(b.cap),flush=True); nm=lambda g:b.g[g][0]; c=canon(b,a.home,a.tl,a.ban,a.must,a.wS)
    if c is None: print('짝을 못 찾음'); sys.exit()
    f,S,P,rest,st=c; N=check(b,a.home,S,P,rest); print(f'{time.time()-t0:.0f}초 짝',len(P),'S',''.join(b.S[x] for x in S),'| N',''.join(b.S[x] for x in sorted(N)),'| 남은 갈림',' '.join(map(nm,rest)),'| 상태',st,f'{f:.2f}'); print('  짝:',' '.join(nm(g)+'→'+nm(v) for g,v in P),flush=True)
    T,hole,G,names=small(b,a.home,S,P,rest,N); p=subprocess.Popen([a.exe,str(a.secs),'6','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); p.stdin.write(T); [p.stdin.write('-20 '+o+'\n') for o in (a.opt+f';HOLE {hole}').split(';') if o.strip()]; p.stdin.write(f"{b.ix[a.home]} 0\n"); p.stdin.flush(); l=p.stdout.readline(); print('답(홈을 받은 쪽)',l[:260],f'{time.time()-t0:.0f}초')
