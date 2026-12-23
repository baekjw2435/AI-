"""보호 판: 문을 막 지난 진짜 판, 첫 단어는 S 하나만 남음. B는 보호 고리를 스스로 쓰지 않고 A에게 고리 글자를 넘기지 않기로 한다(넘기면 A 승으로 침). 그동안 면을 받으면 진다.
여기서 B가 이기면 진짜 판에서도 B가 이긴다(한 단어 판의 면=패, 보호 고리가 남은 동안 면S가 지는 수라는 사실을 쓴다)."""
import sys,time,subprocess; sys.path[:0]=['lp','cross']; from eo import W,Sy,acc,du,collections
PR={'벚':['늠름','욱욱'],'사포구름':['늠름'],'역첩':['첩첩'],'회객':['객객']}
class Prot:
    def __init__(s,S,used,tt=8,live=100000):
        s.S=S; us=set(used); PL=set(PR[S]) if S else set(); s.T={x for x in Sy if any(p[0]==x or p[0]==du(x) for p in PL)}; al=[w for w in W if w not in us and w[0]!='면']
        s.ex={x:[w for w in al if x in acc[w]] for x in Sy}; ok=[x for x in Sy if x!='면' and s.ex[x]]; s.ix={x:i for i,x in enumerate(ok)}; n=len(ok); Z=2*n; g=collections.OrderedDict()
        for w in al:
            sr=tuple(s.ix[x] for x in acc[w] if x in s.ix)
            if sr: g.setdefault((sr,w[-1],w in PL),[]).append(w)
        L=[]; s.cw={}; s.g=[]
        for (sr,t,p),ws in g.items():
            i=len(L); s.g.append(ws)
            for w in ws: s.cw[w]=i
            k=len(ws); a=s.ix.get(t); a=(Z,Z) if a is None else (2*a+1,2*a); vb=(t not in s.T) and not p
            if p: L.append(f"0 {Z} {k} {k}"); L.append(f"0 {Z} {k} {k}"); continue
            L.append(f"{len(sr)} {' '.join(str(2*x) for x in sr)} {a[0]} {k} {k}"); L.append(f"{len(sr)} {' '.join(str(2*x+1) for x in sr)} {a[1]} {k} {k}" if vb else f"0 {a[1]} {k} {k}")
        for x in s.T: L.append(f"1 {2*s.ix[x]} {Z} 1 1"); L.append(f"0 {Z} 1 1")
        s.p=subprocess.Popen(['./lp/coreR','5',str(tt),'3000','0'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); s.p.stdin.write(f"{2*n+1} {len(L)}\n"+'\n'.join(L)+f'\n-20 LIVE {live}\n'); s.n=n; s.E=len(L)
    def ask(s,used,y,bt,t):
        u=[s.cw[w] for w in used if w in s.cw]; s.p.stdin.write(f"-2 {t}\n{2*s.ix[y]+bt} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); s.last=s.p.stdout.readline(); r=s.last[0]
        return '?' if r=='?' else ('B' if (r=='W')==bool(bt) else 'A')
FW=[w for w in W if w[0]=='면']; D=['꾼둑','둑슨','슨몽']
if __name__=='__main__':
    T,t=float(sys.argv[1]),float(sys.argv[2])
    for S in sys.argv[3].split(','):
        q=Prot(S,D); o=[]; t0=time.time()
        for Y in FW:
            if Y[1:]==S or Y[-1] not in q.ix: continue
            if time.time()-t0>T: break
            o.append(Y[1:]+':'+q.ask([],Y[-1],1,t))
        print('면'+S,'마디',q.n,' '.join(o),'%.0f초'%(time.time()-t0),flush=True)
