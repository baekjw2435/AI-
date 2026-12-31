"""bn6.py (bn5 + 같은 판에서 갈라지기 joinall) : 풀이기 설정 겨루기. 같은 숙제들을 하나씩 처음부터 풀게 하고 몇 개를 몇 초에 푸는지 잰다. 환경 SRC(풀이기) PER(숙제마다 초) BF(숙제 파일) 와 풀이기의 환경"""
import os; SRC_=os.environ.get('SRC','lp/kpn6.py'); s0=open(SRC_).read(); exec(s0[:s0.rindex("if __name__=='__main__':")]); PER=float(os.environ.get('PER','50')); BL=pickle.load(open(os.environ.get('BF','lp/bench5.pkl'),'rb')); import io,contextlib
KEEP=os.environ.get('KEEP'); I_,K_=map(int,os.environ.get('IK','0/1').split('/')); BL=BL[I_::K_]; BF_=os.environ.get('OUT')
if KEEP: TT0,PL0=pickle.load(open(KEEP,'rb')); TT.update(TT0); PLAN.update(PL0)
S_=[Ses(0)]; joinall(); S_[0].adopt(); NW=1; SH=-9; n_=0; TA=time.time()
for j,(y,b,want,tag) in enumerate(BL):
    if not KEEP: TT.clear(); PLAN.clear(); KC.clear()
    ND.clear(); st.clear(); tm_.clear(); S_[0].id.clear(); S_[0].got.clear(); live.clear(); done[0]=0; PT=PER; T0=time.time(); root=nd(y,list(b),want,0,None,'',[]); th=threading.Thread(target=work,args=(0,)); th.start(); th.join(); t=time.time()-T0
    v={1:'풂',0:'반대',None:'못 풂'}[root.v]; n_+=root.v is not None; print(j,tag,Sy[y],want,'쓴 말',len(b)-LP,v,f'{t:.0f}초 값 {root.c:.1f} 마디 {len(ND)} 깊은 {max(n.dep for n in ND.values())} 풀린 {st["풀린 마디"]} 걷기 {tm_["걷기 됨"]+tm_["걷기 헛됨"]:.0f}초/{st["열쇠로 펼침"]}번 숙제 {st["숙제 수"]}',flush=True)
    if BF_: pickle.dump(({k:v for k,v in TT.items() if not KEEP or k not in TT0},{k:v for k,v in PLAN.items() if not KEEP or k not in PL0}),open(BF_+'.t','wb'),4); os.replace(BF_+'.t',BF_)
print('모두',n_,'/',len(BL),f'{time.time()-TA:.0f}초'); import shutil; shutil.rmtree(SHM,ignore_errors=True)
