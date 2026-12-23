"""예측 E(viol.py)와 정답이 갈리는 자리를 따라 내려가 E가 스스로 어긋나는 첫 자리를 찾는다"""
import sys,time; sys.path[:0]=['lp','cross']; from viol import *; sys.path.insert(0,'.'); from hub6 import Climb
U0=NM+G+['꾼둑꾼둑']; C=Climb('./core','LIVE 300000;NOISE 3',tt=10); C.vb=0
def T(us,y):
    for t in (.5,3,10):
        C.L.sett(t); r=C.L.ask2(sorted(us),y)
        if r!='?': return r
    return None
def E(us,y): b=Bd(us); r,bad,h=b.solve(); return r,bad,b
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
