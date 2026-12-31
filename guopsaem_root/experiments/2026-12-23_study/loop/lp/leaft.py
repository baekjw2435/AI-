"""leaft.py 이름 바탕 잎파일 초들 : kpn 이 남긴 못 푼 숙제들을 뽑아 짧은 물음부터 긴 물음까지 물어, 쓴 말 수(깊이)와 한도마다 풀린 비율을 잰다. 환경 SD PT I/K(나눠 돌리기)"""
import sys,pickle; A,BN,LF,TS=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); PT=float(os.environ.get('PT','42')); I,K=map(int,os.environ.get('IK','0/1').split('/')); TS=[float(t) for t in TS.split(',')]; T0=time.time()
L_=pickle.load(open(LF,'rb')); rn=np.random.default_rng(int(os.environ.get('SD','1'))); L_=[L_[i] for i in rn.permutation(len(L_))][I::K]
for y,b,want,dep,nmz in L_:
    if time.time()-T0>PT: break
    o_=[]
    for t in TS:
        for md in (1,0) if t>=1 else (1,):
            q,s=ask(y,b,t,md); o_.append(f"{'가까운' if md else '증명수'}{t:g}:{q}{s:.1f}")
            if q in 'LW': break
        if q in 'LW': break
    print('잎',Sy[y],want,'되풀이',dep,'쓴 말',len(b)-len(pre),'맞음' if q==want else '반대' if q in 'LW' else '모름',' '.join(o_),'|',nmz[-60:],flush=True)
w.close()
