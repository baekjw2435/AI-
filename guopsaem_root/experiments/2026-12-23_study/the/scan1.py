"""scan1.py 'X' 'D' 초 총초 '후보단어들' : 한 단어 더 쓰면 풀리는가"""
from sup import *
X,D,t1,tot,C=sys.argv[1],sys.argv[2].split(),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5].split(); T=time.time(); A=X.split(','); o=[]
for w in C:
    if w in D: continue
    L.sett(0.5)
    if time.time()-T>tot: print('시간 끝'); break
    for j in range(1,len(A)):
        s=[sh(Y)+L.ask2(U(sh(Y),D+[w]),'면') for Y in map(nm,A)]
    L.sett(t1); r=L.ask2(U(X,D+[w]),'면'); print(f'+{w}: {r} {L.sec:.1f}s ({" ".join(s)})',flush=True)
