"""목록 전략 + 흐름 판정(두 자리판). A자리 (x,'A'), B자리 (y,'B'), 고리를 태운 뒤 A자리 (y,'^'). 단어는 모두 합쳐 한 번만."""
import sys,time,random; sys.path[:0]=['lp','cross']; import numpy as np; from scipy.optimize import linprog; from scipy.sparse import coo_matrix; from acc import *
from ample import SRC,close
class FL2:
    def __init__(s,U0,used=()):
        us=set(U0)|set(used); s.al=[w for w in W if w not in us]; s.c=close(s.al); s.out=collections.defaultdict(list)
        for w in s.al:
            for y in SRC[w]: s.out[y].append(w)
        s.loop={y:[w for w in s.out[y] if w[-1]==y] for y in Sy}; m={y:'W' for y in Sy if len(s.loop[y])%2}; m.update(s.c); ch=True
        while ch:
            ch=False
            for y in Sy:
                if y in m: continue
                o=[m.get(w[-1]) for w in s.out[y] if w[-1]!=y]
                if 'L' in o: m[y]='W'; ch=True
                elif all(q=='W' for q in o): m[y]='L'; ch=True
        s.m=m; s.small={y for y in Sy if y not in m}; s.X={y for y in Sy if y not in s.c and m.get(y)=='L'}; s.Y={y for y in Sy if y not in s.c and m.get(y)=='W'}
        s.sv={y:s.trail(y,frozenset()) for y in s.small}; s.lst={}
        for y in s.Y|s.small:
            nx=lambda w:len({z[-1] for z in s.out[w[-1]] if s.c.get(z[-1])!='W'})
            g=sorted([w for w in s.out[y] if w[-1] in s.X],key=lambda w:(nx(w),w)); h=sorted([w for w in s.out[y] if w[-1] in s.small],key=lambda w:(s.trail(w[-1],frozenset([w])),nx(w),w))
            s.lst[y]=g+(h if y in s.small else [w for w in h if not s.trail(w[-1],frozenset([w]))])
            if len(s.loop[y])%2: s.lst[y].append(s.loop[y][0])
        s.memo={}
    def trail(s,y,u):
        """작은 순환만의 정확한 값(산 고리=승)"""
        if not hasattr(s,'tm'): s.tm={}
        k=(y,u)
        if k in s.tm: return s.tm[k]
        r=False
        for w in s.out[y]:
            if w in u or w[-1]==y: continue
            t=s.m.get(w[-1])
            if t=='L' or (t is None and not s.trail(w[-1],u|{w})): r=True; break
        s.tm[k]=r; return r
    def tgt(s,y,w): return (y,'^') if w[-1]==y else (w[-1],'A')
    def exits(s,n):
        y,k=n; r=[]
        for w in s.out[y]:
            t=w[-1]
            if s.c.get(t)=='W' or (t==y and len(SRC[w])==1): continue
            if k=='^' and w in s.lst[y]: continue
            r.append(w)
        return r
    def graph(s,x0):
        A=[(x0,'A')]; B=[]; seen=set(A)
        for a in A:
            for w in s.exits(a):
                b=(w[-1],'B')
                if w[-1] in s.X or s.c.get(w[-1])=='L': return A,B,(a[0],w)
                if b in seen: continue
                seen.add(b); B.append(b)
                for v in s.lst[b[0]]:
                    z=s.tgt(b[0],v)
                    if z not in seen: seen.add(z); A.append(z)
        return A,B,None
    def lp(s,x0,first=False):
        A,B,b=s.graph(x0)
        if b: return '막힘',b,None
        vi={}; use=collections.defaultdict(list); R=[];C=[];V=[]; ix={n:i for i,n in enumerate(A+B)}
        for a in A:
            for w in s.exits(a): j=vi[('e',a,w)]=len(vi); use[w].append(j); R+=[ix[a],ix[(w[-1],'B')]]; C+=[j,j]; V+=[-1,1]
        for b in B:
            for w in s.lst[b[0]]: j=vi[('r',b,w)]=len(vi); use[w].append(j); R+=[ix[s.tgt(b[0],w)],ix[b]]; C+=[j,j]; V+=[1,-1]
        n=len(vi); Aeq=coo_matrix((V,(R,C)),shape=(len(ix),n)).tocsr(); R=[];C=[];V=[];ub=[];q=0
        for b in B:
            l=s.lst[b[0]]
            for k in range(1,len(l)):
                R+=[q]; C+=[vi[('r',b,l[k])]]; V+=[1]
                for j in use[l[k-1]]: R+=[q]; C+=[j]; V+=[-1]
                ub.append(0); q+=1
        for w,js in use.items():
            if len(js)>1: R+=[q]*len(js); C+=js; V+=[1]*len(js); ub.append(1); q+=1
        Aub=coo_matrix((V,(R,C)),shape=(q,n)).tocsr(); bad=[]; inv={j:k for k,j in vi.items()}
        for b in B:
            beq=np.zeros(len(ix)); beq[ix[(x0,'A')]]-=1; beq[ix[b]]+=1; l=s.lst[b[0]]
            # b에 들어갔는데 목록이 모두 쓰인 상태
            R2=[];C2=[];V2=[]
            for i,w in enumerate(l):
                for j in use[w]: R2.append(i); C2.append(j); V2.append(1)
            from scipy.sparse import vstack
            Ae=vstack([Aeq,coo_matrix((V2,(R2,C2)),shape=(len(l),n)).tocsr()]) if l else Aeq; be=np.concatenate([beq,np.ones(len(l))])
            z=linprog(np.ones(n),A_ub=Aub,b_ub=ub,A_eq=Ae,b_eq=be,bounds=(0,1),method='highs')
            if z.status==0:
                bad.append((b[0],len(l),round(z.fun,1),{inv[j]:round(z.x[j],2) for j in range(n) if z.x[j]>1e-6}))
                if first: break
        return ('증명' if not bad else '샘'),bad,(len(A),len(B),n)
def main():
    t0=time.time(); S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}
    for nm,U0,T in ((('k형',NM+G+['꾼둑꾼둑'],S0('lp/nk.q')),) if sys.argv[1]=='k' else (('a형',NM+G,S0('lp/na_1.q')),)):
        f=FL2(U0); print(nm,'패',len(f.X),'승',len(f.Y),'작은 순환',''.join(sorted(f.small)),'그 값(승)',''.join(y for y in sorted(f.small) if f.sv[y])); P=[];Q=[]
        for x in sorted(f.X|{y for y in f.small if not f.sv[y]}):
            if time.time()-t0>85: print('시간'); break
            r,b,z=f.lp(x); (P if r=='증명' else Q).append((x,r,T.get(x),(len(b),[(q[0],q[1]) for q in b][:6]) if r=='샘' else b,z))
        print(' 흐름으로 증명',len(P),[(p[0],p[2]) for p in P]); print(' 안 됨',len(Q),Q[:20])
if __name__=='__main__': main()
