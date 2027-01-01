"""stre.py 이름 바탕 _ 개수 : 길목 모두와 못 푼 자리 표본을 steal2/real 로 본다"""
import sys,random,subprocess as sp,pickle; P0_=sp.Popen; exec(open('lp/liv.py').read().split("eng.subprocess.Popen=lambda")[0]); sp.Popen=P0_; import time
with open('steal2/board.txt','w') as f: f.write(f'{N} {len(S)}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {to[g]} {cap[g]}\n" for g in range(N)))
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; rr=random.Random(5); X=[int(x) for x in np.nonzero((V<0)&(L>0))[0]]; B=[x for x in X if x<n0]; M=int(sys.argv[4]); sets={'길목':C,'바탕':rr.sample(B,min(M,len(B))),'새 자리':rr.sample([x for x in X if x>=n0],M)}; t0=time.time()
for k,Z in sets.items():
    inp=''.join(f"{x} {int(Y[x])} {len(pre)+len(p)} {' '.join(map(str,pre+p))}\n" for x in Z for p in [[int(t) for t in path(x)]])
    try: o_=sp.run(['./steal2/real','steal2/board.txt','1'],input=inp,capture_output=True,text=True,timeout=45).stdout
    except sp.TimeoutExpired as z: o_=(z.stdout or b'').decode()
    R_=[l.split() for l in o_.splitlines() if len(l.split())==7]; c=collections.Counter((int(a[1]),int(a[2])) for a in R_); dec=[int(a[0]) for a in R_ if a[2]!='0']; bad=[x for x,a in ((int(a[0]),a) for a in R_) if a[2]!='0' and (a[2]=='1')!=bool(R[x])]
    print(k,len(Z),'본 것',len(R_),'(고정점만, 훔치기까지)',dict(c),'정해진 것',len(dec),'목표와 반대',len(bad),'평균 초',round(sum(float(a[6]) for a in R_)/max(1,len(R_)),4),'훔친 글자 평균',round(sum(int(a[3]) for a in R_)/max(1,len(R_)),2),collections.Counter((S[int(Y[x])],int(R[x])) for x in dec).most_common(8),dec[:8],flush=True)
