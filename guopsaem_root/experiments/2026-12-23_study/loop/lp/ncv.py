"""ncv.py 이름 바탕 : 안 풀린 산 자리 가운데 이미 가진 상자에 덮이는 것(-78)을 센다. 길목과, 바탕의 안 풀린 자리 모두"""
import sys,os,collections,time; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; cs=set(C); B=[int(x) for x in np.nonzero((np.asarray(V)[:n0]<0)&(np.asarray(L)[:n0]>0))[0]]; X=C+[x for x in B if x not in cs]; t0=time.time(); res={}
for i in range(0,len(X),100):
    q=X[i:i+100]; w.write(f"-78 {len(q)} "+' '.join(f"{int(Y[x])} {len(pre)+len(p)} {' '.join(map(str,pre+p))}" for x in q for p in [[int(t) for t in path(x)]])+'\n'); w.flush(); s=r.readline().split()[1]
    for x,c in zip(q,s): res[x]=c
    if i in (300,): print('길목까지',f'{time.time()-t0:.1f}초',flush=True)
    if time.time()-t0>70: print('시간 끝',i); break
c1=[x for x in C if res.get(x,'?') in '01']; c2=[x for x in res if x not in cs and res[x] in '01']
print('길목',len(C),'덮인 것',len(c1),[(x,Sy[int(Y[x])],int(R[x]),res[x]) for x in c1][:20]); print('바탕 안 풀린 것',len(B),'본 것',len(res),'덮인 것',len(c2),collections.Counter((Sy[int(Y[x])],int(R[x]),res[x]) for x in c2).most_common(12),f'{time.time()-t0:.0f}초'); open('lp/ncv.ls','w').write('\n'.join(f'{x} {res[x]}' for x in c1+c2)); w.close()
