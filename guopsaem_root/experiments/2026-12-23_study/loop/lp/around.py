"""around.py 이름 바탕 글자.. : 그 글자로 끝나고 시작하는 단어와, 못 푼 자리들에서 그 단어가 아직 남아 있는 비율"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); cap=[len(g) for g in e.g]
pre=collections.Counter([e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]])
for q in sys.argv[3:]:
    y=e.ix[q[0]]; rr=int(q[1]=='W'); Z=[x for x in range(n0) if (Y[x]==y and R[x]==rr or os.environ.get("AT") and Y[x]==e.ix[os.environ["AT"][0]] and R[x]==int(os.environ["AT"][1]=="W")) and L[x] and V[x]<0]; U=[pre+collections.Counter(path(x)) for x in Z]
    f=lambda g: f'{e.g[g][0]}{"x"+str(cap[g]) if cap[g]>1 else ""}({sum(u[g]<cap[g] for u in U)/max(1,len(U)):.0%})'
    out=[g for g,ws in enumerate(e.g) if q[0] in eng.acc[ws[0]] and pre[g]<cap[g]]; inn=[g for g,ws in enumerate(e.g) if ws[0][-1]==q[0] and pre[g]<cap[g]]
    print(q,'못 푼',len(Z),'\n  나가는 말:',' '.join(map(f,out)),'\n  들어오는 말:',' '.join(map(f,inn)))
