"""clo2.py : 둑의 값을 따로 확인해 씨앗으로 넣는 고리 정리 닫힘. 못이 살아 있고 못둑이 남아 있으면 leak=True(못둑을 쓰는 샛길은 따로 따져야 함)."""
import sys
from clo import *
g1,g2,gm=gi['둑슨'],gi['슨몽'],gi['못둑']; D,M,S_,KK=ix['둑'],ix['몽'],ix['슨'],ix['꾼']; MO=ix['못']
ML=[last[g] in src[g] and len(src[g])>1 for g in range(N)]
_c={}
def dukW(av):
    if av[g1]<=0 or av[g2]<=0: return None
    a=list(av); a[g1]-=1; a[g2]-=1; return core(a,M,[None]*NS)[0][M]
def core(av,cur,lab,why=None,T=None):
    ex=[[(g,last[g]) for g in EX[y] if av[g]>0] for y in range(NS)]; nl=[sum(av[g] for g in LOOP[y]) for y in range(NS)]
    inn=[[(g,av[g],[t for t in src[g] if t!=y]) for g in INN[y] if av[g]>0] for y in range(NS)]
    mls=[sorted({t for g in LOOP[y] if av[g]>0 and ML[g] for t in src[g] if t!=y}) for y in range(NS)]   # 이 글자의 고리를 낼 수 있는 다른 글자
    todo=[y for y in range(NS) if lab[y] is None]
    while True:
        ch=True
        while ch:
            ch=False; nt=[]
            for y in todo:
                a=True; v=None
                for g,z in ex[y]:
                    q=None if ML[g] else lab[z]
                    if q is False: v=g; break
                    if q is None: a=False
                if v is not None:
                    lab[y]=True; ch=True
                    if why is not None: why[y]=('나',v)
                elif a and not any(lab[t] is None for t in mls[y]):
                    lab[y]=(nl[y]%2==1); ch=True
                    if why is not None: why[y]=('가',nl[y])
                else: nt.append(y)
            todo=nt
        if cur is None: R=set(todo)
        else:
            R={cur}; q=[cur]
            while q:
                y=q.pop()
                if lab[y] is not None and y!=cur: continue
                for g,z in ex[y]:
                    if (lab[z] is None or ML[g]) and z not in R: R.add(z); q.append(z)
        new=None
        for y in todo:
            if nl[y]%2==0 or y not in R or any(lab[t] is None for t in mls[y]): continue
            c=0
            for g,n,s0 in inn[y]:
                if any(lab[t] is None and t in R for t in s0): c+=n
            if c<=(0 if y==cur else 1):
                if T is not None and MO in R and lab[MO] is None:
                    lT,RT=T; w0=[g for g,n,s0 in inn[y] if any(lab[t] is None and t in R for t in s0)]
                    cT=sum(n for g,n,s0 in inn[y] if g not in w0 and any(lT[t] is None and t in RT for t in s0))+(sum(n for g,n,s0 in inn[y] if g in w0)-1 if w0 else 0)
                    if cT>0 or lT[y] is not None and False: blocked.add(y); continue
                new=y; break
        if new is None: return lab,R
        lab[new]=True; todo.remove(new)
        if why is not None: why[new]=('다',[G[g][0] for g,n,s0 in inn[new] if any(lab[t] is None and t in R for t in s0)])
blocked=set()
def closure2(av,cur=None,why=None,known=None,strict=False):
    s=dukW(av) if known is None else known
    lab=[None]*NS
    if s and cur!=D: lab[D]=True
    if why is not None and s: why[D]=('씨앗',None)
    T=None
    if strict and s and av[gm]>0:
        a=list(av); a[gm]-=1; a[g1]-=1; a[g2]-=1; T=core(a,M,[None]*NS)
    lab,R=core(av,cur,lab,why,T)
    if s and cur==D: lab[D]=True
    return lab,(MO in R and lab[MO] is None and av[gm]>0 and bool(s)),R
if __name__=='__main__':
    w={}; b,leak,R=closure2(AV,ix['면'],w,strict=len(sys.argv)>1); print('막은 고리',''.join(SL[y] for y in blocked)); print(lstr(b)); print('못 샛길',leak); print('살아 닿는 글자',len([y for y in R if b[y] is None]))
    for y,v in w.items():
        if v[0]!='가' or not b[y]: print(SL[y]+'LW'[b[y]],v[0],G[v[1]][0] if v[0]=='나' else v[1],end=' | ')
    print()
