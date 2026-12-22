"""SINK GAME: 면 has no word left, so whoever hands over 면 wins.  sink(y,U): value for the player to move at y with U used (all first words of 면 deleted)."""
import sys, time; from facts2 import conv; from cmp import *; from functools import lru_cache
F=open('dict.txt').read().split(); ALL={w for w in F if w[0]=='면'}; W0=[w for w in F if w not in ALL]; M0=ModelV3('\n'.join(W0).encode(),len(W0)); IX={w:i for i,w in enumerate(W0)}
BY={}
for w in W0: BY.setdefault(w[0],[]).append(w)
def play(s,U=()): return [w for a in {s,conv(s)} for w in BY.get(a,()) if w not in U]
CNT=[0,0]
@lru_cache(None)
def sink(y,U,secs='3'):
    if y=='면': return 'L'
    L=play(y,U)
    if any(w[-1]=='면' for w in L): return 'W'
    if not L: return 'L'
    V=[w for w in W0 if w not in U]; m=ModelV3('\n'.join(V).encode(),len(V)); s,c,_=m.position({'initial_syllable':y,'history':[]}); c,st=m.normalize(s,c); CNT[0]+=1
    if st!=-1: return 'LW'[st]
    CNT[1]+=1; return subprocess.run(['./t10',secs,'3000000','16','80','/dev/null','0'],input=text(m,s,c),capture_output=True,text=True).stdout[:1]
if __name__=='__main__':
    t=time.time(); FW='면겅 면긍 면대칭 면벚 면사포구름 면억 면역첩 면쟁 면접시험 면착 면혜 면회객 면플란넬 면흉 면벨벳'.split()
    U1=frozenset('객꾼 꾼둑 둑슨 슨몽 몽탄면'.split())
    for nm,U in (('처음',frozenset()),('꾼 길을 쓴 뒤',U1)):
        print(nm)
        for x in FW:
            y=x[-1]; r={w:sink(w[-1],U|{w}) for w in play(y,U)}
            print('  ',x,'받는 쪽',sink(y,U),'이기는 응수',[w for w,v in r.items() if v=='L'],'모름',[w for w,v in r.items() if v=='?'],flush=True)
    S={w[-1] for w in W0}; v={y:sink(y,frozenset()) for y in S}; print('면이 막다른 곳일 때 받으면 지는 음절',sum(x=='L' for x in v.values()),''.join(sorted(y for y in S if v[y]=='L')),'모름',''.join(sorted(y for y in S if v[y]=='?')),'이김',sum(x=='W' for x in v.values()),CNT,'%.0fs'%(time.time()-t))
