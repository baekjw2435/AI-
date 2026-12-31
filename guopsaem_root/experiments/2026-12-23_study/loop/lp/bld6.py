"""bld6.py : 겨루기 숙제 만들기. 안 풀린 길목마다 아무 기억 없이 짧게 펼쳐, 깊이 2~3 에 남은 숙제를 고르게 뽑아 lp/bench6.pkl 에 적는다. 환경 XS(길목들) EA(길목마다 초) PK(길목마다 개수)"""
import os; s0=open('lp/kpn10.py').read(); exec(s0[:s0.rindex("if __name__=='__main__':")])
XS=[int(t) for t in os.environ['XS'].split(',')]; EA=float(os.environ.get('EA','15')); PK=int(os.environ.get('PK','3')); S_=[Ses(0)]; joinall(); S_[0].adopt(); NW=1; SH=-9; B0=1e6; out=[]; random.seed(5)
for x in XS:
    TT.clear(); PLAN.clear(); KC.clear(); ND.clear(); S_[0].id.clear(); done[0]=0; PT=EA; T0=time.time(); b=pre+[int(t) for t in path(x)]; root=nd(int(Y[x]),b,'W' if R[x] else 'L',0,None,'',[]); th=threading.Thread(target=work,args=(0,)); th.start(); th.join()
    c=[n for n in ND.values() if n.dep in (2,3) and n.v is None]; random.shuffle(c); print(x,len(ND),[sum(n.dep==d for n in ND.values()) for d in range(5)],[(n.dep,n.nm,n.want) for n in c[:PK]],f'{time.time()-T0:.0f}초',flush=True); out+=[(n.y,n.b,n.want,f'{x}:{n.dep}') for n in c[:PK]]
random.shuffle(out); pickle.dump(out,open('lp/bench6.pkl','wb')); print(len(out)); import shutil; shutil.rmtree(SHM,ignore_errors=True)
