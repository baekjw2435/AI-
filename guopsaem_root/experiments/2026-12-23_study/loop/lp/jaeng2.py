"""jaeng2.py 이름 바탕 _ : 우리가 받은 쟁 자리마다 답(자식)별로 지금 값(이김 확인/짐 확인/모름)을 센다. 길목 뉘의 할아버지 쟁은 따로"""
import sys,subprocess as sp; P0_=sp.Popen; exec(open('lp/liv.py').read().split("eng.subprocess.Popen=lambda")[0]); sp.Popen=P0_
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if S[Y[x]]=='뉘']
KS=np.asarray(KS); KL=np.asarray(KL); KN=np.asarray(KN); TR=np.asarray(TR); V=np.asarray(V); L=np.asarray(L); R=np.asarray(R); Y=np.asarray(Y); print(len(V),KS.shape,KL.shape,KN.shape,TR.shape,KN.dtype,TR.dtype)
kids=lambda x:[int(a) for a in KN[int(KS[x]):int(KS[x])+int(KL[x])]]
t=ix['쟁']; J=[int(x) for x in np.nonzero((Y==t)&(R==1)&(KL>0))[0]]; print('우리 쟁 연 자리',len(J),'그 값',collections.Counter(int(V[x]) for x in J),'산',sum(L[x]>0 for x in J))
# 자식 표시가 말인지 확인
x=J[0]; print([(a,S[Y[a]],int(R[a])) for a in kids(x)][:9])
par=collections.defaultdict(list)
for nmz,Z in (('모든 쟁',J),('풀린 쟁',[x for x in J if V[x]>=0]),('못 푼 산 쟁',[x for x in J if V[x]<0 and L[x]>0])):
    k=collections.Counter(); n=collections.Counter(); u=collections.Counter()
    for x in Z:
        ks=kids(x); u[len(ks)]+=1
        for a in ks: q=S[Y[a]]; n[q]+=1; k[(q,int(V[a]))]+=1
    print(nmz,len(Z),'자식 수',sorted(u.items())); print('   ',{q:(n[q],'모름',k[(q,-1)],'값0',k[(q,0)],'값1',k[(q,1)]) for q,_ in n.most_common(14)})


d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); PAR=np.concatenate([o.par,d['xpar']]); k=collections.Counter(); ex=[]
for x in C:
    b=int(PAR[x]); j=int(PAR[b]); ks=kids(j); k[(S[Y[j]],tuple(sorted((S[Y[a]],int(V[a]),round(float(TR[a]),1)) for a in ks)))]+=1; ex.append((x,j,[(S[Y[a]],int(V[a]),round(float(TR[a]),2)) for a in ks]))
c2=collections.Counter(len(e_[2]) for e_ in ex); print('길목 뉘의 쟁: 자식 수',sorted(c2.items())); [print('  ',b,a) for a,b in k.most_common(8)]; print(ex[:3]); pickle=__import__('pickle'); pickle.dump(ex,open('lp/jaeng.pkl','wb'))
