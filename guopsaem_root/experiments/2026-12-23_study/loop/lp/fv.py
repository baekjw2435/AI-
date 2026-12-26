"""fv.py w 이름 몫/전체 초 상자,.. : bv.py 와 같지만 면 자리만이 아니라 바탕 증명의 모든 상자를 아래에서 위로 푼다 (안 덮인 부분만)
fv.py m 이름 일꾼수 : 결과 모으기. BASE=바탕, BLK=막을 단어"""
import sys,struct,os,time,subprocess,collections,pickle; sys.path[:0]=['.','lp','cross']; import base
mode,A=sys.argv[1:3]; bn=os.environ.get('BASE','r0b'); SF=f'lp/{A}.state'; t0=time.time(); B,root,par=base.load(f'lp/{bn}.ck'); S=pickle.load(open(SF,'rb')) if os.path.exists(SF) else dict(ok=set(),tr={}); OK=S['ok']; top=root
def live():
    seen={top}; st=[top]; fr=set()
    if top in OK: return [],{top}
    od=[]; it=[(top,iter(B[top][2]))]
    while it:                          # 후위 순서
        x,k=it[-1]; nx=None
        for g,z in k:
            if z in OK: fr.add(z); continue
            if z not in seen: seen.add(z); nx=z; break
        if nx is None: od.append(x); it.pop()
        else: it.append((nx,iter(B[nx][2])))
    return od,fr
if mode=='m':
    W=int(sys.argv[3]); n0=len(OK); fl=[]
    if any(not os.path.exists(f'lp/{A}w{i}.res') for i in range(W)): print('일꾼이 죽어서 이번 바퀴는 버림(장부와 상자는 그대로)',flush=True); sys.exit(1)
    need=set(live()[1]) if top not in OK else set(); got=set()
    for i in range(W):
        f=f'lp/{A}w{i}.res'
        if not os.path.exists(f): print('일꾼 결과 없음',i); continue
        r=pickle.load(open(f,'rb')); OK|=set(r['ok']); got|=set(r['ok']); fl+=r['fl']
        for x,t in r['tr'].items(): S['tr'][x]=max(t,S['tr'].get(x,0))
    lost=need-got; OK-=lost; [S['tr'].pop(x,None) for x in lost]
    if lost: print('증명이 사라져 장부에서 뺀 자리',len(lost),flush=True)
    S['fl']=set(S.get('fl',()))|set(fl); od,fr=live(); S['need']=fr; S['live']={x for x in od}; pickle.dump(S,open(SF,'wb')); rd=[x for x in od if all(z in OK for g,z in B[x][2])]; c=collections.Counter(round(S['tr'].get(x,0),2) for x in rd)
    print(time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600)),A,'덮임',len(OK),f'(+{len(OK)-n0})','뒤집힘',len(S['fl']),'남은',len(od),'아래가 다 풀린 것',len(rd),'그 한도별',sorted(c.items()),flush=True)
    if top in OK: open(f'lp/{A}.done','w').write('1'); print('!!! 뿌리가 풀림',flush=True)
    sys.exit()
import eng
I,NN=map(int,sys.argv[3].split('/')); T=float(sys.argv[4]); bxs=[b for b in sys.argv[5].split(',') if b]; BLK=[w for w in os.environ['BLK'].split(',') if w]; sv=f'{A}w{I}'
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0;LV1 12000000;"+os.environ.get('OP','')
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e=eng.Eng([],'./lp/coreZ48c',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P; nm=lambda g:'/'.join(e.g[g])
allw={e.gi[w] for w in BLK}
for b in [bn]+bxs: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x_=sorted(allw); e.p.stdin.write(f"-63 {len(x_)} {' '.join(map(str,x_))}\n")
def bxf(b):      # 빌려 줄 모양으로 바꾼 파일. 큰 것은 일꾼끼리 하나를 같이 쓴다
    import bxf; return bxf.share(b)
    t=f'lp/{b}.{A}.bx'; big=os.path.getsize(f'lp/{b}.ck')>50e6
    if big and os.path.exists(t): return t,big
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; w=f'lp/{sv}.bx'; f=open(w,'wb'); f.write(struct.pack('<i',2)+rt+rt); f.write(memoryview(hb)[4+8*m:]); f.close()
    if big: os.replace(w,t); return t,big
    return w,big
for n_b,b in enumerate(bxs):
    if os.path.getsize(f'lp/{b}.ck')>50e6: time.sleep(I*(3 if n_b==0 else 0))
    t,big=bxf(b); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); big or os.remove(t)
PRE=os.environ.get('PRE','꾼둑,둑슨,슨몽,몽생미셸,셸락').split(','); pre=[e.gi[w] for w in PRE]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]; ld=time.time()-t0
def ask(x,s):
    pp=pre+base.path(par,x); e.p.stdin.write(f"-60 {B[x][0]} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); return (a[0],int(a[2])) if a[0] in 'WL' else None
od,fr=live(); cov=set(OK); ok={}; fl=[]; tr={}; n=0
def put(x,a): ok[x]=a[1]; cov.add(x); a[0]!='LW'[B[x][1]] and fl.append(x)
k=len(od); ch=od[I*k//NN:(I+1)*k//NN]; end=t0+T; cnt=collections.Counter()
if os.environ.get('RDY'):              # 막바지: 아래가 다 풀린 것을 번갈아 나눠 맡는다
    q=[x for x in od if all(z in cov for g,z in B[x][2])]; ch=q[I::NN]+[x for x in od if x not in set(q)][I::NN]
mine=sorted(fr)[I::NN]
for x in mine+ch:      # 오래 푸는 동안 빌린 상자가 지워질 수 있으므로, 가진 증명으로 되는 것부터 모두 빠르게 물어 둔다
    a=ask(x,0.001)
    if a: (put(x,a) if x not in OK else ok.__setitem__(x,a[1]))
for x in mine:
    if x not in ok and time.time()<end:
        a=ask(x,0.5)
        if a: ok[x]=a[1]
for L in (0.02,0.1,0.5,2.5,12,60,300):
    for r in range(3):
        c0=len(cov)
        for x in ch:
            if time.time()>end: break
            if x in cov: continue
            rd=all(z in cov for g,z in B[x][2]); ef=L if rd else L/8; t=max(S['tr'].get(x,0),tr.get(x,0))
            if ef<=t*1.01:
                if r==0 and L==0.02:
                    a=ask(x,0.0005); a and put(x,a)
                continue
            a=ask(x,min(ef,max(0.02,end-time.time()))); n+=1
            if a: put(x,a); cnt[L]+=1
            elif time.time()<end: tr[x]=ef
        if len(cov)==c0: break
    if time.time()>end: break
ids=sorted(set(ok.values())); e.p.stdin.write(f"-64 lp/{sv}.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}.all','w').write('\n'.join(nm(g) for g in x_)); e.p.kill()
pickle.dump(dict(ok=set(ok),tr=tr,fl=fl),open(f'lp/{sv}.res','wb')); print(sv,f'읽기 {ld:.0f}초 맡은 것 {len(ch)} 시도 {n} 새로 {len(set(ok)-OK)} 한도별 {dict(cnt)} 모두 {time.time()-t0:.0f}초',flush=True)
