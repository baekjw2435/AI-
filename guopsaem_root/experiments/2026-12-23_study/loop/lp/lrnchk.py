"""lrnchk.py 이름 바탕 답파일 초 : kpn 이 논리로 푼 마디들을 아래(먼저 푼 것)부터 차례로 계산기에 다시 물어 진짜 상자로 확인한다. 확인된 것, 반대인 것, 모르는 것을 센다"""
import sys,pickle; A,BN,LF,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,'1',LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','44')); T0=time.time()
TT=pickle.load(open(LF,'rb')); L_=pickle.load(open(LF+'.l','rb')); c=collections.Counter(); bad=[]
for i,(y,b) in enumerate(L_):
    if time.time()-T0>PT: print('시간',i,'/',len(L_)); break
    v=TT.get((y,tuple(sorted(b)))); q,t=ask(y,b,LM,1); k='확인' if q==v else '반대!!' if q in 'LW' else '모름'; c[k]+=1
    if k!='확인': bad.append((i,Sy[y],v,q,len(b)-len(pre)))
print(dict(c),'모두',len(L_),'확인 안 된 것',bad[:30]); w.close()
