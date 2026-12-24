"""증명 고치기로 오르기(풀이기를 직접 부리고, 막힌 자리는 그 안에서 다시 "막고 풀고 되살리기"를 한다).
climb3.py 이름 일꾼수 증명서 총초 기록이름 [바탕파일] ; 환경 MEM(기가) TM(집중 첫 초) LIVE STALL(집중 두 배를 몇 번까지) FIRST(먼저 되살릴 단어,..)
증명서의 물음은 하나. 되살릴 때마다 저장 + vchk2(뒤에서), 풀이기는 새로 켠다."""
import array,sys,time,os,re,json,lzma,collections,subprocess,struct,threading,mmap,glob,pickle
sys.path[:0]=['.','lp','cross']; import numpy as np; from naive import W as WW,acc; from hub6 import FW; from eng import Eng
nm,N,cert0,T,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),sys.argv[5]; ev=os.environ.get; bfile=sys.argv[6] if len(sys.argv)>6 else 'lp/toM.txt'
MEM=float(ev('MEM','6')); TM=float(ev('TM','8')); LIVE=ev('LIVE','400000'); STALL=int(ev('STALL','4')); DMAX=int(ev('DMAX','2')); FIRST=[w for w in ev('FIRST','').split(',') if w]; LCAP=(3<<30)*4+64
bs=open(bfile).read().strip(); bs=bs if bs[0]=='%' else '%,'+bs; keep={'면'+x for x in bs[1:].split(',')[0].split('.') if x}; u0=[w for w in FW if w not in keep]+[w for w in bs.split(',')[1:] if w]; inb=set(u0)
CAND=set(open(ev('CAND','lp/rh5.txt')).read().strip().split(',')); t0=time.time(); sys.setrecursionlimit(1000000)
def P(*z): print('%6.0f'%(time.time()-t0),*z,flush=True)
class Proof: # 번호 0이 뿌리. CS는 (묶음|아래<<16|위<<24) 꾸러미, KD는 (묶음,번호) 이어 붙인 것
    pass
