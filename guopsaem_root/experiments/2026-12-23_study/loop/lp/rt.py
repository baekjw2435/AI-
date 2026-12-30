"""rt.py 이름 바탕 : 증명수 나무의 뿌리(어려운 바탕 자리)를 글자별로 세고, 나무 크기와 남은 잎이 어떤 글자인지 본다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(sys.argv[1],sys.argv[2]); d=np.load(f'lp/{sys.argv[1]}.hs.npz'); ow=set(d['ow'].tolist()); sx=set(d['sx'].tolist()); rt=[x for x in sx if x<n0 and V[x]<0 and L[x]]
name=lambda x:e.S[Y[x]]+('+' if R[x] else '-')
print('나눈 뿌리',len(rt),collections.Counter(name(x) for x in rt).most_common(22)); lf=collections.Counter(); sz=[]; dp=collections.Counter(); l1=collections.Counter()
for r in rt:
    st=[(r,0)]; k=0; seen={r}; ls=set()
    while st:
        x,dd=st.pop(); k+=1
        if x not in sx or x!=r and x<n0: ls.add(name(x)); dp[dd]+=1; continue
        for z in KN[KS[x]:KS[x]+KL[x]]:
            z=int(z)
            if V[z]<0 and z not in seen: seen.add(z); st.append((z,dd+1))
    sz.append((k,r)); lf.update(ls)
    for z in KN[KS[r]:KS[r]+KL[r]]:
        if V[z]<0 and not R[r]: l1[name(r)+'>'+e.g[0][0][:0]+name(int(z))]+=1
sz.sort(); print('나무 크기(안 풀린 자리) 10 50 90 최대',[sz[int(len(sz)*q)][0] for q in (.1,.5,.9)],sz[-1][0],'잎 깊이',sorted(dp.items())[:14]); print('잎 글자(나무 수)',lf.most_common(24)); print('상대 차례 뿌리에서 남은 답',l1.most_common(16))
for k,r in sz[-3:]+sz[len(sz)//2:len(sz)//2+3]: print(k,name(r),' '.join(e.g[g][0] for g in path(r))[-140:])
