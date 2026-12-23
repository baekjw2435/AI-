"""계획용 짧은 물음(풀이기 하나, 60초 안). 쓰는 법: python3 lp/pl_q.py '바탕 단어' 물음당초 총초 '쓴 단어들' ...  마지막 단어의 끝 글자를 받은 쪽. '쓴 단어들>글자'도 됨. '쓴단어들/*' = 받은 쪽의 모든 수를 하나씩"""
import sys,time,os; sys.path[:0]=['.','lp','cross']; from naive import W,acc; from eng import Eng,static
from hub6 import FW
def words(s): return [w for w in s.split() if w!='-']
base=words(sys.argv[1]); t=float(sys.argv[2]); TT=float(sys.argv[3]); live=os.environ.get('LIVE','250000')
def mk(b):
    global E
    if E: E.p.kill(); E.p.wait()
    E=Eng(b,os.environ.get('EXEP','./lp/coreP2'),tt=10,opts=f'LIVE {live};NOISE 3;SEED 1',env=dict(PARNAME='plq%d'%os.getpid(),PARID='0',PARN='1',XMIN='8'))
E=None; mk(base); Esup0=set(E.sup.values()); T0=time.time()
import collections; grp=lambda w:(tuple(acc[w]),w[-1])
def chain(l):
    y=None
    for w in l:
        if y and y not in acc[w]: return False
        y=w[-1]
    return True
try:
    for q in sys.argv[4:]:
        if '>' in q: a,y=q.split('>'); L=[(words(a),y)]
        elif q.endswith('/*'):
            a=words(q[:-2]); y=a[-1][-1]; us=set(a)|set(base); L=[]; seen=set()
            for w in W:
                if y in acc[w] and w not in us and grp(w) not in seen: seen.add(grp(w)); L.append((a+[w],w[-1]))
        else: a=words(q); L=[(a,a[-1][-1])]
        out=[]
        for u,y in L:
            left=TT-(time.time()-T0)
            if left<0.2: out.append(u[-1]+':시간'); continue
            v=static(set(base)|set(u))[0].get(y)
            if v: out.append(f'{u[-1] if u else ""}→{y}:{v}(닫힘)'); continue
            
            if any(w in E.sup.values() for w in u if w not in E.b and w not in E.gi) or not set(E.b)<=set(base)|set(u): mk(list(dict.fromkeys(base+(u if any(w in Esup0 for w in u) else []))))
            E.sett(min(t,left)); r=E.ask2(u,y); out.append(f'{u[-1] if u else ""}→{y}:{r}({E.sec:.1f}s)')
        print(q,'|',' '.join(out),flush=True)
finally:
    E.p.kill(); E.p.wait()
    try: os.remove('/dev/shm/plq%d.0'%os.getpid())
    except OSError: pass
