"""목록 전략 + 흐름 판정. 지는 쪽 A가 글자 x0에서 둘 차례. B는 글자마다 정한 목록 순서대로 답한다.
A가 어떤 글자 y*에 (목록 길이+1)번째로 들어가는 길이 흐름으로도 불가능하면 B 승."""
import sys,time; sys.path[:0]=['lp','cross']; import numpy as np; from scipy.optimize import linprog; from scipy.sparse import coo_matrix; from acc import *
from ample import SRC,close
class FL:
    def __init__(s,U0,used,ev):
        us=set(U0)|set(used); s.al=[w for w in W if w not in us]; s.c=close(s.al); s.v=ev(list(used)); s.out=collections.defaultdict(list)
        for w in s.al:
            for y in SRC[w]: s.out[y].append(w)
        s.X={y for y in Sy if y not in s.c and s.v[y]=='L'}; s.Y={y for y in Sy if y not in s.c and s.v[y]=='W'}; s.loop={y:[w for w in s.out[y] if w[-1]==y and len(SRC[w])==1] for y in Sy}
        # 산 고리=승으로 놓은 닫힘이 못 정하는 작은 순환 글자
        m={y:'W' for y in Sy if len(s.loop[y])%2}; m.update(s.c); ch=True
        while ch:
            ch=False
            for y in Sy:
                if y in m: continue
                o=[m.get(w[-1]) for w in s.out[y] if w[-1]!=y]
                if 'L' in o: m[y]='W'; ch=True
                elif all(q=='W' for q in o): m[y]='L'; ch=True
        s.small={y for y in Sy if y not in m}; s.m=m; s.X={y for y in Sy if y not in s.c and m.get(y)=='L'}; s.Y={y for y in Sy if y not in s.c and m.get(y)=='W'}
        s.lst={}
        for y in s.Y:
            g=[w for w in s.out[y] if w[-1] in s.X]; g.sort(key=lambda w:(len({z[-1] for z in s.out[w[-1]] if z[-1] in s.Y}),w)); s.lst[y]=[(w,w[-1]) for w in g]
            if len(s.loop[y])%2: s.lst[y].append((s.loop[y][0],'^'+y))
    def exits(s,x):
        """x 또는 ^y(고리를 태운 뒤 A가 y에 선 자리)에서 A가 고를 수 있는 단어(이미 진 글자로 가는 것 제외)"""
        y=x[-1]; r=[]
        for w in s.out[y]:
            t=w[-1]
            if s.c.get(t)=='W': continue
            if t==y: 
                continue # 짝수 고리: 짝맞춤. 태운 뒤의 고리도 짝수
            if x[0]=='^' and t in s.X: continue # 목록에서 이미 다 쓴 단어
            r.append(w)
        return r
    def reach(s,x0):
        XX=[x0]; YY=[]; seen={x0}
        for x in XX:
            for w in s.exits(x):
                y=w[-1]
                if y not in s.Y: return None,None,w
                if y not in seen:
                    seen.add(y); YY.append(y)
                    for _,z in s.lst[y]:
                        if z not in seen: seen.add(z); XX.append(z)
        return XX,YY,None
    def lp(s,x0):
        XX,YY,b=s.reach(x0)
        if b: return 'X',b,None
        vi={}; E=[]
        for x in XX:
            for w in s.exits(x): vi[('e',x,w)]=len(vi)
        for y in YY:
            for k in range(len(s.lst[y])): vi[('r',y,k)]=len(vi)
        n=len(vi); xi={x:i for i,x in enumerate(XX)}; yi={y:len(XX)+i for i,y in enumerate(YY)}; R=[];C=[];V=[]
        for (t,a,b_),j in vi.items():
            if t=='e': R+= [xi[a],yi[b_[-1]]]; C+=[j,j]; V+=[-1,1]
            else: R+=[xi[s.lst[a][b_][1]],yi[a]]; C+=[j,j]; V+=[1,-1]
        Aeq=coo_matrix((V,(R,C)),shape=(len(XX)+len(YY),n)).tocsr(); R=[];C=[];V=[];q=0
        for y in YY:
            for k in range(len(s.lst[y])-1): R+=[q,q]; C+=[vi[('r',y,k+1)],vi[('r',y,k)]]; V+=[1,-1]; q+=1
        ub=[0]*q; bw=collections.defaultdict(list); [bw[w].append(j) for (t,a,w),j in vi.items() if t=='e']
        for w,js in bw.items():
            if len(js)>1: R+=[q]*len(js); C+=js; V+=[1]*len(js); ub.append(1); q+=1
        Aub=coo_matrix((V,(R,C)),shape=(q,n)).tocsr() if q else None; bad=[]; inv={j:k for k,j in vi.items()}
        for y in YY:
            beq=np.zeros(len(XX)+len(YY)); beq[xi[x0]]-=1; beq[yi[y]]+=1; bnd=[(0,1)]*n
            for k in range(len(s.lst[y])): bnd[vi[('r',y,k)]]=(1,1)
            z=linprog(np.ones(n),A_ub=Aub,b_ub=ub if q else None,A_eq=Aeq,b_eq=beq,bounds=bnd,method='highs')
            if z.status==0: bad.append((y,len(s.lst[y]),round(z.fun,1),{inv[j]:round(z.x[j],2) for j in range(n) if z.x[j]>1e-6}))
        return ('증명' if not bad else '샘'),bad,(len(XX),len(YY),n)
if __name__=='__main__':
    t0=time.time(); S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}
    for nm,U0,T in (('k형',NM+G+['꾼둑꾼둑'],S0('lp/nk.q')),('a형',NM+G,S0('lp/na_1.q'))):
        ev=EV(U0,'0'); f=FL(U0,[],ev); print(nm,'안 정해진 글자: 패',len(f.X),'승',len(f.Y),'작은 순환',''.join(sorted(f.small))); P=[];Q=[]
        for x in sorted(f.X):
            if time.time()-t0>(35 if nm=='k형' else 75): print('시간'); break
            r,b,z=f.lp(x); (P if r=='증명' else Q).append((x,r,T.get(x),(len(b),[(q[0],q[1]) for q in b][:4]) if r=='샘' else b,z))
        print(' 흐름으로 증명',[(p[0],p[2]) for p in P]); print(' 안 됨',Q[:14])
