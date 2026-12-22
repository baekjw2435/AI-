"""python3 hubq.py 대국파일 남길첫단어 총초 이름 '증명서들' : B 전략의 대국에서 실제로 나온 면 국면(A 차례)을 남은 첫 단어가 적은 것부터 진짜 판에서 푼다"""
import sys; from hub6 import *
fn,X,tot,name=sys.argv[1],sys.argv[2].split(),float(sys.argv[3]),sys.argv[4]; LD=sys.argv[5].split() if len(sys.argv)>5 else []
C=Climb('./hd2','LIVE 200000',tt=8); C.vb=0; g=C.L.b.gi; base=U(X); L=C.L
for c in LD: L.p.stdin.write(f'-11 {c}.cert\n'); L.p.stdin.flush(); C.say('증명서',c,L.p.stdout.readline().strip())
seen={}
for l in open(fn):
    h=l.split()[3:]
    for i,w in enumerate(h):
        if i%2==1 and w[-1]=='면':
            p=h[:i+1]; k=tuple(sorted(g[x] for x in p))
            if k not in seen: seen[k]=p
S=sorted(seen.values(),key=lambda p:(sum(w[0]!='면' for w in [])+len(X)-sum(w[0]=='면' for w in p),len(p)))
C.say('면 국면',len(S),collections.Counter(len(X)-sum(w[0]=='면' for w in p) for p in S))
op=S; t=float(os.environ.get('T0','0.5')); rnd=0; root='?'
while time.time()-C.T<tot and root=='?':
    nx=[]; c=collections.Counter()
    for p in op:
        if time.time()-C.T>tot: nx.append(p); continue
        m=len(X)-sum(w[0]=='면' for w in p); r=C.ask(base+p,'면',t); c[(m,r)]+=1
        if r=='?': nx.append(p)
        if r=='W': print('  A 승',' '.join(p),flush=True)
    C.say('바퀴',rnd,'t %.1f'%t,dict(sorted(c.items())),'상자',L.nb)
    root=C.ask(base,'면',max(5,t*4)); C.say('   전체',root,'%.1fs'%L.sec)
    op=nx; t*=2.5; rnd+=1; C.save(name)
    if not op: 
        root=C.solve2(base,max(1,tot-(time.time()-C.T))); C.say('   전체 길목',root)
C.save(name); open(name+'.open','w').write('\n'.join(' '.join(p) for p in op)); C.say('끝',root,'남은',len(op))
