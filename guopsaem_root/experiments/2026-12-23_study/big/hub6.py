"""자동 길목 계단: 안 풀린 판을 짧게 풀어 보고, 그 탐색이 가장 많이 머문 '면을 받는 국면'들을 따로 먼저 푼 뒤 다시 묻는다.
solve(L,X,D,총초): X=남길 첫 단어 글자들, D=미리 쓴 단어. LOG에 풀린 물음이 쌓인다."""
import sys,os,time,collections
from stair import *
from phase0 import GK,G
def U(X,D=()): X=[nm(x) for x in X]; return [w for w in FW if w not in X]+list(D)
SHG={}
def left(L,u): s=set(u); return [w for w in FW if w not in s]
class Climb:
    def __init__(s,exe,opt='LIVE 60000',tt=24,vb=1):
        s.L=start(5,'',exe=exe,tt=tt); s.opt(opt); s.LOG=[]; s.done={}; s.T=time.time(); s.vb=vb; s.L.p.stdin.write(f"-30 {s.L.b.ix['면']}\n")
    def opt(s,o):
        for x in o.split(';'):
            if x.strip(): s.L.p.stdin.write('-20 '+x+'\n')
    def say(s,*a): print('%5.0f'%(time.time()-s.T),*a,flush=True)
    def ask(s,u,y='면',t=5):
        k=(y,frozenset(u))
        if k in s.done: return s.done[k]
        s.L.sett(t); r=s.L.ask2(list(u),y)
        if r!='?': s.done[k]=r; s.LOG.append((s.L.id(),y,list(u),int(r=='W')))
        return r
    def hubs(s,k):
        p=s.L.p; p.stdin.write(f'-31 {k}\n'); p.stdin.flush(); n=int(p.stdout.readline().split()[1]); o=[]
        for _ in range(n):
            a=list(map(int,p.stdout.readline().split())); c=collections.Counter(a[2:]); u=[w for g,m in c.items() for w in s.L.b.g[g][1][:m]]; o.append((a[0],u))
        return o
    def name(s,u): return ''.join(sh(w) for w in left(s.L,u))+'@'+' '.join(w for w in u if w[0]!='면')[:0]
    def solve(s,u,y='면',tot=300,t0=4,k=24,ts=0.7,deep=0):
        end=time.time()+tot; t=t0; rnd=0; r='?'
        while time.time()<end:
            r=s.ask(u,y,min(t,max(1,end-time.time())))
            if s.vb: s.say('  '*deep+s.name(u),y,r,'%.1fs'%s.L.sec,'노드 %.0fk'%(s.L.nodes/1e3),'상자',s.L.nb,s.L.last.split(' p ')[1].split(' rootbox')[0] if r=='?' else '')
            if r!='?': return r
            H=s.hubs(k); H=[(len(left(s.L,v)),-n,v) for n,v in H]; H.sort(key=lambda a:a[:2]); c=collections.Counter(); tt=ts*(1.6**rnd)
            for m,n,v in H:
                if time.time()>end: break
                a=s.ask(v,'면',tt); c[(m,a)]+=1
            if s.vb: s.say('  '*deep+'  길목',dict(sorted(c.items())),'한 물음 %.1fs'%tt)
            if s.vb>1:
                for m,n,v in sorted(H,key=lambda a:a[1])[:s.vb]: print('        ',-n//1000,'k',s.name(v),s.done.get(('면',frozenset(v)),'?'),' '.join(w for w in v if w[0]!='면'),flush=True)
            t*=1.5; rnd+=1
        return r
    def save(s,name): 
        import dumpq; dumpq.save(s.L,s.LOG,name)
def ctx(u): return ' '.join(w for w in u if w[0]!='면')
def nleft(L,u): s=set(u); return sum(w not in s for w in FW)
def solve2(s,u,tot,t0=3,k=16,ts=0.6,deep=0,y='면'):
    """되풀이 계단: 길목을 짧게 묻고, 안 풀린 것 가운데 가장 오래 머문 것을 같은 방법으로 먼저 푼다."""
    end=time.time()+tot; t=t0; rnd=0; n0=nleft(s.L,u)
    while True:
        lft=end-time.time()
        if lft<0.3 and rnd: return '?'
        r=s.ask(u,y,min(t,max(0.5,lft)))
        if s.vb and (s.L.sec>1 or deep<1): s.say('· '*deep+s.name(u),r,'%.1fs'%s.L.sec,'%.0fk'%(s.L.nodes/1e3),'상자',s.L.nb,s.L.last.split(' p ')[1].split(' rootbox')[0] if r=='?' else '','|',ctx(u)[-60:])
        if r!='?': return r
        H=[(nleft(s.L,v),-n,v) for n,v in s.hubs(k)]; H=[h for h in H if ('면',frozenset(h[2])) not in s.done and set(h[2])!=set(u)]; H.sort(key=lambda a:a[:2]); open_=[]
        for m,n,v in H:
            if time.time()>end: break
            if s.ask(v,'면',ts*(1.5**min(rnd,12)))=='?': open_.append((n,m,v))
        open_=[h for h in open_ if h[1]<n0 or len(h[2])>len(u)+1]; open_.sort(key=lambda a:a[:2])
        for n,m,v in open_[:2]:
            lft=end-time.time()
            if lft>4 and deep<6: s.solve2(v,min(lft*0.5,12*(2**min(rnd,8))),t0,k,ts,deep+1)
        if not H: t=min(t*2,lft)
        t=min(t*1.6,1e4); rnd+=1
Climb.solve2=solve2
