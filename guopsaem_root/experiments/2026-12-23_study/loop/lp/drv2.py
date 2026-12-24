"""drv.py 이름 1 옛증명 초 새증명서 바탕 : 옛 증명의 뼈대를 따라 내려가며 WORD를 되살린 판의 증명을 만든다(coreP12 derive). DIRECT=뼈대를 안 따르고 바로 풀 글자들, DT0/DT1=그 자리/둑 뒤 풀이 한도"""
import sys,signal
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
P0=parse(cert0); wd=[w for w in ev('WORD','').split(',') if w]; y=P0.y; U=[w for w in P0.U if w not in wd]; hf=f'/dev/shm/{nm}.hint'
C=None
def save(o):
    """모든 풀이기가 나눠 쓴(내보낸) 상자와 그 근거를 묶음으로 저장"""
    t=time.time(); rt=[]
    for j in range(N):
        a=np.memmap(f'/dev/shm/{nm}.{j}',dtype=np.uint32,mode='r'); e=int(a[0])|int(a[1])<<32; a=a[16:16+e]; i=0
        while i<e: rt.append((j,int(a[i]))); i+=3+int(a[i+2])
    n0=len(Lib.Y); a=Lib.put(dump(EXT,rt,True,True)[0],True); n=tailsave(n0,o); P('묶음 저장',o,'내보낸 것',len(rt),'새 상자',a,'저장',n,f'{time.time()-t:.0f}초')
def stopall(*_):
    for e in C.E: e.p.send_signal(signal.SIGUSR1)
signal.signal(signal.SIGUSR1,stopall)
def go():
    global C,EXT,OFF
    with open('lp/'+nm+'.hint','w') as f:
        f.write(f'{len(P0.Y)}\n')
        for i in range(len(P0.Y)): k=P0.KD[i]; f.write(f"{P0.Y[i]} {P0.R[i]} {len(k)//2} {' '.join(map(str,k))}\n")
    EXT=Proof(); EXT.Y=[]; EXT.R=[]; EXT.CS=[]; EXT.KD=[]; OFF=0; seed(); NL0=len(Lib.Y); C=Cores(EXT,[]); lean(EXT) if NL0 else None; P('실음',NL0); ids=[gi[w] for w in U if w in gi]; t1=time.time(); import selectors; sl=selectors.DefaultSelector()
    for j,e in enumerate(C.E):
        p=e.p; p.stdin.write(f'-40 lp/{nm}.hint\n'); [p.stdin.write(f'-42 {B.ix[x]}\n') for x in ev('DIRECT','몽춤슨') if x in B.ix]; p.stdin.write(f'-2 {T}\n-41 {B.ix[y]} {len(ids)} {" ".join(map(str,ids))}\n'); p.stdin.flush(); sl.register(p.stdout,selectors.EVENT_READ,j)
    x=('?',None); left=N; l=''
    while left:
        for k,_ in sl.select():
            l=k.fileobj.readline(); sl.unregister(k.fileobj); left-=1
            if l[:1] in ('W','L'): x=(k.data,l[0],int(l.split(' id ',1)[1].split(' ',1)[0])); left=0; break
    P(y,x,f'{time.time()-t1:.1f}초','막은',len(U),l[:200])
    if x[0]!='?':
        for k in list(sl.get_map().values()): C.E[k.data].p.send_signal(signal.SIGUSR1); P('다른 풀이기 멈춤',k.data,k.fileobj.readline()[:60].strip())
        pf=build(dump(EXT,(x[0],x[2])),y,U,x[1],True); q=write(pf,out); P('상자',len(pf.Y),'막은',pf.nblk,q.communicate()[0].strip())
    else:
        for k in list(sl.get_map().values()): C.E[k.data].p.send_signal(signal.SIGUSR1); k.fileobj.readline()
    if ev('SAVE'): save(ev('SAVE'))
    C.stop()
go(); P('끝')
