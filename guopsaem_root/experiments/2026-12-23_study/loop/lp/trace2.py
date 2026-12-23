"""예측 E(viol.py)와 정답이 갈리는 자리를 따라 내려가 E가 스스로 어긋나는 첫 자리를 찾는다"""
import sys,time; sys.path[:0]=['lp','cross']; from viol import *; sys.path.insert(0,'.'); from hub6 import Climb
U0=NM+G+['꾼둑꾼둑']; C=Climb('./core','LIVE 300000;NOISE 3',tt=10); C.vb=0
def T(us,y):
    for t in (.5,3,10):
        C.L.sett(t); r=C.L.ask2(sorted(us),y)
        if r!='?': return r
    return None
import subprocess
AL=[w for w in W if w not in set(U0)]; AI={w:i for i,w in enumerate(AL)}; IX={s:i for i,s in enumerate(Sy)}
class EV:
    def __init__(s,md='1'):
        s.p=subprocess.Popen(['lp/evq',md],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); s.p.stdin.write(f'{len(Sy)} {len(AL)}\n'+'\n'.join(f"{len(x)} {' '.join(str(IX[y]) for y in x)} {IX[w[-1]]}" for w in AL for x in [[y for y in Sy if y in acc[w]]])+'\n'); s.p.stdin.flush()
    def __call__(s,us):
        u=[AI[w] for w in us if w in AI]; s.p.stdin.write(f"{len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); l=s.p.stdout.readline().strip(); return {y:(None if c=='?' else c) for y,c in zip(Sy,l)}
EVV=EV(); EX0={y:[w for w in AL if y in acc[w]] for y in Sy}
class _B: pass
def E(us,y): b=_B(); b.ex={y:[w for w in EX0[y] if w not in us]}; b.live={y} if sum(w[-1]==y for w in b.ex[y])%2 else set(); return EVV(us),set(),b
if __name__=='__main__':
  for y0 in sys.argv[1:]:
      us=set(U0); y=y0; path=[]; print('==',y0)
      for step in range(25):
          r,bad,b=E(us,y); t=T(us,y); ex=b.ex[y]
          if t is None or r[y] is None: print('  멈춤: 값 모름',y,t,r[y]); break
          if t==r[y]: print('  여기서는 맞음',y,t); break
          ch={}
          for w in ex: ch.setdefault(w[-1],w)
          cv={z:E(us|{w},z)[0][z] for z,w in ch.items()}
          loc='W' if 'L' in cv.values() else 'L' if None not in cv.values() else '?'
          print(f'  {step} {y} 정답 {t} 예측 {r[y]} 산고리 {y in b.live} 다음 자리 예측으로 본 값 {loc} | 예측 L인 다음', [w for z,w in ch.items() if cv[z]=='L'][:6])
          if loc==t: print('   → 여기가 첫 어긋남. 쓴 단어:',' '.join(path)); print('     이 글자의 출구:',' '.join(f'{w}:{r[z]}→{cv[z]}' for z,w in ch.items())[:600]); break
          nx=None
          if t=='W':
              for z,w in ch.items():
                  if T(us|{w},z)=='L': nx=w; break
          else:
              for z,w in ch.items():
                  if cv[z]=='L': nx=w; break
          if nx is None: print('   다음을 못 찾음',cv); break
          us.add(nx); path.append(nx); y=nx[-1]
