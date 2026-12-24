"""par.py 이름 일꾼수 증명(이름만) 초 새증명서 바탕 : 한 자리(환경 QY=글자, QU=쓴단어,.. QB=막은단어,..)를 일꾼 여럿이 상자를 나누며 함께 푼다. LIB=묶음, SAVE=푼 상자를 저장할 묶음이름(못 풀어도 저장), EXEP=coreP12i"""
import sys,signal,selectors
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; z_='                    if (Lib.Y[i],Lib.R[i],c) in hv: continue\n'; assert s.count(z_)==1; s=s.replace(z_,z_+'                    if KEEP is not None and not KEEP[i]: continue\n'); exec(s)
y=ev('QY'); U=[w for w in (ev('QB','')+','+ev('QU','')).split(',') if w and w not in inb]; bad=[w for w in U if w not in gi]; ids=[gi[w] for w in U if w in gi]
LK_=int(ev('LIBK','0'))
def pick_():
    """실은 묶음에서 '쓰여 있어야 하는 단어'가 LIBK개를 넘는 상자는 풀이기에 주지 않는다(파이썬 쪽에는 남겨 두어 근거로 쓴다). 맨 처음 자리의 막은 단어는 세지 않는다"""
    if not LK_ or not Lib.Y: return None
    av=cap.astype(int).copy(); [av.__setitem__(gi[w],av[gi[w]]-1) for w in U if w in gi]; keep=np.zeros(len(Lib.Y),dtype=bool); h=collections.Counter()
    for i in range(len(Lib.Y)):
        c=np.frombuffer(bytes(Lib.CS[i]),dtype=np.uint32); hi=c>>24; g=c&0xffff; q=hi!=255; d=av[g[q]]-hi[q]; k=int(d[d>0].sum()); h[min(k,40)]+=1; keep[i]=k<=LK_
    P('쓰여 있어야 하는 단어 수별 상자',' '.join(f'{k}:{h[k]}' for k in sorted(h) if k<=20),'| 실음',int(keep.sum()),'/',len(keep)); return keep
EXT=Proof(); EXT.Y=[]; EXT.R=[]; EXT.CS=[]; EXT.KD=[]; OFF=0; seed(); NL0=len(Lib.Y); KEEP=pick_(); C=Cores(EXT,[]); lean(EXT) if NL0 and KEEP is None else None; P(y,'쓴 단어',len(U),'판에 없는 단어',bad,'실은 상자',NL0); t1=time.time(); sl=selectors.DefaultSelector()
def exported():
    t=[]
    for j in range(N):
        a=np.memmap(f'/dev/shm/{nm}.{j}',dtype=np.uint32,mode='r'); t.append((int(a[0])|int(a[1])<<32)>>18)
    return t
def save(o):
    rt=[]
    for j in range(N):
        a=np.memmap(f'/dev/shm/{nm}.{j}',dtype=np.uint32,mode='r'); e=int(a[0])|int(a[1])<<32; a=a[16:16+e]; i=0
        while i<e: rt.append((j,int(a[i]))); i+=3+int(a[i+2])
    n0=len(Lib.Y); a=Lib.put(dump(EXT,rt,True,True)[0],True); n=tailsave(n0,o); P('묶음 저장',o,'내보낸 것',len(rt),'새 상자',a,'저장',n)
for j,e in enumerate(C.E): e.p.stdin.write(f'-2 {T}\n{B.ix[y]} {len(ids)} {" ".join(map(str,ids))}\n'); e.p.stdin.flush(); sl.register(e.p.stdout,selectors.EVENT_READ,j)
x=('?',None,None); left=N; tl=time.time()
while left:
    for k,_ in sl.select(5):
        l=k.fileobj.readline(); sl.unregister(k.fileobj); left-=1; P('답',k.data,l[:1],f'{time.time()-t1:.1f}초',l.split(' boxes ')[1][:60].strip() if ' boxes ' in l else l[:80])
        if l[:1] in ('W','L') and x[0]=='?': x=(l[0],k.data,int(l.split(' id ',1)[1].split(' ',1)[0]))
        if x[0]!='?': break
    if x[0]!='?': break
    if time.time()-tl>60: tl=time.time(); P('나눈 상자(MB)',exported(),'메모리',[round(int(open(f'/proc/{e.p.pid}/statm').read().split()[1])*4/1e6,1) for e in C.E])
for k in list(sl.get_map().values()): C.E[k.data].p.send_signal(signal.SIGUSR1); k.fileobj.readline()
if x[0]!='?':
    pf=build(dump(EXT,(x[1],x[2])),y,U,x[0],True); p=write(pf,out); P(y,x[0],'상자',len(pf.Y),'막은',pf.nblk,p.communicate()[0].strip())
if ev('SAVE'): save(ev('SAVE'))
C.stop(); P('끝')
