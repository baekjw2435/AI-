"""calboot.py 이름 : 저장된 나눔나무에서 0.06초 물음에 실패한 갈래를 뽑아 이름.cal 에 못 푼 줄로 더한다(처음 한 번)"""
import sys; import numpy as np
A=sys.argv[1]; d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); base=len(d['tr'])-len(d['xy']); k=d['hfk']; v=d['hfv']; m=(k>=base)&(v[:,3]<0.03); k=k[m]; v=v[m]; s=set(d['xs'].tolist()); t=d['xtr'][k-base]; f=np.array([int(x) not in s for x in k])&(t>=0.059); i=np.nonzero(f)[0]; i=np.random.default_rng(1).permutation(i)[:9000]
open(f'lp/{A}.cal','a').write(''.join(' '.join(f'{z:.4g}' for z in (d['xr'][k[j]-base],*v[j],-1,d['xy'][k[j]-base],t[j]))+'\n' for j in i)); print(len(i))
