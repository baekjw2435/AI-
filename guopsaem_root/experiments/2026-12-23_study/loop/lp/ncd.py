"""ncd.py 이름 바탕 : 안 풀린 길목마다, 바라는 답의 상자 가운데 조건이 가장 덜 어긋난 것까지의 거리(-79). 쓴 말의 차이로 잰 거리(ndist)와 견준다"""
import sys,os,pickle,collections,time; sys.argv=['amp3.py',sys.argv[1],sys.argv[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
import random; w.write(f"-20 RVG {e.gi['뉘우춤']}\n-20 HNW 40\n"); w.flush(); C=[l.split() for l in open(f'lp/{A}.crits')]; random.Random(3).shuffle(C); o_=pickle.load(open('lp/ndist.pkl','rb')); D=lambda x:min([len(v[2])+1.25*len(v[3]) for v in o_.get(x,[]) if v[0]] or [99]); t0=time.time(); out={}
for c in C:
    x=int(c[0]); b=pre+[int(t) for t in path(x)]; w.write(f"-79 {int(Y[x])} {len(b)} {' '.join(map(str,b))}\n"); w.flush(); q=r.readline().split(); i=q.index('H1' if R[x] else 'H0'); out[x]=(Sy[int(Y[x])],int(R[x]),float(q[i+1]),float(q[i+2]),D(x),int(q[i+5]))
    if time.time()-t0>55: print('시간 끝',len(out)); break
pickle.dump(out,open('lp/ncd.pkl','wb')); w.close(); print(len(out),f'{time.time()-t0:.0f}초')
by=collections.defaultdict(list); [by[v[0]].append((v[2],v[3],v[4],x,v[5])) for x,v in out.items()]
for k,v in sorted(by.items(),key=lambda z:-len(z[1])): v.sort(); print(k,len(v),'조건 거리',sorted(collections.Counter(round(a[0]) for a in v).items()),v[:4])
