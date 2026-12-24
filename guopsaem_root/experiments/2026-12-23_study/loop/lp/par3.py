"""par.py 이름 일꾼수 증명(이름만) 초 새증명서 바탕 : 한 자리(환경 QY=글자, QU=쓴단어,.. QB=막은단어,..)를 일꾼 여럿이 상자를 나누며 함께 푼다. LIB=묶음, SAVE=푼 상자를 저장할 묶음이름(못 풀어도 저장), EXEP=coreP12i"""
import sys,signal,selectors
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
y=ev('QY'); U=[w for w in dict.fromkeys((ev('QB','')+','+ev('QU','')).split(',')) if w and w not in inb]; bad=[w for w in U if w not in gi]; ids=[gi[w] for w in U if w in gi]; assert all((lambda n:n<=cap[g])(ids.count(g)) for g in set(ids)),'쓴 단어가 남은 개수보다 많다'
EXT=Proof(); EXT.Y=[]; EXT.R=[]; EXT.CS=[]; EXT.KD=[]; OFF=0; seed(); g_=ev('GEN')
if g_: # 근거 없이 조건만 실은 상자(mkgen.py). 끝난 뒤 fillgen.py가 근거를 채운다
    a_,b_,c_,GS=pickle.load(open(f'lp/{g_}.gen','rb')); assert not Lib.Y; Lib.Y=list(a_); Lib.R=list(b_); Lib.CS=list(c_); Lib.KD=[()]*len(a_); Lib.key={(a_[i],b_[i],c_[i]):i for i in range(len(a_))}
NL0=len(Lib.Y); C=Cores(EXT,[]); P(y,'쓴 단어',len(U),'판에 없는 단어',bad,'실은 상자',NL0); t1=time.time(); sl=selectors.DefaultSelector()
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
        l=k.fileobj.readline(); sl.unregister(k.fileobj); left-=1; P('답',k.data,l[:1],f'{time.time()-t1:.1f}초',' p '.join([l.split(' boxes ')[1].split()[0]+'상자',' '.join(l.split(' p ')[1].split()[:3])]) if ' boxes ' in l and ' p ' in l else l[:80])
        if l[:1] in ('W','L') and x[0]=='?': x=(l[0],k.data,int(l.split(' id ',1)[1].split(' ',1)[0]))
        if x[0]!='?': break
    if x[0]!='?' or os.path.exists(f'lp/{nm}.halt'): break # lp/이름.halt 파일을 만들면 저장하고 멈춘다
    if time.time()-tl>60: tl=time.time(); P('나눈 상자(MB)',exported(),'메모리',[round(int(open(f'/proc/{e.p.pid}/statm').read().split()[1])*4/1e6,1) for e in C.E])
for k in list(sl.get_map().values()): C.E[k.data].p.send_signal(signal.SIGUSR1); k.fileobj.readline()
if x[0]!='?':
    pf=build(dump(EXT,(x[1],x[2])),y,U,x[0],True); p=write(pf,out); P(y,x[0],'상자',len(pf.Y),'막은',pf.nblk,p.communicate()[0].strip())
if ev('SAVE'): save(ev('SAVE'))
C.stop(); P('끝')
