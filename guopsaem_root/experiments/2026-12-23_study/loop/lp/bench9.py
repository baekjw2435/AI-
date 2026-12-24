"""bench9.py 바탕 막은단어 초 : 여러 자리(두세 수 진행)를 한 풀이기로 차례로 물어 푼 수와 시간을 잰다. 풀이기는 자리마다 새로 띄운다"""
import sys,random,time,subprocess,os
from concurrent.futures import ThreadPoolExecutor
s=open('lp/eng.py').read(); exec(s); base,B,T=sys.argv[1:4]; T=float(T); t=open(f'lp/{base}').read().strip(); hd=t[1:].split(',')[0].split('.'); ded=[w for w in t.split(',')[1:] if w]; ded+=[w for w in acc if w[0]=='면' and w[1:] not in hd] if t[0]=='%' else []
B0=ded+[w for w in B.split(',') if w and w not in ded]; R=random.Random(int(sys.argv[4]) if len(sys.argv)>4 else 1); E0=Eng(B0,os.environ['EXEP'],1); E0.p.kill(); Q=[]
import collections
by=collections.defaultdict(list); [by[x].append(w) for ws in E0.g for w in ws for x in acc[w] if x in E0.ix]
while len(Q)<int(os.environ.get('NQ','24')):
    y='면'; p=[]
    for _ in range(R.choice([6,7,8,9,10])):
        c=[w for w in by[y] if w not in p and w[-1] in E0.ix and w[-1]!=os.environ.get('HOLE')]
        if not c: break
        w=R.choice(c); p.append(w); y=w[-1]
    if p and y!='면': Q.append((y,p))
def run(q):
    e=Eng(B0,os.environ['EXEP'],T); t=time.time(); r=e.ask2(B0+q[1],q[0]); e.p.kill(); return r,time.time()-t,e.nodes
if os.environ.get('SHOW'): print('\n'.join(q[0]+' '+','.join(q[1]) for q in Q[:6])); sys.exit()
with ThreadPoolExecutor(3) as ex: O=list(ex.map(run,Q))
print(os.environ.get('XOPT'),'푼',sum(r!='?' for r,_,_ in O),'/',len(O),'시간',round(sum(t for _,t,_ in O),1),''.join(r for r,_,_ in O),' '.join(f'{t:.1f}' for _,t,_ in O))
