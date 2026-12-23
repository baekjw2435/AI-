import sys,subprocess; sys.path[:0]=['lp','cross']; from naive import *; from lem import wr
D=sys.argv[1]; S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}
for nm,u,T in (('k형',NM+G+['꾼둑꾼둑'],S0('lp/nk.q')),('a형',NM+G,S0('lp/na_1.q'))):
    wr('lp/ab.in',u,Sy); o=subprocess.run(['timeout','40','lp/ab',D,],stdin=open('lp/ab.in'),capture_output=True,text=True).stdout.strip().split('\n'); prev=None
    for l in o:
        d,x,n,t=l.split(); r={x[i]:x[i+1] for i in range(0,len(x),2)}; c=collections.Counter('?' if r[y]=='?' else '맞음' if r[y]==T[y] else '틀림' for y in T); print(nm,'깊이',d,dict(c),'틀린',[y+T[y] for y in T if r[y] not in ('?',T[y])],'| 전체 승',sum(v=='W' for v in r.values()),'패',sum(v=='L' for v in r.values()),'?',''.join(y for y in r if r[y]=='?'),'| 앞 깊이와 달라진 글자',[y+prev[y]+r[y] for y in r if prev and prev[y]!=r[y]][:40],'국면',n,t,'초'); prev=r
