"""evx.py 이름 바탕 : 풀린 자리 기록(.ev)에 자리의 글자, 쓴 단어, 재 둔 값을 붙여 lp/이름.evx.npz 로"""
import sys,os,resource; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); E=np.fromfile(f'lp/{A}.ev2',np.int32).reshape(-1,8); ok=(E[:,4]>=0)&(E[:,0]<len(Y)); E=E[ok]; H=E[:,4:8]/1000.
ptr=[0]; W=[]
for x in E[:,0]: p=path(int(x)); W+=[int(g) for g in p]; ptr.append(len(W))
np.savez(f'lp/{A}.evx.npz',E=E,H=H,Y=Y[E[:,0]],R=R[E[:,0]],ptr=ptr,W=W); print(A,'기록',len(ok),'재 둔 값 있는 것',len(E),'나눈 뒤 풀린 것',int(E[:,2].sum()),'이김 비율',E[:,1].mean().round(3),'평균 길이',np.diff(ptr).mean().round(1),'MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
