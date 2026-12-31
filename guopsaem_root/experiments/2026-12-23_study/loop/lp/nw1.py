"""nw1.py 이름 바탕 0 0.1 : 풀린 이웃의 증명을 길잡이로 삼아 안 풀린 길목을 걸어 본다. 환경 JB='길목:이웃,길목:이웃..' IK=몇번째/몇 TB(한 곳마다 초) WB. 숙제가 몇 개 남는지 보인다"""
import os; s0=open('lp/kpn11.py').read(); exec(s0[:s0.rindex("if __name__=='__main__':")])
JB=[tuple(map(int,t.split(':'))) for t in os.environ['JB'].split(',')]; I_,K_=map(int,os.environ.get('IK','0/1').split('/')); TB=float(os.environ.get('TB','60')); S_=[Ses(0)]; joinall(); s=S_[0]; s.adopt(); NW=1; print('갈라짐',s.base,s.gen,flush=True)
if os.path.exists(TF) and E_('TT'): TT.update(pickle.load(open(TF,'rb'))[0]); print('답',len(TT),flush=True)
for x,z in JB[I_::K_]:
    bx_=pre+[int(t) for t in path(x)]; bz=pre+[int(t) for t in path(z)]; y=int(Y[x]); assert y==int(Y[z]) and R[x]==R[z]; want='W' if R[x] else 'L'; ca,cb=collections.Counter(bx_),collections.Counter(bz); G=tuple([g+N for g in (cb-ca).elements()]+[g+2*N for g in (ca-cb).elements()]); T0=time.time(); PT=1e9; st.clear(); s.id.clear()
    print(x,'<-',z,Sy[y],want,'깊이',len(bx_)-LP,'길잡이가 더 쓴 말',[nm(g) for g in (cb-ca).elements()],'덜 쓴 말',[nm(g) for g in (ca-cb).elements()],'길잡이 답',s.raw(y,bz,2),'그냥 물으면',s.raw(y,bx_,2),flush=True); st.clear()
    for k_ in range(int(E_('RD','1'))):
        r=s.walk(y,bx_,want,G,bx=True,tb=TB,wb=int(E_('WB','2'))); q=s.raw(y,bx_,2); print('   ',f'{time.time()-T0:.0f}초','안 됨' if r is None else f'숙제 {len(r)}','다시 물음',q,dict(st),flush=True)
        if q in 'LW' or r is None: break
    if q==want: f=os.path.abspath(f'lp/{A}.kpnbox{x}'); q=s.say1(f'-71 {f} {s.base} 1 {s.last[2]}\n'); print('  상자 내보내기',f,s.base,s.gen,q,os.path.getsize(f)//1024,'KB',flush=True)
    if r:
        for y2,b2,w2 in sorted(r.values(),key=lambda v:len(v[1]))[:14]: print('      ',Sy[y2],w2,' '.join(nm(h) for h in b2[len(bx_):]),flush=True)
s.w.close(); import shutil; shutil.rmtree(SHM,ignore_errors=True)