class Pk: # 근거 목록을 바이트로 눌러 담는다(정수 객체를 만들지 않아 메모리가 크게 준다)
    def __init__(s,a=()): s.a=[x if x is None or isinstance(x,bytes) else struct.pack('<%dI'%len(x),*x) for x in a]
    def append(s,v): s.a.append(v)
    def __len__(s): return len(s.a)
    def __getitem__(s,i): x=s.a[i]; return struct.unpack('<%dI'%(len(x)//4),x)
    def __setitem__(s,i,v): s.a[i]=struct.pack('<%dI'%len(v),*v)
class Lib: # 이미 아는 상자들(따로 참인 말이라 판이 바뀌어도 그대로 쓴다). 실패한 시도에서 푼 것과 다른 증명의 상자
    Y=[];R=[];CS=[];KD=Pk();key={}
    @classmethod
    def put(L,rows,leaf=False):
        """rows: 이름 → (글자,답,조건,[(묶음,이름)..]). 근거가 빠진 것은 뺀다"""
        known=lambda k: leaf and k&7==N and k>>3>=OFF # 불러온 묶음 상자는 이미 있으므로 번호만 쓴다
        bad=[x for x,r in rows.items() if any(k not in rows and not known(k) for _,k in r[3])]; par=collections.defaultdict(list)
        if bad:
            for x,r in rows.items():
                for _,k in r[3]: par[k].append(x)
            z=set(bad); q=list(bad)
            for x in q:
                for p in par[x]:
                    if p not in z: z.add(p); q.append(p)
            rows={x:r for x,r in rows.items() if x not in z}
        n0=len(L.Y); ix={}; new=[]
        for x,(y,r,cs,kd) in rows.items():
            k=hash((y,r,cs)); i=L.key.get(k)
            if i is None: i=L.key[k]=len(L.Y); L.Y.append(y); L.R.append(r); L.CS.append(cs); L.KD.append(None); new.append((i,kd))
            ix[x]=i
        for i,kd in new: L.KD[i]=tuple(v for g,k in kd for v in (g,ix[k] if k in ix else (k>>3)-OFF))
        return len(L.Y)-n0,len(bad)
OFF=0
class Csv: # 조건 바이트를 따로 들지 않고 공유 메모리의 자리만 기억한다
    def __init__(s,m): s.m=m; s.o=array.array('Q'); s.n=array.array('I'); s.x={}
    def add(s,o,n): s.o.append(o); s.n.append(n)
    def append(s,b): s.x[len(s.o)]=b; s.o.append(0); s.n.append(len(b))
    def fix(s,i,o): s.o[i]=o; s.x.pop(i,None)
    def __len__(s): return len(s.o)
    def __getitem__(s,i): b=s.x.get(i) if s.x else None; return b if b is not None else s.m[s.o[i]:s.o[i]+s.n[i]]
class Cat: # 두 목록을 이어 붙인 것처럼 본다
    def __init__(s,a,b): s.a=a; s.b=b; s.k=len(a)
    def __len__(s): return s.k+len(s.b)
    def __getitem__(s,i): return s.a[i] if i<s.k else s.b[i-s.k]
def lean(pf):
    """풀이기를 띄운 뒤 부른다. 실은 묶음의 조건을 공유 메모리에서 바로 읽게 바꾼다"""
    v=Csv(C.m); o=64+sum(12+len(c) for c in pf.CS); hv={(pf.Y[i],pf.R[i],pf.CS[i]) for i in range(len(pf.Y))}
    for i,c in enumerate(Lib.CS):
        if (Lib.Y[i],Lib.R[i],c) in hv: v.append(c); continue
        v.add(o+12,len(c)); o+=12+len(c)
    assert o==64+4*struct.unpack('<Q',C.m[0:8])[0]; assert all(v[i]==Lib.CS[i] for i in range(0,len(v),997)); Lib.CS=v
class Cores:
    def __init__(s,pf,skip):
        for f in glob.glob(f'/dev/shm/{nm}.*'): os.remove(f)
        s.E=[]; f=f'/dev/shm/{nm}.{N}'; fd=os.open(f,os.O_RDWR|os.O_CREAT,0o600); os.ftruncate(fd,LCAP); m=mmap.mmap(fd,0); os.close(fd); o=64
        global OFF
        if pf:
            b=[]; k=0; OFF=len(pf.Y)
            for i in range(len(pf.Y)):
                if skip[i]: continue
                c=pf.CS[i]; b.append(struct.pack('<3I',i,pf.Y[i]|pf.R[i]<<16,len(c)//4)); b.append(c); k+=1
                if len(b)>20000: d=b''.join(b); m[o:o+len(d)]=d; o+=len(d); b=[]
            if Lib.Y:
                hv={(pf.Y[i],pf.R[i],pf.CS[i]) for i in range(len(pf.Y)) if not skip[i]}
                for i,c in enumerate(Lib.CS):
                    if (Lib.Y[i],Lib.R[i],c) in hv: continue
                    b.append(struct.pack('<3I',OFF+i,Lib.Y[i]|Lib.R[i]<<16,len(c)//4)); b.append(c)
                    if len(b)>20000: d=b''.join(b); m[o:o+len(d)]=d; o+=len(d); b=[]
                del hv
            d=b''.join(b); m[o:o+len(d)]=d; o+=len(d)
        m[0:8]=struct.pack('<Q',(o-64)//4); s.m=m
        for j in range(N): s.E.append(Eng(u0,ev('EXEP','./lp/coreP6n'),tt=int(ev('TT','8')),opts=f'LIVE {LIVE};NOISE {3+2*j};SEED {j+1}',env=dict(PARNAME=nm,PARID=str(j),PARN=str(N+1),XMIN=ev('XMIN','20'),LIBU=ev('LIBU','2'),KB2=ev('KB2','64'))))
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
        if not (isinstance(Lib.CS,Csv) and Lib.CS.m is s.m): s.m.close() # 묶음이 아직 이 자리를 읽고 있으면 닫지 않는다
        for f in glob.glob(f'/dev/shm/{nm}.*'): os.remove(f)
C=Cores(None,None); B=C.B; SY,si,G,add=B.frame(); NL=len(B.g); SL=list(B.S); src=[[B.ix[x] for x in acc[ws[0]] if x in B.ix] for ws in B.g]; cap=np.array([len(ws) for ws in B.g]); ad=' '.join(add); C.stop(); gi=B.gi; val=B.val
DSX={} # 규칙까지의 거리(벗기기에서만)
LEAF=lambda k: 0 if len(k) or not ev('FIX') else 8 # 수가 없는(닫힘·규칙) 상자 표시: 벗기기에서는 풀이기가 다시 쓰지 않는다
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
CG=collections.Counter(gi[w] for w in CAND if w in gi)
def finish(pf,main=True):
    n=len(pf.Y)
    if main:
        assert SL[pf.Y[0]]==pf.y; blk=[w for w in pf.U if w in CAND]; pf.nblk=len(blk); pf.rep={}; pf.ws=collections.defaultdict(list); [(pf.rep.setdefault(gi[w],w),pf.ws[gi[w]].append(w)) for w in blk if w in gi]; pf.free=[w for w in blk if w not in gi]; pf.pre=[gi[w] for w in pf.U if w in gi]
    av=cap.copy()
    for g in pf.pre: av[g]-=1
    assert (av>=0).all(); av=av.tolist(); pf.av=av; pth=[None]*n; pth[0]=(); o=[0]
    for b in o:
        k=pf.KD[b]; p=pth[b]
        for z in range(0,len(k),2):
            c=k[z+1]
            if pth[c] is None and av[k[z]]>p.count(k[z]): pth[c]=p+(k[z],); o.append(c)
    pf.p=pth; L=np.array([len(c)//4 for c in pf.CS]); own=np.repeat(np.arange(n),L); a=np.frombuffer(b''.join(pf.CS),dtype='<u4'); g=a&0xffff; hi=a>>24; rc=np.zeros(n,bool); rc[o]=True; m=(hi!=255)&rc[own]; pf.ow,pf.gg,pf.hh=own[m],g[m],hi[m]
    if main and not ev("NODEP"): pf.dep={x:deps(pf,{x:len(pf.ws[x])}) for x in pf.rep}
    return pf
def deps(pf,cnt):
    """단어를 cnt만큼 되살리면 조건이 깨질 수 있는 상자들"""
    lim=np.full(NL,-1); 
    for g,k in cnt.items(): lim[g]=pf.av[g]+k-1
    return np.unique(pf.ow[pf.hh.astype(int)<=lim[pf.gg]])
def dump(pf,root,many=False,leaf=False):
    """풀이기에서 roots=[(일꾼,번호)]의 증명을 모아 새 증명으로. 불러온 상자는 pf에서 가져온다"""
    need=[[] for _ in range(N+1)]; [need[j].append(i) for j,i in (root if many else [root])]; rk=None; seen=[set() for _ in range(N+1)]; first=[True]*N; rows={}; tmp=f'/dev/shm/{nm}.dump'
    while any(need):
        if need[N]:
            st=need[N]; need[N]=[]
            while st:
                i=st.pop()
                if i in seen[N]: continue
                seen[N].add(i)
                if i>=OFF and leaf: continue
                if i>=OFF: e=i-OFF; k=Lib.KD[e]; k=[v+OFF if z&1 else v for z,v in enumerate(k)]; rows[i<<3|N]=(Lib.Y[e],Lib.R[e],Lib.CS[e],[(k[z],k[z+1]<<3|N) for z in range(0,len(k),2)]); st+=k[1::2]; continue
                k=pf.KD[i]; rows[i<<3|N]=(pf.Y[i],pf.R[i],pf.CS[i],[(k[z],k[z+1]<<3|N) for z in range(0,len(k),2)]); st+=k[1::2]
            continue
        j=max(range(N),key=lambda i:len(need[i])); ids=[i for i in dict.fromkeys(need[j]) if i not in seen[j]]; need[j]=[]
        if not ids: continue
        if os.path.exists(tmp): os.remove(tmp)
        seen[j].update(ids); p=C.E[j].p; p.stdin.write(f"-33 {tmp} {-len(ids)-1 if first[j] else len(ids)} {' '.join(map(str,ids))}\n"); p.stdin.flush(); assert p.stdout.readline().strip()=='D'; first[j]=False
        for l in open(tmp):
            if l[0]=='D':
                if many: continue
                raise RuntimeError('끊긴 상자')
            if l[0]=='I':
                x=int(l.split()[1]); need[x&7].append(x>>3)
                if rk is None: rk=x # 뿌리가 다른 일꾼(또는 불러온) 상자
                continue
            a,b=l.rstrip('\n').split('|'); h=a.split(); cs=[]
            if rk is None: rk=int(h[0])
            for c in h[4:]: x,lo,hi=c.split(','); cs.append(int(x)|int(lo)<<16|(255 if hi=='-1' else int(hi))<<24)
            kd=[tuple(map(int,t.split(','))) for t in b.split()]; DSX[int(h[0])]=int(h[2])>>1; rows[int(h[0])]=(int(h[1]),int(h[2])&1,struct.pack('<%dI'%len(cs),*cs),kd)
            for _,x in kd:
                i,z=x&7,x>>3
                if i!=j and z not in seen[i]: need[i].append(z)
    if os.path.exists(tmp): os.remove(tmp)
    return rows,rk
def build(rr,y,U,r,main=False):
    rows,root=rr
    nw=Proof(); ix={root:0}; o=[root]
    for x in o:
        for _,k in rows[x][3]:
            if k not in ix: ix[k]=len(o); o.append(k)
    nw.Y=[rows[x][0] for x in o]; nw.R=[rows[x][1] for x in o]; nw.CS=[rows[x][2] for x in o]; nw.KD=[tuple(v for g,k in rows[x][3] for v in (g,ix[k])) for x in o]; nw.r=r
    if main: nw.y,nw.U=y,U
    else: nw.pre=U; assert nw.Y[0]==y
    return finish(nw,main)
def write(pf,cn,check=True):
    x=subprocess.Popen(f'xz -T1 -1 -c > lp/{cn}.cert.xz',shell=True,stdin=subprocess.PIPE,text=True)
    for i in range(len(pf.Y)):
        c=struct.unpack('<%dI'%(len(pf.CS[i])//4),pf.CS[i]); k=pf.KD[i]; cs=' '.join('%d,%d,%d'%(a&0xffff,a>>16&255,-1 if a>>24==255 else a>>24) for a in c); x.stdin.write(f"{i} {si[SL[pf.Y[i]]]} {pf.R[i]} {len(c)+len(add)} {cs} {ad} |{''.join(f' {k[z]},{k[z+1]}' for z in range(0,len(k),2))}\n")
    x.stdin.close(); x.wait(); open(f'lp/{cn}.grp','w').write('\n'.join(' '.join(w) for w in G)+'\n'); open(f'lp/{cn}.syl','w').write(' '.join(SY)+'\n'); open(f'lp/{cn}.q','w').write(f"{pf.y} {pf.r} {' '.join(u0+pf.U)}\n")
    return subprocess.Popen(['bash','-c',f'../r5_chk/{ev("VCHK","vchk3")} dict.txt lp/{cn}.grp lp/{cn}.syl <(xz -dc lp/{cn}.cert.xz) < lp/{cn}.q | tail -n 1'],stdout=subprocess.PIPE,text=True) if check else None
def team(y,ids,t,te):
    end=min(te,time.time()+t); res=[]; err=[]
    def work(j):
        try:
            while not res and time.time()<end:
                r,i=C.ask(j,y,ids,max(.1,min(2,end-time.time())))
                if r!='?': res.append((r,j,i))
        except Exception as e: err.append(e)
    th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [x.start() for x in th]; [x.join() for x in th]
    if err: raise err[0]
    return res[0] if res else None
SUB=collections.Counter(); LAST=[None]; KEEP={gi[w] for w in ev('KEEP','').split(',') if w} # 거점이어도 막지 않을 단어
def sub(y,ids,te,dp):
    """막힌 자리 하나: 거점 단어를 모두 막아 풀고, 그 증명을 고쳐 가며 되살린다"""
    c=collections.Counter(ids); ex={g:min(k,int(cap[g])-c[g]) for g,k in CG.items() if cap[g]>c[g] and g not in KEEP}; low=[g for g,k in ex.items() for _ in range(k)]
    if not low: return None
    x=team(y,ids+low,float(ev('SUBT','0')) or max(6,12/dp),te)
    if not x: SUB['바닥부터 모름']+=1; return None
    rem=dict(ex); fr=float(ev('FR0','1')) if dp<=int(ev('DP','1')) else 1.0; q=None
    while rem and time.time()<te:
        q=q or build(dump(EXT,(x[1],x[2])),y,ids+[g for g,k in rem.items() for _ in range(k)],x[0]); d={g:len(deps(q,{g:rem[g]})) for g in rem}; L=sorted(rem,key=lambda g:d[g]); z=[g for g in L if d[g]==0]; S=z+L[len(z):len(z)+max(1,int(fr*(len(L)-len(z))))]; S={g:rem[g] for g in S}
        r=repair(q,S,min(te,time.time()+max(8,(te-time.time())*.4)),dp)
        if r:
            if r[1]!=-1: x=r; q=None
            else: q.pre=ids+[g for g,k in rem.items() if g not in S for _ in range(k)]; finish(q,False)
            [rem.pop(g) for g in S]; fr=min(1,fr*2)
        elif len(S)-len(z)<=1: SUB['한 단어에서 막힘']+=1; return None
        else: fr/=3
    if rem: SUB['시간']+=1; return None
    SUB['풀림']+=1
    return x if x[1]!=-1 else None
def plan(pf,pre,start=0,cut=None):
    """쓴 단어가 pre인 자리로 뿌리를 옮길 때 다시 풀어야 할 상자: 뿌리에서 내려가며 그 자리를 담지 못하는 상자만(담으면 그대로 참)"""
    av=cap.copy()
    for g in pre: av[g]-=1
    assert (av>=0).all(); av=av.tolist(); pp={start:()}; o=[start]; D=[]
    for b in o:
        p=pp[b]; a=np.frombuffer(pf.CS[b],dtype='<u4'); ok=True
        for c in a.tolist():
            g=c&0xffff; v=av[g]-p.count(g)
            if v<(c>>16&255) or v>(c>>24): ok=False; break
        if ok: continue
        D.append(b); k=pf.KD[b]
        if cut and len(D)>cut: return None,None
        for z in range(0,len(k),2):
            if k[z+1] not in pp and av[k[z]]>p.count(k[z]): pp[k[z+1]]=p+(k[z],); o.append(k[z+1])
    return D,pp
def holes(pf,pre,D,pp):
    """본뜬 증명에서 근거가 비는 곳의 수: 이기는 자리의 답 단어가 이미 쓰였거나, 지는 자리에 새로 생긴 수"""
    av=cap.copy(); np.subtract.at(av,pre,1); av=av.tolist(); n=0
    for b in D:
        p=pp[b]; k=pf.KD[b][0::2]
        if pf.R[b]: z=not any(av[g]>p.count(g) for g in k); n+=z*(1 if p else 1000)
        else: q=set(k); n+=sum(1 for g in OUTG[pf.Y[b]] if g not in q and av[g]>p.count(g))
    return n
class KDV: # 근거 목록을 복사하지 않고 그때그때 번호만 밀어 준다(메모리 절약)
    def __init__(s,k,o): s.k=k; s.o=o
    def __getitem__(s,i): return s.k[i] if i<s.o else tuple(v+s.o if z&1 else v for z,v in enumerate(Lib.KD[i-s.o]))
CK=[time.time(),0]
def push(n0):
    """Lib의 n0번부터를 풀이기의 묶음 자리(공유 메모리)에 덧붙인다"""
    d=b''.join(struct.pack('<3I',OFF+i,Lib.Y[i]|(Lib.R[i]|LEAF(Lib.KD[i]))<<16,len(Lib.CS[i])//4)+Lib.CS[i] for i in range(n0,len(Lib.Y)))
    o=64+4*struct.unpack('<Q',C.m[0:8])[0]
    if o+len(d)>LCAP: P('   받을 자리 없음'); return
    C.m[o:o+len(d)]=d; C.m[0:8]=struct.pack('<Q',(o+len(d)-64)//4)
    if isinstance(Lib.CS,Csv):
        for i in range(n0,len(Lib.Y)): n=Lib.CS.n[i]; Lib.CS.fix(i,o+12); o+=12+n
def addin():
    """도움 계산(helper.py)이 놓고 간 상자를 도는 중에 받아 싣는다. 실은 수를 돌려준다"""
    k=0
    for f in sorted(glob.glob(f'lp/{nm}.add.*.pkl')):
        n0=len(Lib.Y); a=Lib.put(pickle.load(open(f,'rb'))); os.remove(f); push(n0); k+=a[0]
    if k: P(f'   도움 계산에서 받은 상자 {k}')
    return k
def tailsave(n0,o):
    """n0번 뒤에 더해진 상자와 그 근거만 작은 묶음으로 저장한다"""
    keep=bytearray(len(Lib.Y)); st=list(range(n0,len(Lib.Y)))
    for i in st: keep[i]=1
    while st:
        for x in Lib.KD[st.pop()][1::2]:
            if not keep[x]: keep[x]=1; st.append(x)
    I=[i for i in range(len(Lib.Y)) if keep[i]]; ix={i:n for n,i in enumerate(I)}; K=[]
    for i in I: k=Lib.KD[i]; K.append(struct.pack('<%dI'%len(k),*[ix[v] if z&1 else v for z,v in enumerate(k)]))
    with lzma.open(f'lp/{o}.libtmp','wb',preset=0) as h: pickle.dump(([Lib.Y[i] for i in I],[Lib.R[i] for i in I],[Lib.CS[i] for i in I],K),h,4)
    os.replace(f'lp/{o}.libtmp',f'lp/{o}.lib.xz'); return len(I)
def ckpt(pf,R,left):
    """오래 걸리는 되살리기의 중간 저장"""
    if time.time()-CK[0]<float(ev('CKPT','420')) or len(R)-CK[1]<100: return
    t=time.time()
    try:
        a=Lib.put(dump(pf,[(j,i) for _,j,i in list(R.values()) if j>=0],True,True)[0],True)
        with lzma.open(f'lp/{nm}.libtmp','wb',preset=0) as f: pickle.dump((Lib.Y,Lib.R,Lib.CS,Lib.KD.a),f,4)
        os.replace(f'lp/{nm}.libtmp',f'lp/{nm}.lib.xz'); P(f'   중간 저장 새 상자 {a[0]} 모두 {len(Lib.Y)} {time.time()-t:.0f}초')
    except Exception as e: P('   중간 저장 실패',repr(e)[:200])
    CK[0]=time.time(); CK[1]=len(R)
class Near: # 막힌 자리와 같은 글자의 아는 상자 가운데 어긋나는 조건이 적은 것을 찾는다
    def __init__(s,pf):
        a=Proof(); s.a=a; o=len(pf.Y); assert o==OFF; a.Y=pf.Y+Lib.Y; a.R=pf.R+Lib.R; a.CS=Cat(pf.CS,Lib.CS); a.KD=KDV(pf.KD,o); s.by=collections.defaultdict(list); [s.by[y].append(i) for i,y in enumerate(a.Y)]; s.c={}
    def best(s,y,ids,k):
        if y not in s.c:
            I=s.by[y]; L=np.array([len(s.a.CS[i])//4 for i in I],dtype=np.int64); x=np.frombuffer(b''.join(s.a.CS[i] for i in I),dtype='<u4'); s.c[y]=(np.array(I,dtype=np.int32),np.repeat(np.arange(len(I),dtype=np.int32),L),(x&0xffff).astype(np.uint16),(x>>16&255).astype(np.uint8),(x>>24).astype(np.uint8),np.array([s.a.R[i] for i in I]))
            while sum(len(q[1]) for q in s.c.values())>12_000_000 and len(s.c)>1: s.c.pop(next(iter(s.c))) # 표가 커지면 오래된 것부터 버린다
        I,own,g,lo,hi,r=s.c[y]
        if not len(I): return []
        av=cap.astype(np.int16); np.subtract.at(av,ids,1); v=av[g]; d=np.maximum(lo.astype(np.int16)-v,0)+np.maximum(v-hi.astype(np.int16),0); n=np.bincount(own,weights=d,minlength=len(I)); out=[]
        for q in (0,1):
            z=np.where(r==q)[0]; z=z[np.argsort(n[z],kind='stable')[:k]]; out+=[(n[i],int(I[i])) for i in z]
        return [i for _,i in sorted(out)]
NR=[None]
def xfer(y,ids,te,dp):
    """비슷한 자리의 증명을 이 자리로 옮겨 고친다"""
    if NR[0] is None: NR[0]=Near(EXT)
    cs=[]
    for b in NR[0].best(y,ids,int(ev('NK','8'))): # 어긋나는 조건 수가 아니라 실제로 고칠 상자 수가 적은 것부터
        D,pp=plan(NR[0].a,ids,b,int(ev('NCUT','4000')))
        if D is None: SUB['옮기기 너무 큼']+=1; continue
        cs.append((len(D)+30*holes(NR[0].a,ids,D,pp),b,D,pp))
    cs.sort(key=lambda z:z[0])
    for _,b,D,pp in cs[:int(ev('NT','5'))]:
        if time.time()>te: break
        x=repair(NR[0].a,None,min(te,time.time()+max(4,len(D)/150)),dp,mv=ids,pl=(b,D,pp))
        if x and x[1]>=0: SUB['옮겨서 풀림']+=1; return x
    SUB['옮기기 실패']+=1; return None
OUTG=[[] for _ in SL]; TOG=[B.ix[ws[0][-1]] for ws in B.g]
for g_ in range(NL):
    for x_ in src[g_]: OUTG[x_].append(g_)
class Nd: pass
def deep(y,ids,te):
    """한 자리를 자식 자리들로 나눠 가며 푼다. 일꾼마다 다른 자식을 맡고, 푼 상자는 함께 쓴다"""
    uc=collections.Counter(ids); lk=threading.Lock(); busy=set(); err=[]
    def mk(y,p,par): n=Nd(); n.y=y; n.p=p; n.par=par; n.r=None; n.t=0; n.k=None; return n
    root=mk(y,(),None)
    def settle(n):
        while n is not None and n.k is not None and n.r is None:
            if any(c.r=='L' for c in n.k): n.r='W'
            elif all(c.r=='W' for c in n.k): n.r='L'
            else: return
            n=n.par
    def cost(n):
        if n.r: return (0,1e9) if n.r=='W' else (1e9,0)
        if n.k is None: return 1+n.t,1+n.t
        k=[cost(c) for c in n.k]; return min(x[1] for x in k),sum(x[0] for x in k)
    def pick(n):
        if n.r: return None
        if n.k is None: return None if n in busy else n
        ks=[(cost(c),i,c) for i,c in enumerate(n.k) if not c.r]; ks.sort(key=lambda z:(z[0][1]+.3*z[0][0],z[1]))
        for _,_,c in ks:
            x=pick(c)
            if x: return x
        return None
    def expand(n):
        u=uc+collections.Counter(n.p); n.k=[mk(TOG[g],n.p+(g,),n) for g in OUTG[n.y] if cap[g]-u[g]>0]
        if not n.k: n.r='L'
    def work(j):
        try:
            while root.r is None and time.time()<te and not err:
                with lk:
                    n=pick(root)
                    if n: busy.add(n)
                if not n: time.sleep(.02); continue
                t=1 if n.t==0 else 4 if n.t<=1 else 12; r,i=C.ask(j,n.y,ids+list(n.p),t)
                with lk:
                    busy.discard(n); n.t+=t
                    if r!='?': n.r=r; settle(n.par)
                    elif n.t>=5: expand(n); settle(n)
        except Exception as e: err.append(e)
    th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [x.start() for x in th]; [x.join() for x in th]
    if err: raise err[0]
    if not root.r: SUB['나눠도 모름']+=1; return None
    def post(n):
        if n.k is None: return True
        for c in (n.k if n.r=='L' else [c for c in n.k if c.r=='L'][:1]):
            if not post(c): return False
        n.x=team(n.y,ids+list(n.p),20,te+60); return bool(n.x) and n.x[0]==n.r
    if post(root):
        SUB['나눠서 풀림']+=1; return root.x if root.k is not None else team(y,ids,20,te+60)
    SUB['나눠 풀었으나 상자 못 만듦']+=1; return None
DOOR=[gi[w] for w in ev('DOORS','').split(',') if w]; DS=set(DOOR); ING=[[] for _ in SL]
for g_ in range(NL): ING[TOG[g_]].append(g_)
def clos(ids,ky=True):
    """문 단어를 낼 수 없다고 치고 정해지는 글자들과 그 이유(닫힘 + 한 글자짜리 고리의 홀짝은 안 씀)"""
    av=cap.copy(); np.subtract.at(av,ids,1); al=[av[g]>0 and g not in DS for g in range(NL)]; S={}; wit={}; oc=[sum(al[g] for g in OUTG[y]) for y in range(len(SL))]; q=[y for y in range(len(SL)) if not oc[y]]
    for y in q: S[y]='T'
    for y in q:
        if S[y]=='T':
            for g in ING[y]:
                if al[g]:
                    for x in src[g]:
                        if x not in S: S[x]='V'; wit[x]=g; q.append(x)
        else:
            for g in ING[y]:
                if al[g]:
                    al[g]=False
                    for x in src[g]:
                        oc[x]-=1
                        if not oc[x] and x not in S: S[x]='T'; q.append(x)
    return S,wit,av
def rule(y,ids,te,cap_=400):
    """문 단어가 지는 수라는 것을 써서 규칙으로 정해지는 자리면, 필요한 문 자리만 골라 먼저 푼다. 되면 '문 풀림' 뒤 그 자리를 다시 묻는다"""
    S,wit,av=clos(ids)
    if y not in S: return None
    todo={}; st=[(y,())]; vis=set()
    while st:
        x,p=st.pop(); k=(x,tuple(sorted(p)))
        if k in vis: continue
        vis.add(k)
        if len(vis)>cap_: SUB['규칙 너무 큼']+=1; return None
        u=collections.Counter(p)
        if S[x]=='V': g=wit[x]; st.append((TOG[g],p+(g,))); continue
        for g in OUTG[x]:
            if av[g]-u[g]<=0: continue
            if g in DS: todo.setdefault((TOG[g],tuple(sorted(p+(g,)))),1)
            else: st.append((TOG[g],p+(g,)))
    ok=0
    for z,p in sorted(todo,key=lambda t:len(t[1])):
        if time.time()>te: break
        x=team(z,ids+list(p),2,te) or deep(z,ids+list(p),min(te,time.time()+60))
        if not x: SUB['문 못 풂']+=1; return None
        if x[0]=='L': SUB['문이 이김']+=1; return None
        ok+=1
    SUB['규칙 펼침 문']+=ok; r=team(y,ids,6,te)
    if not r: r=deep(y,ids,min(te,time.time()+40))
    SUB['규칙으로 풀림' if r else '펼쳐도 모름']+=1; return r
def repair(pf,cnt,te,dp,name='',mv=None,pl=None):
    """pf의 증명에서 cnt만큼 단어를 되살린 판의 뿌리 답 (답,일꾼,번호). 기대는 상자를 끝쪽부터 다시 푼다"""
    rt=0
    if mv is None: D=deps(pf,cnt).tolist(); c=collections.Counter(pf.pre); c.subtract(cnt); assert min(c.values())>=0; pre=list(c.elements()); pp=pf.p
    else: pre=list(mv); rt,D,pp0=pl or (0,*plan(pf,pre)); pp=collections.defaultdict(lambda:None,pp0)
    inD=set(D)
    if rt not in inD: return (pf.R[rt] and 'W' or 'L',-1,rt)
    par=collections.defaultdict(list); need={}
    for b in D:
        k={x for x in pf.KD[b][1::2] if x in inD and pp[x] is not None}; need[b]=len(k); [par[x].append(b) for x in k]
    R={}; flip=collections.Counter()
    if name: LAST[0]=R
    if name and dp==0: # 도움 계산에 판(막은 단어와 앞 수순)을 알린다
        if os.path.exists(f'lp/{nm}.stuck'): os.remove(f'lp/{nm}.stuck')
        open(f'lp/{nm}.blk.tmp','w').write(','.join(B.g[g][0] for g in pre)); os.replace(f'lp/{nm}.blk.tmp',f'lp/{nm}.blk')
    flip=collections.Counter(); ready=collections.deque(b for b in D if need[b]==0); stuck=[]; lk=threading.Lock(); fly=[0]; err=[]; lastp=[time.time()]
    if name: P(f' {name}: 기대는 상자 {len(D)}/{len(pf.Y)} 맨 아래 {len(ready)}')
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
                    r,i=C.ask(j,pf.Y[b],pre+list(pp[b]),sec)
                    with lk:
                        fly[0]-=1
                        if r=='?': stuck.append(b)
                        else: done(b,r,j,i)
                    if name and time.time()-lastp[0]>30: lastp[0]=time.time(); P(f'   {name}: 남은 상자 {len(D)-len(R)} 막힘 {len(stuck)} 뒤집힘 {sum(flip.values())} 메모리 {C.mem():.1f}G')
            except Exception as e: err.append(e)
        th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [t.start() for t in th]; [t.join() for t in th]
        if err: raise err[0]
    sec=.5 if dp==0 else .3; tm=TM/2**dp; st=TM*6/3**dp; n=0; tried=set(); seen={}; rate=1.; Z=collections.Counter()
    while rt not in R and time.time()<te:
        run(sec); stuck=[b for b in dict.fromkeys(stuck) if b not in R]
        if rt in R: break
        if not stuck: # 줄이기로 근거가 서로 물리면 아무것도 준비되지 않는다: 끝에 가까운 것부터 그냥 묻는다
            left=sorted((b for b in D if b not in R),key=lambda b:-len(pp[b]))
            if not left: break
            if name: P(f'   {name}: 서로 기다림 {len(left)}개 → 끝쪽 40개부터')
            ready.extend(left[:40]); continue
        top=name and dp==0 and mv is None and pf is EXT
        if top:
            ckpt(pf,R,len(D)-len(R))
        if name and dp==0 and addin(): ready.extend(stuck); stuck.clear(); continue
        n0=len(R); s=set(stuck); up=[b for b in dict.fromkeys(q for b in stuck for q in par[b]) if b not in R and b not in s and seen.get(b,1<<30)>need[b]][:int(max(10,200*rate))*N]; hold=list(stuck); stuck.clear(); t1=time.time(); seen.update((b,need[b]) for b in up); ready.extend(up); run(sec); stuck[:]=hold; Z['위 묻기']+=time.time()-t1
        if rt in R: break # 뿌리가 풀렸으면 남은 상자는 필요 없다
        if up: rate=.5*rate+.5*min(1,2*sum(b in R for b in up)/len(up))
        if name: P(f'   {name}: 막힘 {len(hold)}자리',' '.join(f'{a}{c}' for a,c in collections.Counter(SL[pf.Y[b]]+'LW'[pf.R[b]] for b in hold).most_common(8)),f'남은 상자 {len(D)-len(R)} 위쪽 {len(up)}에서 {len(R)-n0} 뒤집힘 {sum(flip.values())} 집중 {tm:.0f}초 메모리 {C.mem():.1f}G',dict(SUB),{a:int(v) for a,v in Z.items()})
        if name: open(f'lp/{nm}.stuck','w').write('\n'.join(SL[pf.Y[b]]+'LW'[pf.R[b]]+' '+','.join(B.g[g][0] for g in pp[b]) for b in hold)+'\n')
        if name and len(hold)<=3: [P('      자리',SL[pf.Y[b]],'←',' '.join(B.g[g][0] for g in pp[b][-16:])) for b in hold]
        if ready: continue
        t1=time.time()
        for b in sorted(hold,key=lambda b:-len(pp[b]))[:24]:
            if b in R or time.time()>te: continue
            if name and dp==0 and glob.glob(f'lp/{nm}.add.*.pkl'): break
            ids=pre+list(pp[b]); x=rule(pf.Y[b],ids,te) if DOOR and dp==0 else None
            if not x: x=xfer(pf.Y[b],ids,min(te,time.time()+st),dp+1) if dp<int(ev('XD','1')) and b not in tried else None; tried.add(b)
            if not x: x=team(pf.Y[b],ids,tm,te)
            if not x and dp<DMAX: x=sub(pf.Y[b],ids,min(te,time.time()+st),dp+1)
            if not x and dp==0: x=deep(pf.Y[b],ids,min(te,time.time()+float(ev('DEEP','90'))*2**n))
            if x: done(b,*x)
            if ready and time.time()-t1>float(ev('HOLD','40')): break
        Z['막힌 자리']+=time.time()-t1
        stuck[:]=[b for b in stuck if b not in R]
        if ready: continue
        if C.mem()>MEM: P('   메모리 한도'); break
        if name and dp==0 and addin(): ready.extend(stuck); stuck.clear(); continue
        x=team(pf.Y[rt],pre,min(30,tm*2),te)
        if x: done(rt,*x); break
        n+=1; tm*=2; st*=2; sec=min(sec*2,8)
        if n>=(STALL if dp==0 else 1): break
        ready.extend(stuck); stuck.clear()
    if name: P(f' {name}: 처음 자리 {R[rt][0] if rt in R else "?"} (기대 {pf.r}) 다시 푼 상자 {len(R)}/{len(D)} 뒤집힘 {sum(flip.values())} {dict(flip.most_common(4))}')
    return R.get(rt)
def fix(pf,gs,te):
    global C,EXT
    cnt={g:len(pf.ws[g]) for g in gs}; skip=bytearray(len(pf.Y))
    # 되살린 단어가 쓰이고 난 자리는 막은 판과 같으므로 옛 상자를 모두 싣는다(상자마다 조건이 붙은 참말)
    if ev('SKIP','0')=='1':
        for b in deps(pf,cnt).tolist(): skip[b]=1
    C=Cores(pf,skip); lean(pf); EXT=pf; NR[0]=None; t1=time.time(); x=repair(pf,cnt,te,0,pf.rep[gs[0]]+('+%d'%(len(gs)-1) if len(gs)>1 else '')); P(f'  {time.time()-t1:.0f}초',dict(SUB)); return x
def bgwrite(pf,cn):
    """뒤에서 저장하고 검사한다. 결과는 lp/이름.chk"""
    pid=os.fork()
    if pid: return cn,pid
    try: p=write(pf,cn); a=p.communicate()[0].strip(); open(f'lp/{cn}.chk','w').write(a)
    finally: os._exit(0)
def bgdone(x,wait=False):
    if not x: return True
    try: p,_=os.waitpid(x[1],0 if wait else os.WNOHANG)
    except ChildProcessError: p=1
    if not p: return False
    a=open(f'lp/{x[0]}.chk').read() if os.path.exists(f'lp/{x[0]}.chk') else '없음'; ok='ALL PROVED' in a; P('  검사',x[0],'통과' if ok else '!! 실패 '+a[:80])
    if not ok: sys.exit(1)
    return True
def shrink(cn):
    t=time.time(); subprocess.run(['bash','-c',f'python3 lp/mvs.py {cn} > lp/{cn}.mv; xz -dc lp/{cn}.cert.xz | lp/shrink lp/{cn}.grp 6 lp/{cn}.mv 2> lp/{cn}.err | xz -T1 -1 > lp/{cn}.s.xz && mv lp/{cn}.s.xz lp/{cn}.cert.xz']); s=open(f'lp/{cn}.err').read().split(); os.remove(f'lp/{cn}.mv'); os.remove(f'lp/{cn}.err'); return parse(cn)
def clean(cn):
    [os.remove(f) for f in glob.glob(f'lp/{cn}.*')]
def seed():
    for f in ev('LIB','').split(','):
        if not f: continue
        pk=next((x for x in (f'lp/{f}.pkl',f'/dev/shm/{f}.lib',f'lp/{f}.lib.xz') if os.path.exists(x)),None)
        if pk and Lib.Y: # 둘째 묶음부터는 합친다
            y,r,c,k=pickle.load((lzma.open if pk.endswith('.xz') else open)(pk,'rb')); k=Pk(k); a=Lib.put({i:(y[i],r[i],c[i],[(q[z],q[z+1]) for q in (k[i],) for z in range(0,len(q),2)]) for i in range(len(y))}); P('합친 묶음',f,a,len(Lib.Y)); continue
        if pk:
            Lib.Y,Lib.R,Lib.CS,Lib.KD=pickle.load((lzma.open if pk.endswith('.xz') else open)(pk,'rb')); Lib.KD=Pk(Lib.KD); Lib.key={hash((y,r,c)):i for i,(y,r,c) in enumerate(zip(Lib.Y,Lib.R,Lib.CS))}; P('아는 상자(묶음)',f,len(Lib.Y)); continue # 맨 앞에 적는다
        q=parse(f); a=Lib.put({i:(q.Y[i],q.R[i],q.CS[i],[(q.KD[i][z],q.KD[i][z+1]) for z in range(0,len(q.KD[i]),2)]) for i in range(len(q.Y))}); P('아는 상자',f,a)
if __name__=='__main__':
    seed()
    pf=parse(cert0); P('불러옴',cert0,'상자',len(pf.Y),'막은 단어',pf.nblk); cur=cert0; k=int(ev('K0','0')); tried=collections.Counter(); since=0; last=len(pf.Y); bg=None; saved=[]; bs=int(ev('BATCH','16')); FR=float(ev('FRAC','.12')); dirty=False
    while time.time()-t0<T:
        z=[g for g in pf.rep if len(pf.dep[g])==0]
        if z or pf.free: # 증명에 쓰이지 않는 단어는 그냥 되살린다
            q={w for g in z for w in pf.ws[g]}|set(pf.free); pf.U=[w for w in pf.U if w not in q]; finish(pf); P(f'  그냥 되살림 {len(q)}',' '.join(sorted(q))[:200]); dirty=True; continue
        if pf.nblk==0: P('*** 막은 단어 0개 ***'); break
        c=sorted(pf.rep,key=lambda g:(tried[pf.rep[g]],pf.rep[g] not in FIRST,len(pf.dep[g]))); P(f'== {cur}: 상자 {len(pf.Y)} 막은 단어 {pf.nblk}',' '.join(f'{pf.rep[g]}{len(pf.dep[g])}' for g in c)[:300])
        gs=[c[0]]; un=np.zeros(len(pf.Y),bool); un[pf.dep[c[0]]]=True; m0=int(un.sum()); lim=max(FR*len(pf.Y),1.25*m0+500)
        for g in c[1:]: # 기대는 상자들의 합집합이 별로 커지지 않는 만큼 묶는다
            if len(gs)>=bs or tried[pf.rep[g]]!=tried[pf.rep[c[0]]]: break
            v=un.copy(); v[pf.dep[g]]=True
            if v.sum()<=lim: gs.append(g); un=v
        if since>=int(ev('TRY','3'))*len(c): P('더 되살리지 못함'); break
        g=gs[0]; TM=float(ev('TM','8'))*min(4,2**(tried[pf.rep[g]]//2)); STALL=max(int(ev('STALL0','1')),min(4,1+tried[pf.rep[g]]) if len(gs)==1 else 1)
        try: x=fix(pf,gs,t0+T if len(gs)==1 else min(t0+T,time.time()+float(ev('BT','240'))))
        except RuntimeError as e: P('오류',e); x=None
        if not x:
            try: # 실패해도 푼 상자는 남긴다
                if len(Lib.Y)>int(ev('LIBMAX','900000')): Lib.Y=[];Lib.R=[];Lib.CS=[];Lib.KD=Pk();Lib.key={}; seed()
                t1=time.time(); a=Lib.put(dump(pf,[(j,i) for _,j,i in LAST[0].values() if j>=0],True,True)[0],True); P(f'  남긴 상자 {a[0]} (빠진 것 {a[1]}) 모두 {len(Lib.Y)} {time.time()-t1:.0f}초'); pickle.dump((Lib.Y,Lib.R,Lib.CS,Lib.KD.a),lzma.open(f'lp/{nm}.libtmp','wb',preset=0),4); os.replace(f'lp/{nm}.libtmp',f'lp/{nm}.lib.xz')
            except Exception as e: P('  남기기 실패',repr(e)[:200])
            C.stop()
            if len(gs)>1: bs=max(1,len(gs)//3)
            else: tried[pf.rep[g]]+=1; since+=1
            continue
        r=x[0]; ws=[w for g in gs for w in pf.ws[g]]; U=[w for w in pf.U if w not in ws]
        if x[1]==-1: pf.U=U; nw=finish(pf); C.stop()
        else: nw=build(dump(pf,(x[1],x[2])),pf.y,U,r,True); C.stop()
        if r!=pf.r: p=write(nw,f'{out}_flip'); P('!! 뒤집힘:',ws,p.communicate()[0].strip()); break
        k+=1; cn=f'{out}_{k}'; pf=nw; cur=cn; since=0; dirty=True; bs=min(int(ev('BATCH','16')),bs*2); P(f'  되살림 {len(ws)}개 {" ".join(ws)[:120]} → {cn} 상자 {len(pf.Y)} 막은 단어 {pf.nblk}')
        if len(pf.Y)>1.3*last:
            bgdone(bg,True); bg=None; p=write(pf,cn,False); n0=len(pf.Y); pf=shrink(cn); last=len(pf.Y); P(f'  줄이기 {n0} → {last}'); p.wait() if p else 0
            bg=(cn,os.fork()); 
            if bg[1]==0:
                a=subprocess.run(['bash','-c',f'../r5_chk/{ev("VCHK","vchk3")} dict.txt lp/{cn}.grp lp/{cn}.syl <(xz -dc lp/{cn}.cert.xz) < lp/{cn}.q | tail -n 1'],capture_output=True,text=True).stdout; open(f'lp/{cn}.chk','w').write(a); os._exit(0)
            saved.append(cn); dirty=False
        elif bgdone(bg): bg=bgwrite(pf,cn); saved.append(cn); dirty=False
        while len(saved)>3: clean(saved.pop(0))
    bgdone(bg,True)
    if dirty: cur=f'{out}_end'; bgdone(bgwrite(pf,cur),True)
    P('끝',cur,'상자',len(pf.Y),'막은 단어',pf.nblk)
