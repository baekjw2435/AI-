"""python3 lift.py 길잡이증명서 남길첫단어 미리('꽝쇄') 총초 이름 '불러올 증명서들' : B의 길잡이 전략을 진짜 판으로 옮긴다.
안 풀린 면 국면마다 길잡이로 대국을 만들어 그 아래 면 국면과 꽝꽝 뒤 의무(꽝쇄→쇄, B 차례)를 먼저 풀고 다시 묻는다."""
import sys,subprocess; from hub6 import *
gd,X,PRE,tot,name=sys.argv[1],sys.argv[2].split(),sys.argv[3].split(),float(sys.argv[4]),sys.argv[5]; LD=sys.argv[6].split() if len(sys.argv)>6 else []
C=Climb('./hd2','LIVE 400000',tt=8); C.vb=0; g=C.L.b.gi; base=U(X); L=C.L; lft=lambda: tot-(time.time()-C.T)
for c in LD: L.p.stdin.write(f'-11 {c}.cert\n'); L.p.stdin.flush(); C.say('증명서',c,L.p.stdout.readline().strip())
nl=lambda p: len(X)-sum(w[0]=='면' for w in p); key=lambda p: tuple(sorted(g[x] for x in p)); st={}
def games(p,sec,seed):
    fn=f'{name}.g'; e=dict(os.environ,KK='1',PRE=' '.join(PRE+base+p)); n0=len(p)
    subprocess.run(['./walkk','dict.txt',gd+'.grp',gd+'.syl',gd+'.cert','games','20000',str(seed),'mix',str(sec),fn],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    hs={}; ob={}
    for l in open(fn):
        h=l.split()[3:]
        for i,w in enumerate(h):
            if i%2==1:
                q=p+h[:i+1]
                if w[-1]=='면': hs.setdefault(key(q),q)
                if w=='꽝꽝' : ob.setdefault(key(q),q)
    return hs,ob
def q(p,t,y='면',ex=()): return C.ask(base+p+list(ex),y,min(t,max(0.3,lft())))
tasks=[[]]; t=1.0; rnd=0; root='?'; seed=1
hs,ob=games([],8,1); allh=dict(hs); allo=dict(ob)
while lft()>0 and root=='?':
    c=collections.Counter(); op=[]
    for k,p in sorted(allo.items(),key=lambda kv:-len(kv[1])):
        if lft()<0: break
        r=q(p,t,'쇄',PRE); c[('의무',r)]+=1
        if r=='L': print('  의무 실패(B가 쇄를 받아 짐)',' '.join(p),flush=True)
    for k,p in sorted(allh.items(),key=lambda kv:(nl(kv[1]),-len(kv[1]))):
        if lft()<0: break
        r=q(p,t); c[(nl(p),r)]+=1
        if r=='?': op.append(p)
        if r=='W': print('  A 승 국면',' '.join(p),flush=True)
    C.say('바퀴',rnd,'t %.1f'%t,dict(sorted(c.items(),key=str)),'상자',L.nb)
    root=q([],max(5,t*4)); C.say('   전체',root,'%.1fs'%L.sec); C.save(name); open(name+'.open','w').write('\n'.join(' '.join(p) for p in op))
    if root!='?': break
    # 안 풀린 것 가운데 남은 첫 단어가 가장 적은 것들 아래를 더 판다
    op.sort(key=lambda p:(nl(p),-len(p))); allh={k:p for k,p in allh.items() if q(p,0)=='?'} if 0 else {key(p):p for p in op}; allo={k:p for k,p in allo.items() if ('쇄',frozenset(base+p+PRE)) not in C.done}
    for p in op[:12]+[[]]:
        seed+=1; h2,o2=games(p,2 if p else 6,seed); allh.update({k:v for k,v in h2.items() if ('면',frozenset(base+v)) not in C.done}); allo.update({k:v for k,v in o2.items() if ('쇄',frozenset(base+v+PRE)) not in C.done})
    C.say('   더 판 것: 면',len(allh),'의무',len(allo)); t=min(t*1.6,30); rnd+=1
C.save(name); C.say('끝',root)
