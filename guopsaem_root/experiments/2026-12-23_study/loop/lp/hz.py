"""막은 판에서 자리 하나의 답을 하나씩: 셸락 막은 판의 답을 먼저 보고, 살린 판에서 묻는다. hz.py 막은파일 물음초 총초 줄"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM
cut=open(sys.argv[1]).read().strip().split(','); q,T=float(sys.argv[2]),float(sys.argv[3]); P=sys.argv[4].split(','); y=P[-1][-1]; t0=time.time()
e=Eng(list(dict.fromkeys(NM+cut)),'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); mv=[w for w in WW if y in acc[w] and w not in NM+cut+P]; g={}
for w in mv: e.sett(1); g[w]=e.ask2(P+['셸락',w],w[-1])
print(y,'셸락 막은 판에서 이기는 답:',[w for w in mv if g[w]=='L'],'모름',[w for w in mv if g[w]=='?']); un=[w for w in mv if g[w]!='W'] if any(v=='L' for v in g.values()) else mv; t=q; res={}
while un and time.time()-t0<T:
    for w in list(un):
        if time.time()-t0>T: break
        e.sett(min(t,max(.1,T-(time.time()-t0)))); r=e.ask2(P+[w],w[-1])
        if r!='?': res[w]=r; un.remove(w); print('  살린 판:',w,'받는 쪽',r,'%.1f초'%(time.time()-t0),flush=True)
        if r=='L': un=[]; break
    t*=2
print('모름',un); e.p.kill()
