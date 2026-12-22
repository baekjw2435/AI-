"""늠쩍이 이미 쓰인 제한판 {면벚, 면사포구름}: 네 자리와 처음(면)을 한 과정에서 풀고 증명서를 남긴다. python3 all4.py 총초 '미리 쓴 단어'"""
import sys; A=sys.argv[:]; sys.argv=['kk4.py','P2','','',A[1]]
import kk4; from kk4 import *
E0=A[2].split(); C='급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균'.split(); J=[('P2',C),('P4',C),('P1',[]),('P3',[])]; res={}
for k,h in J:
    u,s=P[k]; tgt=h[-1][-1] if h else s; U=REM+E0+u+h; say('=====',k,' '.join(h),tgt); r,_=stage(U,tgt,set(),pre=8,need=True); say(k,' '.join(h),tgt,'→',r)
    if r!='?': solved(U,tgt,r); kk4.KEEP[(tgt,frozenset(U))]=L.id()
    for i in range(len(h)-1,-1,-1):
        V=REM+E0+u+h[:i]; y=h[i-1][-1] if i else s; L.sett(10); a=L.ask2(V,y); say('  거슬러',' '.join(h[:i]) or k,y,a)
        if a!='?': solved(V,y,a); kk4.KEEP[(y,frozenset(V))]=L.id()
    res[k]=L.ask2(REM+E0+u,s); p=f'./cert_all4_{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); say('증명서 통과',p,cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),res)
L.sett(20); r=L.ask2(REM+E0,'면'); say('처음 면',r)
if r!='?':
    solved(REM+E0,'면',r); L.dumpall(p,[q[0] for q in LOG]); say('증명서 통과',p,cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG))
for q in LOG: print(q[1],'LW'[q[3]],[w for w in q[2] if w not in REM])
