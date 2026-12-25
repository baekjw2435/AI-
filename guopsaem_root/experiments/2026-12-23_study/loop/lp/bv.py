"""bv.py w 이름 몫/전체 초 상자,..   : 한 바퀴의 일꾼. 상태(lp/이름.state)를 보고 아직 안 덮인 면 자리를 푼다
bv.py m 이름 일꾼수 새상자이름      : 일꾼 결과를 모아 상태를 고친다
상태: ok=덮인 자리, tr=자리마다 써 본 한도. 자식이 다 덮인 자리부터, 써 본 한도가 작은 것부터, 깊은 것부터"""
import sys,struct,os,time,subprocess,collections,pickle; sys.path[:0]=['.','lp','cross']; import base
mode,A=sys.argv[1:3]; bn=os.environ.get('BASE','r0b'); SF=f'lp/{A}.state'
def graph():
    f=f'lp/{bn}.gr'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    B,root,par=base.load(f'lp/{bn}.ck'); me=collections.Counter(B[x][0] for x in par if B[x][1]==0)
    import eng
    class P0:
        def __init__(s,*a,**k): s.stdin=s; s.stdout=s
        def write(s,x): pass
        def flush(s): pass
        def readline(s): return ''
    P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=P; m=e.S.index('면')
    N=[x for x in par if B[x][0]==m and B[x][1]==0]; NS=set(N); pa={x:base.path(par,x) for x in N}; K={}
    for x in N:
        s={x}; st=[x]; k=set()
        while st:
            for g,z in B[st.pop()][2]:
                if z in s: continue
                s.add(z)
                if z in NS: k.add(z)
                else: st.append(z)
        K[x]=sorted(k)
    r=(N,pa,K,m); pickle.dump(r,open(f,'wb')); return r
