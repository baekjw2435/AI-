import sys,json,re
sys.path[:0]=['.','lp','cross']; import base,eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); B,root,par=base.load('lp/gcb16.ck'); J=json.load(open('lp/gcx20.lj'))
star={}
for l in open('lp/gcx20.llog'):
    q=l.split()
    if len(q)>2 and q[1]=='★': star[q[2]]=(q[3],l.split('|')[-1])
full={}
import pickle; S=pickle.load(open('lp/gcx20.state','rb')); OK=S['ok']; r=[x for x in S['live'] if x not in OK and all(z in OK for g,z in B[x][2]) and S['tr'].get(x,0)>=2]
up=lambda x:frozenset(base.path(par,x)); W=lambda s:' '.join(e.g[g][0] for g in s)
cand=[z for z in OK if z in par or z==root]
import collections; by=collections.defaultdict(list)
for z in OK: by[(B[z][0],B[z][1])].append((up(z),z))
for x in sorted(r,key=lambda x:(e.S[B[x][0]],-len(up(x)))):
    u=up(x); d=sorted((len(u^v),len(v),z) for v,z in by[(B[x][0],B[x][1])] if v!=u)[:1]
    print(x,('우리' if B[x][1] else '상대')+'@'+e.S[B[x][0]],J['part'].get(str(x)),'같은 글자 풀린 자리',len(by[(B[x][0],B[x][1])]),'가장 가까운 차이',d and (d[0][0],'x만:',W(u-up(d[0][2])),'z만:',W(up(d[0][2])-u)))
