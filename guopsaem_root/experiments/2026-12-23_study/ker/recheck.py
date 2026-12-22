"""증명서를 새 과정에서 다시 확인: python3 recheck.py 파일 '미리 쓴 단어' Pk[,Pk] → 그 자리가 들어 있는 상자를 찾아 cert.check (풀이기 안 씀)"""
import sys; A=sys.argv[:]; sys.argv=['x']; from bx import *; import cert
P={'P1':('면사포구름 늠름 늠균'.split(),'균'),'P2':('면사포구름 늠름 늠급'.split(),'급'),'P3':('면벚 벚꽃잎 잎덧거름 늠름 늠균'.split(),'균'),'P4':('면벚 벚꽃잎 잎덧거름 늠름 늠급'.split(),'급')}
REM=[w for w in F if w[0]=='면' and w not in ('면벚','면사포구름')]; b=B(F,'면'); G=[ws for _,ws in b.g]; _,X=cert.load(A[1]); Q=[]
for k in A[3].split(','):
    u,s=P[k]; used=REM+A[2].split()+u; f=[len(ws) for ws in G]
    for w in used: f[b.gi[w]]-=1
    for i,(y,r,c,_) in X.items():
        if y==b.ix[s] and all(lo<=f[g] and (hi<0 or f[g]<=hi) for g,(lo,hi) in c.items()): Q.append((i,s,used,r)); print(k,s,'미리 쓴',A[2],'→','LW'[r],'상자',i); break
    else: print(k,'상자 없음')
print('확인',cert.check(F,G,b.S,A[1],None,None,None,conv,Q))