N,pa,K,me=graph(); S=pickle.load(open(SF,'rb')) if os.path.exists(SF) else dict(ok=set(),tr={})
PR=collections.defaultdict(list); [PR[k].append(x) for x in N for k in K[x]]
if mode=='m':
    W=int(sys.argv[3]); n0=len(S['ok']); fl=[]
    for i in range(W):
        r=pickle.load(open(f'lp/{A}w{i}.res','rb')); S['ok']|=r['ok']; fl+=r['fl']
        for x,t in r['tr'].items(): S['tr'][x]=max(t,S['tr'].get(x,0))
    q=[x for x in N if x not in S['ok']]
    # 덮인 자리의 자손은 필요 없으므로, 뿌리에서 안 덮인 자리만 따라가 닿는 곳만 센다
    top=min(N,key=lambda x:len(pa[x])); seen={top}; st=[top]; fr=set()
    while st:
        x=st.pop()
        if x in S['ok']: fr.add(x); continue
        for k in K[x]:
            if k not in seen: seen.add(k); st.append(k)
    S['need']=fr; S['live']={x for x in seen if x not in S['ok']}; pickle.dump(S,open(SF,'wb'))
    rd=[x for x in S['live'] if all(k in S['ok'] for k in K[x])]; c=collections.Counter(S['tr'].get(x,0) for x in S['live'])
    print(time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600)),A,'덮임',len(S['ok']),f"(+{len(S['ok'])-n0})",'뒤집힘',len(fl),'남은 필요한 자리',len(S['live']),'자식이 다 덮인 것',len(rd),'써 본 한도별',sorted(c.items()),'깊이별 남은',sorted(collections.Counter(len(pa[x])//6*6 for x in S['live']).items()),flush=True)
    for x in fl[:3]: print('  뒤집힘',x,pa[x])
    if top in S['ok']: open(f'lp/{A}.done','w').write('1'); print('!!! 뿌리 면 자리가 덮임',flush=True)
    sys.exit()
import eng
I,NN=map(int,sys.argv[3].split('/')); T=float(sys.argv[4]); bxs=[b for b in sys.argv[5].split(',') if b]; t0=time.time(); BLK=os.environ.get('BLK','럼푼,뮈쌈,늠급,벅구춤').split(','); sv=f'{A}w{I}'
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;"+(os.environ.get('HOP','LT0 2;REP 1;REP1 0.05;REP2 1;REP3 3;REPM 4;KF 200000;PRN 0;CKS 1e9') if os.environ.get('H') else '')+os.environ.get('OP','')
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P; nm=lambda g:'/'.join(e.g[g])
allw={e.gi[w] for w in BLK}
for b in [bn]+bxs: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(allw); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
for b in bxs:
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/{sv}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); del hb; e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
pre=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]
def ask(x,s):
    pp=pre+pa[x]; e.p.stdin.write(f"-60 {me} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); return (a[0],int(a[2])) if a[0] in 'WL' else None
OK=S['ok']; ok={}; fl=[]; tr={}; need=S.get('need',set()); live=S.get('live') or set(N)-OK; ld=time.time()-t0
if I==0:
    for x in need:
        a=ask(x,0.0005)
        if a: ok[x]=a[1]
        else: a=ask(x,1); a and ok.__setitem__(x,a[1])
cov=set(OK); L=sorted((x for x in live),key=lambda x:(-len(pa[x]),x))
def nx():                   # 다음 자리: 몫이 I 인 것 가운데
    b=None
    for x in L:
        if x in cov: continue
        t=max(S['tr'].get(x,0),tr.get(x,0)); rd=all(k in cov for k in K[x]); lim=(0.2 if t==0 else t*4) ; c=(lim/(8 if rd else 1),-len(pa[x]))
        if b is None or c<b[0]: b=(c,x,lim)
    return b
if os.environ.get('H'):
    cl=[e.gi[w.split('/')[0]] for l in open(f'lp/{bn}.st') for w in [l.split()[1]]]; rst=[int(i) for i in open(f'lp/{bn}.ck.rest').read().split()]; cg=[cl[i-1] for i in rst if cl[i-1] not in {e.gi[w] for w in BLK}]; Q=sorted((x for x in live if all(k in OK for k in K[x])),key=lambda x:(S['tr'].get(x,0),-len(pa[x])))[I::NN]; HS=float(os.environ['H']); nf=0; fs=[]; tr2={}; log=[]
    if I==0:
        ids=sorted(set(ok.values())); e.p.stdin.write(f"-64 lp/{sv}_a.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}_a.all','w').write('\n'.join(nm(g) for g in x_)); fs.append(f'{sv}_a')
    for x in Q:
        if time.time()-t0>T: break
        a=ask(x,0.0005); t1=time.time()
        if not a:
            pp=pre+pa[x]; c=collections.Counter(pa[x]); sg=[g for g in cg if c[g]<len(e.g[g])]; e.p.stdin.write(f"-60 {me} {len(pp)} {' '.join(map(str,pp))} {len(sg)} {' '.join('1 '+str(g) for g in sg)} {HS} 20000\n"); e.p.stdin.flush(); e.p.stdout.readline(); a=ask(x,0.01); log.append(f"{len(pa[x])}{'O' if a else 'X'}{time.time()-t1:.0f}")
        nf+=1
        if a: ok[x]=a[1]; a[0]=='W' and fl.append(x); f=f'{sv}_{nf}'; e.p.stdin.write(f"-64 lp/{f}.ck 1 {a[1]}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{f}.all','w').write('\n'.join(nm(g) for g in x_)); fs.append(f)
        else: tr2[x]=max(0.2,S['tr'].get(x,0)*2)
    e.p.kill(); 
    if fs: subprocess.run(['python3','lp/merge.py',sv]+fs,stdout=subprocess.DEVNULL)
    for f in fs: os.remove(f'lp/{f}.ck'); os.remove(f'lp/{f}.all')
    pickle.dump(dict(ok=set(ok),tr=tr2,fl=fl),open(f'lp/{sv}.res','wb')); print(sv,f'단계식 읽기 {ld:.0f}초 시도 {nf} 새로 {len(set(ok)-OK)}',' '.join(log),flush=True); sys.exit()
mine=set(L[I::NN]); L=[x for x in L if x in mine]+[]; n=0; AL=sorted(live,key=lambda x:-len(pa[x]))
while time.time()-t0<T:
    b=nx()
    if not b: break
    _,x,lim=b; a=ask(x,0.0005) or ask(x,min(lim,max(0.2,T-(time.time()-t0)))); n+=1
    if a: ok[x]=a[1]; cov.add(x); a[0]=='W' and fl.append(x)
    else: tr[x]=lim
for x in AL:               # 새 상자로 덮이는 다른 자리들
    if x not in cov:
        a=ask(x,0.0005)
        if a: ok[x]=a[1]; cov.add(x); a[0]=='W' and fl.append(x)
ids=sorted(set(ok.values())); e.p.stdin.write(f"-64 lp/{sv}.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}.all','w').write('\n'.join(nm(g) for g in x_)); e.p.kill()
pickle.dump(dict(ok=set(ok),tr=tr,fl=fl),open(f'lp/{sv}.res','wb')); print(sv,f'살린것 {os.environ.get("CLS","")} 덮임 {len(cov)} 읽기 {ld:.0f}초 시도 {n} 새로 {len(set(ok)-OK)} 모두 {time.time()-t0:.0f}초',flush=True)
