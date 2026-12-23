"""역할 구별 상자 풀이기로 '몽 카드 판' H0을 묻는다. 판: 1단계(꾼=승·둑=패 상수) 또는 2단계(꾼=패·둑=패), 몽 단어 모두 뺌, T 글자를 A가 받으면 A 승."""
import sys,random,time; sys.path[:0]=['lp']; from h0 import *
class HR:
    def __init__(s,const,ban=(),card=True,tt=8,live=60000,opts=''):
        s.const=const; al=[w for w in W if w not in M and w not in ban and const.get(w[-1])!='W']
        T=set(x for x in Sy if any(t in Tw for t in acc(x))) if card else set(); s.T=T
        ok=[x for x in Sy if x not in const and OUTW[x]]; s.ix={x:i for i,x in enumerate(ok)}; n=len(ok); Z=2*n; g=collections.OrderedDict(); s.cw={}
        for w in al:
            sr=tuple(s.ix[x] for x in ok if w[0]==x or w[0]==du(x))
            if sr: g.setdefault((sr,w[-1]),[]).append(w)
        L=[]; s.g=[]
        for (sr,t),ws in g.items():
            i=len(L); s.g.append(ws); [s.cw.__setitem__(w,i) for w in ws]; k=len(ws); a=s.ix.get(t); a=(Z,Z) if a is None else (2*a+1,2*a); vb=t not in T
            L.append(f"{len(sr)} {' '.join(str(2*x) for x in sr)} {a[0]} {k} {k}"); L.append(f"{len(sr)} {' '.join(str(2*x+1) for x in sr)} {a[1]} {k} {k}" if vb else f"0 {a[1]} {k} {k}")
        for x in T:
            if x in s.ix: L.append(f"1 {2*s.ix[x]} {Z} 1 1"); L.append(f"0 {Z} 1 1")
        s.p=subprocess.Popen(['./lp/coreR','5',str(tt),'3000','0'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); s.p.stdin.write(f"{2*n+1} {len(L)}\n"+'\n'.join(L)+f'\n-20 LIVE {live}\n'); s.n=n; s.E=len(L)
        for o in opts.split(';'):
            if o: s.p.stdin.write('-20 '+o+'\n')
    def ask(s,used,y,bt,t):
        u=[s.cw[w] for w in used if w in s.cw]; s.p.stdin.write(f"-2 {t}\n{2*s.ix[y]+bt} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); s.last=s.p.stdout.readline(); r=s.last[0]
        return '?' if r=='?' else ('B' if (r=='W')==bool(bt) else 'A')
C1={'꾼':'W','둑':'L'}; KEEP={'몽글락','몽생미셸','셸락','꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝','꾼둑꾼둑'}
if __name__=='__main__':
    from h0run import line
    rnd=random.Random(int(sys.argv[1])); end=time.time()+float(sys.argv[2]); t=float(sys.argv[3]); Q=HR(C1); print('글자',Q.n,'묶음',Q.E//2); tab=collections.defaultdict(collections.Counter); n0=[int(x) for x in sys.argv[4].split(',')]
    while time.time()<end:
        n=rnd.choice(n0); u=line(n,rnd,KEEP); k=len(u)//40*40; a=Q.ask(u,'락',0,t); b=Q.ask(u+['셸락'],'락',1,t); tab[k][a+b]+=1
    for n in sorted(tab): print(n,'수쯤 (A가 락, B가 락):',dict(tab[n]),flush=True)
