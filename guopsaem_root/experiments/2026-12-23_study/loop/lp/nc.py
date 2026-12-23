"""N판(면 단어 모두 뺌) 계단: 목표 자리를 묻고, 탐색이 자꾸 되돌아오는 자리를 먼저 푼다. python3 lp/nc.py 총초 이름 '쓴 단어:글자' ..."""
import sys,time; sys.path[:0]=['.','lp']; from hub6 import *; import dumpq
W=open('dict.txt').read().split(); T=float(sys.argv[1]); name=sys.argv[2]; G=['꾼둑','둑슨','슨몽']+(['둑지꽝','꽝쇄','꽝꽝'] if sys.argv[3]=='a' else ['둑지꽝','꽝쇄','꽝꽝','꾼둑꾼둑']); NB=[w for w in W if w[-1]=='면' or w[0]=='면']+G
C=Climb('./core','LIVE 250000',tt=10); C.vb=0; p=C.L.p; p.stdin.write('-30 -2\n'); t0=time.time(); el=lambda: time.time()-t0; tg=[(x.split(':')[0].split('+') if x.split(':')[0] else [],x.split(':')[1]) for x in sys.argv[4:]]; key=[]; t=4; cnt=collections.Counter()
def hot(k):
    p.stdin.write(f'-32 {k}\n'); p.stdin.flush(); n=int(p.stdout.readline().split()[1]); o=[]
    for _ in range(n):
        a=list(map(int,p.stdout.readline().split())); c=collections.Counter(a[3:]); o.append((a[1],C.L.b.S[a[0]],[w for g,m in c.items() for w in C.L.b.g[g][1][:m]]))
    return o
for s in sorted({w[-1] for w in W if w not in NB}):
    if s in C.L.b.ix: cnt[C.ask(NB,s,0.15)]+=1
print('첫 지도',dict(cnt),'%.0f초'%el(),flush=True); rnd=0
while tg and el()<T:
    n=[]
    for us,y in tg:
        if el()>T: n.append((us,y)); continue
        r=C.ask(NB+us,y,min(t,T-el()+1)); H=hot(30); c=collections.Counter()
        for v,s,u in H:
            if el()>T: break
            c[C.ask(u,s,0.4*1.4**rnd)]+=1
        if r=='?': n.append((us,y)); print('%4.0f'%el(),'+'.join(us),y,'?',C.L.last.split(' p ')[1].split(' rootbox')[0] if ' p ' in C.L.last else '','뜨거운 자리',dict(c),'상자',C.L.nb,flush=True)
        else: print('%4.0f'%el(),'+'.join(us),y,'==>',r,flush=True); C.L.sett(5); C.L.ask2(NB+us,y); key.append((C.L.id(),y,NB+us,int(r=='W'))); dumpq.save(C.L,key,name)
    tg=n; t*=1.4; rnd+=1
print('끝 모름',[('+'.join(u),y) for u,y in tg],'%.0f초'%el())
