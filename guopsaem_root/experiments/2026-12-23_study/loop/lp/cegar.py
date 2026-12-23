"""반례로 필승법 고치기: B의 허용 수 M으로 막은 판을 풀고, A가 이기면 그 증명 속 자리들을 온전한 규칙으로 짧게 풀어 B가 이기는 자리의 수를 M에 더한다.
cegar.py 이름 시작수파일 총초 "더쓴단어|-" "쓴단어,..>글자:차례" ...  (수파일: {글자:{단어:횟수}})"""
import sys,json,time,random,os,subprocess; sys.path[:0]=['.','lp']; from role import *; from hub6 import Climb; import dumpq
name,mf,TT,F,QS=sys.argv[1],sys.argv[2],float(sys.argv[3]),[w for w in sys.argv[4].split(',') if w not in('-','')],sys.argv[5:]
rnd=random.Random(1); BASE=NM+G+F; bs=set(BASE); al=[w for w in WW if w not in bs]; key=lambda w:(tuple(acc[w]),w[-1]); K2=collections.defaultdict(list); [K2[key(w)].append(w) for w in al]
val={}; ex=collections.defaultdict(list); [ex[x].append(w) for w in al for x in acc[w]]; S=set(ex)|{w[-1] for w in al}; ch=True
while ch:
    ch=False
    for s in S:
        if s in val: continue
        if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
        elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
W0=[w for w in WW]; rep={w:w for w in WW}; full={}; [full.setdefault(key(w),w) for w in WW]
M={key(w) for y,c in json.load(open(mf)).items() for w in c}|{key(w) for w in al if val.get(w[-1])=='L'}
C=Climb('./core','LIVE 300000;NOISE 3;SEED 1;LEMMA 0',tt=10); C.vb=0; t0=time.time(); memo={}
def ask(u,y,t):
    k=(u,y); m=memo.get(k)
    if m and (m[0]!='?' or m[2]>=t): return m
    C.L.sett(t); r=C.L.ask2(BASE+sorted(u),y); memo[k]=(r,C.L.id() if r!='?' else -1,t); return memo[k]
def P(*a): print('%6.0f'%(time.time()-t0),*a,flush=True)
def learn(L):
    ids=[(i,y,BASE+sorted(u),int(r=='W')) for i,y,u,r in L]; p=f'lp/_{name}'; dumpq.save(C.L,ids,p); subprocess.run(['../r5_chk/wit/wit','dict.txt',p+'.grp',p+'.syl',p+'.cert'],stdin=open(p+'.q'),stdout=subprocess.DEVNULL,env=dict(os.environ,NODOOR='1',OUT=p+'.wit')); n=[]
    for l in open(p+'.wit'):
        _,y,w,_n=l.split()
        if key(w) not in M: M.add(key(w)); n.append(w)
    return n
def walk(R,root,cap):
    B={}; p=f'lp/_{name}.raw'; R.p.stdin.write(f"-3 {p} 1 {root[0]}\n"); R.p.stdin.flush(); assert R.p.stdout.readline().strip()=='D'
    for l in open(p):
        a,b=l.split('|'); a=a.split(); B[int(a[0])]=(int(a[1]),int(a[2]),[tuple(map(int,x.split(','))) for x in b.split()])
    nm={i:x for x,i in R.ix.items()}; seen=set(); st=[(frozenset(root[1]),root[2],root[3],root[0],())]; out=[]
    while st and len(out)<cap:
        i=rnd.randrange(len(st)); st[i],st[-1]=st[-1],st[i]; u,y,bt,bi,path=st.pop()
        if (u,y,bt) in seen: continue
        seen.add((u,y,bt)); out.append((u,y,bt,path))
        if bi is None: continue
        _,r,ks=B[bi]; kd={}
        for g,c in ks: kd.setdefault(g>>1,c)
        if not ks and bt==0: continue
        if bt==0:
            for g,c in kd.items():
                ws=[w for w in R.g[g] if w not in u]
                if ws: w=ws[0]; st.append((u|{w},w[-1],1,c,path+(w,))); break
        else:
            for g in {R.cw[w]>>1 for w in ex.get(y,[]) if key(w) in M and w not in u}:
                w=[w for w in R.g[g] if w not in u][0]; st.append((u|{w},w[-1],0,kd.get(g),path+(w,)))
    return out
done={}; q_i=0; t1=1.0; it=0
while time.time()-t0<TT and len(done)<len(QS):
    q=[x for x in QS if x not in done][q_i%(len(QS)-len(done))]; a,y=q.split('>'); y,b=y.split(':'); b=int(b=='B'); used=[w for w in a.split(',') if w]; it+=1
    bw={w for w in al if key(w) not in M}; R=Role('',bw,used0=BASE,tt=10,live=200000,opts=f'NOISE 3;SEED {it}'); r=R.ask(used,y,b,t1)
    if r=='B':
        P('*** B 승!',q,'허용',len(M),'%.1f초'%R.sec,'노드',R.nodes); done[q]='B'; R.save(f'lp/{name}_{len(done)}',[(R.id(),used,y,b)]); R.p.kill(); R.p.wait(); json.dump(sorted(full[k] for k in M if k in full),open(f'lp/{name}.M','w'),ensure_ascii=False); continue
    if r=='?':
        P('모름',q,'허용',len(M),'물음 %.0f초'%t1,'노드',R.nodes); q_i+=1; R.p.kill(); R.p.wait()
        if q_i%len(QS)==0: t1*=2
        json.dump(sorted(full[k] for k in M if k in full),open(f'lp/{name}.M','w'),ensure_ascii=False); continue
    pos=walk(R,(R.id(),used,y,b),1500); R.p.kill(); R.p.wait(); n0=len(M); new=[]; win=[]; c=collections.Counter()
    for t,cap in ((.03,300),(.15,80),(.8,25)):
        rnd.shuffle(pos)
        for u,z,bt,path in pos[:cap]:
            m=ask(u,z,t); w='?' if m[0]=='?' else 'B' if (m[0]=='W')==bool(bt) else 'A'; c[t,w]+=1
            if w=='B': win.append((m[1],z,u,m[0]))
            if len(win)>=40: break
        if win: 
            new=learn(win)
            if new: break
            win=[]
    if not new: # 막다른 곳: 답이 모두 진 B 차례 글자를 통째로 푼다
        cand=[(u,z,bt,path) for u,z,bt,path in pos if bt==1 and ask(u,z,.03)[0]!='L' and any(key(w) not in M for w in ex[z] if w not in u)]
        if not cand: P('고칠 곳 없음',q,dict(c)); done[q]='A'; continue
        z=collections.Counter(p[1] for p in cand).most_common(1)[0][0]; new=[w for w in ex[z] if key(w) not in M]; M|={key(w) for w in new}; P('  글자 통째로',z,len(new))
    P(q,'A 승(막은 탓) %.1f초'%R.sec,'자리',len(pos),{f'{k[0]}{k[1]}':v for k,v in c.items()},'허용',n0,'→',len(M),' '.join(new[:8]))
P('끝',done)
json.dump(sorted(full[k] for k in M if k in full),open(f'lp/{name}.M','w'),ensure_ascii=False)
