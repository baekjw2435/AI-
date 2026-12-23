"""증명 고치기로 오르기(풀이기를 직접 부린다).
climb2.py 이름 일꾼수 증명서 총초 기록이름 [바탕파일] ; 환경 MEM(기가) TM(집중 첫 초) LIVE STALL(집중 두 배를 몇 번까지) FIRST(먼저 되살릴 단어,..)
증명서의 물음은 하나. 되살릴 때마다 저장 + vchk2(뒤에서), 풀이기는 새로 켠다."""
import sys,time,os,re,json,lzma,collections,subprocess,struct,threading,mmap,glob
sys.path[:0]=['.','lp','cross']; import numpy as np; from naive import W as WW,acc; from hub6 import FW; from eng import Eng
nm,N,cert0,T,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),sys.argv[5]; ev=os.environ.get; bfile=sys.argv[6] if len(sys.argv)>6 else 'lp/toM.txt'
MEM=float(ev('MEM','6')); TM=float(ev('TM','8')); LIVE=ev('LIVE','400000'); STALL=int(ev('STALL','4')); FIRST=[w for w in ev('FIRST','').split(',') if w]; LCAP=((3<<30)//4)*4+64
bs=open(bfile).read().strip(); bs=bs if bs[0]=='%' else '%,'+bs; keep={'면'+x for x in bs[1:].split(',')[0].split('.') if x}; u0=[w for w in FW if w not in keep]+[w for w in bs.split(',')[1:] if w]; inb=set(u0)
CAND=set(open(ev('CAND','lp/rh5.txt')).read().strip().split(',')); t0=time.time(); sys.setrecursionlimit(1000000)
def P(*z): print('%6.0f'%(time.time()-t0),*z,flush=True)
class Proof: # 번호 0이 뿌리. CS는 (묶음|아래<<16|위<<24) 꾸러미, KD는 (묶음,번호) 이어 붙인 것
    pass
class Cores:
    def __init__(s,pf,skip):
        for f in glob.glob(f'/dev/shm/{nm}.*'): os.remove(f)
        s.E=[]; f=f'/dev/shm/{nm}.{N}'; fd=os.open(f,os.O_RDWR|os.O_CREAT,0o600); os.ftruncate(fd,LCAP); m=mmap.mmap(fd,0); os.close(fd); o=64
        if pf:
            b=[]; k=0
            for i in range(len(pf.Y)):
                if skip[i]: continue
                c=pf.CS[i]; b.append(struct.pack('<3I',i,pf.Y[i]|pf.R[i]<<16,len(c)//4)); b.append(c); k+=1
                if len(b)>20000: d=b''.join(b); m[o:o+len(d)]=d; o+=len(d); b=[]
            d=b''.join(b); m[o:o+len(d)]=d; o+=len(d)
        m[0:8]=struct.pack('<Q',(o-64)//4); s.m=m
        for j in range(N): s.E.append(Eng(u0,ev('EXEP','./lp/coreP3n'),tt=int(ev('TT','8')),opts=f'LIVE {LIVE};NOISE {3+2*j};SEED {j+1}',env=dict(PARNAME=nm,PARID=str(j),PARN=str(N+1),XMIN=ev('XMIN','20'))))
        s.B=s.E[0]
    def ask(s,j,y,ids,t):
        p=s.E[j].p; p.stdin.write(f'-2 {t}\n{y} {len(ids)} {" ".join(map(str,ids))}\n'); p.stdin.flush(); l=p.stdout.readline()
        if not l: raise RuntimeError('풀이기가 죽음')
        return (l[0],int(l.split(' id ',1)[1].split(' ',1)[0])) if l[0]!='?' else ('?',None)
    def mem(s):
        t=0
        for e in s.E:
            try: t+=int([l for l in open(f'/proc/{e.p.pid}/status') if l.startswith('RssAnon')][0].split()[1])
            except Exception: pass
        return t/2**20
    def stop(s):
        for e in s.E: e.p.kill(); e.p.wait()
        s.m.close()
        for f in glob.glob(f'/dev/shm/{nm}.*'): os.remove(f)
C=Cores(None,None); B=C.B; SY,si,G,add=B.frame(); NL=len(B.g); SL=list(B.S); src=[[B.ix[x] for x in acc[ws[0]] if x in B.ix] for ws in B.g]; cap=np.array([len(ws) for ws in B.g]); ad=' '.join(add); C.stop(); gi=B.gi; val=B.val
def parse(cn):
    pf=Proof(); assert [l.split() for l in open(f'lp/{cn}.grp')]==[list(x) for x in G],'바탕이 다름'; S=open(f'lp/{cn}.syl').read().split(); q=open(f'lp/{cn}.q').read().strip().split('\n'); assert len(q)==1; q=q[0].split(); pf.y,pf.r,pf.U=q[0],q[1],[w for w in dict.fromkeys(q[2:]) if w not in inb]; ix={}; rows=[]
    for l in lzma.open(f'lp/{cn}.cert.xz','rt'):
        h,k=l.rstrip('\n').split('|',1); f=h.split(); ix[f[0]]=len(rows); cs=[]
        for c in f[4:]:
            g,lo,hi=c.split(','); g=int(g)
            if g<NL: cs.append(g|int(lo)<<16|(255 if hi=='-1' else int(hi))<<24)
        rows.append((B.ix[S[int(f[1])]],int(f[2]),struct.pack('<%dI'%len(cs),*cs),k))
    pf.Y=[r[0] for r in rows]; pf.R=[r[1] for r in rows]; pf.CS=[r[2] for r in rows]; pf.KD=[]
    for r in rows:
        a=[]
        for t in r[3].split(): g,i=t.split(','); a+=[int(g),ix[i]]
        pf.KD.append(tuple(a))
    return finish(pf)
def finish(pf):
    assert SL[pf.Y[0]]==pf.y; n=len(pf.Y); blk=[w for w in pf.U if w in CAND]; pf.nblk=len(blk); pf.rep={}; [pf.rep.setdefault(gi[w],w) for w in blk if w in gi]; pf.free=[w for w in blk if w not in gi]; pf.pre=[gi[w] for w in pf.U if w in gi]
    av=cap.copy()
    for g in pf.pre: av[g]-=1
    assert (av>=0).all(); av=av.tolist(); pf.av=av; pth=[None]*n; pth[0]=(); o=[0]
    for b in o:
        k=pf.KD[b]; p=pth[b]
        for z in range(0,len(k),2):
            c=k[z+1]
            if pth[c] is None and av[k[z]]>p.count(k[z]): pth[c]=p+(k[z],); o.append(c)
    pf.o=o; pf.p=pth; L=np.array([len(c)//4 for c in pf.CS]); own=np.repeat(np.arange(n),L); a=np.frombuffer(b''.join(pf.CS),dtype='<u4'); g=a&0xffff; hi=a>>24; A=np.array(av); m=(hi!=255)&(hi<=A[g]); own=own[m]; g=g[m]; rc=np.zeros(n,bool); rc[o]=True; m=rc[own]; own=own[m]; g=g[m]; pf.dep={}
    for x in pf.rep: pf.dep[x]=np.unique(own[g==x])
    return pf
def dump(pf,roots):
    """풀이기에서 roots=[(일꾼,번호)]의 증명을 모아 새 증명으로. 불러온 상자는 pf에서 가져온다"""
    need=[[] for _ in range(N+1)]; [need[j].append(i) for j,i in roots]; seen=[set() for _ in range(N+1)]; first=[True]*N; rows={}; tmp=f'/dev/shm/{nm}.dump'
    while any(need):
        if need[N]:
            st=need[N]; need[N]=[]
            while st:
                i=st.pop()
                if i in seen[N]: continue
                seen[N].add(i); k=pf.KD[i]; rows[i<<3|N]=(pf.Y[i],pf.R[i],pf.CS[i],[(k[z],k[z+1]<<3|N) for z in range(0,len(k),2)]); st+=k[1::2]
            continue
        j=max(range(N),key=lambda i:len(need[i])); ids=[i for i in dict.fromkeys(need[j]) if i not in seen[j]]; need[j]=[]
        if not ids: continue
        if os.path.exists(tmp): os.remove(tmp)
        seen[j].update(ids); p=C.E[j].p; p.stdin.write(f"-33 {tmp} {-len(ids)-1 if first[j] else len(ids)} {' '.join(map(str,ids))}\n"); p.stdin.flush(); assert p.stdout.readline().strip()=='D'; first[j]=False
        for l in open(tmp):
            if l[0]=='D': raise RuntimeError('끊긴 상자')
            if l[0]=='I': x=int(l.split()[1]); need[x&7].append(x>>3); continue
            a,b=l.rstrip('\n').split('|'); h=a.split(); cs=[]
            for c in h[4:]: x,lo,hi=c.split(','); cs.append(int(x)|int(lo)<<16|(255 if hi=='-1' else int(hi))<<24)
            kd=[tuple(map(int,t.split(','))) for t in b.split()]; rows[int(h[0])]=(int(h[1]),int(h[2]),struct.pack('<%dI'%len(cs),*cs),kd)
            for _,x in kd:
                i,z=x&7,x>>3
                if i!=j and z not in seen[i]: need[i].append(z)
    if os.path.exists(tmp): os.remove(tmp)
    return rows
def build(rows,root,pf,U,r):
    nw=Proof(); ix={root:0}; o=[root]
    for x in o:
        for _,k in rows[x][3]:
            if k not in ix: ix[k]=len(o); o.append(k)
    nw.Y=[rows[x][0] for x in o]; nw.R=[rows[x][1] for x in o]; nw.CS=[rows[x][2] for x in o]; nw.KD=[tuple(v for g,k in rows[x][3] for v in (g,ix[k])) for x in o]; nw.y,nw.r,nw.U=pf.y,r,U; return finish(nw)
def write(pf,cn,check=True):
    x=subprocess.Popen(f'xz -T1 -1 -c > lp/{cn}.cert.xz',shell=True,stdin=subprocess.PIPE,text=True)
    for i in range(len(pf.Y)):
        c=struct.unpack('<%dI'%(len(pf.CS[i])//4),pf.CS[i]); k=pf.KD[i]; cs=' '.join('%d,%d,%d'%(a&0xffff,a>>16&255,-1 if a>>24==255 else a>>24) for a in c); x.stdin.write(f"{i} {si[SL[pf.Y[i]]]} {pf.R[i]} {len(c)+len(add)} {cs} {ad} |{''.join(f' {k[z]},{k[z+1]}' for z in range(0,len(k),2))}\n")
    x.stdin.close(); x.wait(); open(f'lp/{cn}.grp','w').write('\n'.join(' '.join(w) for w in G)+'\n'); open(f'lp/{cn}.syl','w').write(' '.join(SY)+'\n'); open(f'lp/{cn}.q','w').write(f"{pf.y} {pf.r} {' '.join(u0+pf.U)}\n")
    return subprocess.Popen(['bash','-c',f'../r5_chk/vchk2 dict.txt lp/{cn}.grp lp/{cn}.syl <(xz -dc lp/{cn}.cert.xz) < lp/{cn}.q | tail -n 1'],stdout=subprocess.PIPE,text=True) if check else None
def fix(pf,gw,te):
    global C
    w=pf.rep[gw]; D=pf.dep[gw].tolist(); inD=set(D); pre=list(pf.pre); pre.remove(gw); skip=bytearray(len(pf.Y)); 
    for b in D: skip[b]=1
    C=Cores(pf,skip); par=collections.defaultdict(list); need={}
    for b in D:
        k={x for x in pf.KD[b][1::2] if x in inD and pf.p[x] is not None}; need[b]=len(k); [par[x].append(b) for x in k]
    R={}; flip=collections.Counter(); ready=collections.deque(b for b in D if need[b]==0); stuck=[]; lk=threading.Lock(); fly=[0]; err=[]; t1=time.time(); lastp=[t1]; P(f' {w}: 기대는 상자 {len(D)}/{len(pf.Y)} 맨 아래 {len(ready)}')
    def done(b,r,j,i):
        if b in R: return
        R[b]=(r,j,i)
        if r!='LW'[pf.R[b]]: flip[SL[pf.Y[b]]+'LW'[pf.R[b]]]+=1
        for q in par[b]:
            need[q]-=1
            if need[q]==0 and q not in R: ready.append(q)
    def run(sec):
        def work(j):
            try:
                while time.time()<te and not err:
                    with lk:
                        b=ready.popleft() if ready else None
                        if b is None:
                            if not fly[0]: return
                        else: fly[0]+=1
                    if b is None: time.sleep(.002); continue
                    if b in R:
                        with lk: fly[0]-=1
                        continue
                    r,i=C.ask(j,pf.Y[b],pre+list(pf.p[b]),sec)
                    with lk:
                        fly[0]-=1
                        if r=='?': stuck.append(b)
                        else: done(b,r,j,i)
                    if time.time()-lastp[0]>30: lastp[0]=time.time(); P(f'   {w}: 남은 상자 {len(D)-len(R)} 막힘 {len(stuck)} 뒤집힘 {sum(flip.values())} 메모리 {C.mem():.1f}G')
            except Exception as e: err.append(e)
        th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [t.start() for t in th]; [t.join() for t in th]
        if err: raise err[0]
    def team(b,t):
        end=min(te,time.time()+t); res=[]
        def work(j):
            try:
                while not res and time.time()<end:
                    r,i=C.ask(j,pf.Y[b],pre+list(pf.p[b]),max(.1,min(2,end-time.time())))
                    if r!='?': res.append((r,j,i))
            except Exception as e: err.append(e)
        th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [x.start() for x in th]; [x.join() for x in th]
        if err: raise err[0]
        if res: done(b,*res[0])
        return res[0][0] if res else '?'
    sec=.5; tm=TM; n=0
    if 0 not in inD: R[0]=(pf.r,N,0)
    while 0 not in R and time.time()<te:
        run(sec); stuck=[b for b in dict.fromkeys(stuck) if b not in R]
        if 0 in R or not stuck: break
        n0=len(R); s=set(stuck); up=[b for b in dict.fromkeys(q for b in stuck for q in par[b]) if b not in R and b not in s][:200*N]; hold=list(stuck); stuck.clear(); ready.extend(up); run(sec); stuck[:]=hold
        P(f'   {w}: 막힘 {len(hold)}자리',' '.join(f'{a}{c}' for a,c in collections.Counter(SL[pf.Y[b]]+'LW'[pf.R[b]] for b in hold).most_common(8)),f'남은 상자 {len(D)-len(R)} 위쪽 {len(up)}에서 {len(R)-n0} 뒤집힘 {sum(flip.values())} 집중 {tm:.0f}초 메모리 {C.mem():.1f}G')
        if ready: continue
        for b in sorted(hold,key=lambda b:-len(pf.p[b]))[:24]:
            if b in R or time.time()>te: continue
            team(b,tm)
            if ready: break
        stuck[:]=[b for b in stuck if b not in R]
        if ready: continue
        if C.mem()>MEM: P('   메모리 한도'); break
        r=team(0,min(30,tm*2))
        if r!='?': break
        n+=1; tm*=2; sec=min(sec*2,8)
        if n>=STALL: break
        ready.extend(stuck); stuck.clear()
    r=R[0][0] if 0 in R else '?'; P(f' {w}: 처음 자리 {r} (기대 {pf.r}) 다시 푼 상자 {len(R)}/{len(D)} 뒤집힘 {sum(flip.values())} {dict(flip.most_common(4))} {time.time()-t1:.0f}초'); return r,R
def shrink(cn):
    t=time.time(); subprocess.run(['bash','-c',f'python3 lp/mvs.py {cn} > lp/{cn}.mv; xz -dc lp/{cn}.cert.xz | lp/shrink lp/{cn}.grp 6 lp/{cn}.mv 2> lp/{cn}.err | xz -T1 -1 > lp/{cn}.s.xz && mv lp/{cn}.s.xz lp/{cn}.cert.xz']); s=open(f'lp/{cn}.err').read().split(); os.remove(f'lp/{cn}.mv'); os.remove(f'lp/{cn}.err'); return parse(cn)
if __name__=='__main__':
    pf=parse(cert0); P('불러옴',cert0,'상자',len(pf.Y),'막은 단어',pf.nblk); cur=cert0; k=int(ev('K0','0')); tried=collections.Counter(); last=len(pf.Y); chk=None
    while time.time()-t0<T:
        if pf.nblk==0: P('*** 막은 단어 0개 ***'); break
        if pf.free: P('닫힘으로 정해진 막은 단어',pf.free)
        c=sorted(pf.rep,key=lambda g:(tried[g],pf.rep[g] not in FIRST,len(pf.dep[g]))); P(f'== {cur}: 상자 {len(pf.Y)} 막은 단어 {pf.nblk}',' '.join(f'{pf.rep[g]}{len(pf.dep[g])}' for g in c)[:260]); g=c[0]
        if tried[g]>=int(ev('TRY','3')): P('더 되살리지 못함'); break
        os.environ['_']=''; TM=float(ev('TM','8'))*2**tried[g]
        try: r,R=fix(pf,g,t0+T)
        except RuntimeError as e: P('오류',e); C.stop(); tried[g]+=1; continue
        if r=='?': tried[g]+=1; C.stop(); continue
        x=R[0]; rows=dump(pf,[(x[1],x[2])]); U=[w for w in pf.U if w!=pf.rep[g]] if r==pf.r else [w for w in pf.U if w!=pf.rep[g]]; nw=build(rows,x[2]<<3|x[1],pf,U,r); C.stop(); k+=1; cn=f'{out}_{k}'
        if chk and chk[1].poll() is None: chk[1].wait()
        if chk: a=chk[1].stdout.read(); P('  검사',chk[0],'통과' if 'ALL PROVED' in a else '!! 실패 '+a[:80]); 
        if chk and 'ALL PROVED' not in a: break
        if r!=pf.r: p=write(nw,f'{out}_flip'); P('!! 뒤집힘:',pf.rep[g],p.communicate()[0].strip()); break
        chk=(cn,write(nw,cn)); P(f'  되살림 {pf.rep[g]} → {cn} 상자 {len(nw.Y)} 막은 단어 {nw.nblk}'); old=cur; pf=nw; cur=cn; tried.clear()
        if len(pf.Y)>1.3*last: chk[1].wait(); a=chk[1].stdout.read(); P('  검사',cn,'통과' if 'ALL PROVED' in a else '!! 실패'); n0=len(pf.Y); pf=shrink(cn); last=len(pf.Y); P(f'  줄이기 {n0} → {last}'); chk=(cn+'(줄인 것)',subprocess.Popen(['bash','-c',f'../r5_chk/vchk2 dict.txt lp/{cn}.grp lp/{cn}.syl <(xz -dc lp/{cn}.cert.xz) < lp/{cn}.q | tail -n 1'],stdout=subprocess.PIPE,text=True))
        if k>2 and old.startswith(out+'_'):
            o2=f'{out}_{k-2}'; [os.remove(f) for f in glob.glob(f'lp/{o2}.*')]
    if chk: P('  검사',chk[0],'통과' if 'ALL PROVED' in chk[1].communicate()[0] else '!! 실패')
    P('끝',cur,'상자',len(pf.Y),'막은 단어',pf.nblk)
