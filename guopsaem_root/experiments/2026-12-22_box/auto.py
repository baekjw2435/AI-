"""길목 자동 찾기 + 겹계단. 판 U(쓴 단어 모음)에서 음절 Z를 모두 푼다.
막히면: 나가는 단어가 적은 음절 가운데 막았을 때 가장 많이 풀리는 길목 h를 골라, h의 단어를 적게 남긴 판부터 (겹겹이) 풀고 돌아온다.
python3 auto.py 총초 '쓴 단어' '뺄 단어' [최대나감] [단계당초] [목표음절]"""
from hub2x import *
INN=collections.Counter(w[-1] for w in F)
class Auto:
    def __init__(s,L,S,tot,maxo,lim,pref=1): s.L=L;s.S=S;s.t0=time.time();s.tot=tot;s.maxo=maxo;s.lim=lim;s.memo={};s.pref=pref; s.small=int(os.environ.get('SMALL','2')); s.maxd=int(os.environ.get('MAXD','5'))
    def left(s): return s.tot-(time.time()-s.t0)
    def climb(s,U,Z,lim,tmax):
        t0=time.time(); t=0.05
        while Z and time.time()-t0<min(lim,s.left()):
            s.L.sett(t); n=[]
            for y in Z:
                if time.time()-t0>min(lim,s.left()): n.append(y); continue
                if s.L.ask2(list(U),y)=='?': n.append(y)
            if len(n)>=0.9*len(Z):
                if t>=tmax and len(n)==len(Z): return n
                t=min(tmax,t*2)
            Z=n
        return Z
    def solve(s,U,Z,dep,tag,order=None):
        U=frozenset(U); done=s.memo.get(U,frozenset()); Z=[z for z in Z if z not in done]; Z0=Z[:]
        Z=s.climb(U,Z,s.lim,0.8); tried=set(); say=lambda m: print(f'{time.time()-s.t0:6.0f}초 '+'  '*dep+tag+m+f' 규칙 {s.L.nb}',flush=True)
        if len(Z0)>3 or Z: say(f' 모름 {len(Z)}/{len(Z0)} '+''.join(Z)[:40])
        while Z and s.left()>0 and (dep==0 or (len(Z)>s.small and dep<s.maxd)):
            outs={h:[w for w in F if w[0] in (h,conv(h)) and w not in U] for h in s.S}; c=[h for h in (order or s.S) if 2<=len(outs[h])<=s.maxo and h not in tried]; res=[]
            for h in c:
                if s.left()<=0: break
                z=s.climb(U|set(outs[h]),Z,0.6,0.05); res.append((len(z)*s.pref+len(outs[h])-INN[h]/6,len(z),h))
            res=[r for r in res if r[1]<=0.5*len(Z)]
            if not res:
                if order: order=None; continue
                say(' 길목 없음'); break
            if not order: order=[h for _,_,h in sorted(res)][:14]
            _,n,h=min(res); tried.add(h); O=outs[h]; say(f' 길목 {h}(단어 {len(O)}, 막으면 모름 {n})')
            for k in range(0,len(O)):
                for Y in itertools.combinations(O,k):
                    if s.left()<=0: break
                    s.solve(U|{w for w in O if w not in Y},Z,dep+1,tag+f'>{h}:'+('·'.join(Y) or '막음'),[x for x in order if x!=h])
            n0=len(Z); Z=s.climb(U,Z,s.lim*2,1.6); say(f' 다시 모름 {len(Z)}/{n0} '+''.join(Z)[:40])
        s.memo[U]=s.memo.get(U,frozenset())|{z for z in Z0 if z not in Z}
        return Z
if __name__=='__main__':
    tot=float(sys.argv[1]); base=sys.argv[2].split(); rm=sys.argv[3].split(); mo=int(sys.argv[4]) if len(sys.argv)>4 else 5; lim=float(sys.argv[5]) if len(sys.argv)>5 else 15; X=['면벚','면사포구름']; L=start(1,'1 5 1 1'); U=[w for w in FW if w not in X]+base+rm; S=[s for s in L.b.S if s!='면']; L.ask2(U,'면')
    A=Auto(L,S,tot,mo,lim,float(sys.argv[7]) if len(sys.argv)>7 else 1); Z=A.solve(U,S,0,''); print('끝 모름',len(Z),''.join(Z)); 
    if len(sys.argv)>6 and sys.argv[6]: L.sett(20); print('목표',sys.argv[6],L.ask2(U,sys.argv[6]))
