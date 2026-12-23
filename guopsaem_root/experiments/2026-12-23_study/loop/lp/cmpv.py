"""기존 계산기(v5, v6 가장 나은 설정)와 새 풀이기(core)를 같은 국면으로 비교. 한 국면마다 새로 켬, 1스레드, 탐색만. python3 lp/cmpv.py 몫 전체 초"""
import sys,json,subprocess,os,random,time; sys.path[:0]=['.','lp','cross']; from naive import *; from bx import B as BX
part,n,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); C='/tmp/claude-0/s/277957607726/scratchpad/cmp/'; pid=os.getpid()
def graph(words,y):
    b=BX(words,y); return len(b.S),b.ix[y],[(tuple(sorted(k[0])),k[1],len(ws)) for k,ws in b.g]
def load(p):
    a=list(map(int,open(p).read().split())); N,G_,r=a[:3]; i=3; o=[]
    for _ in range(G_): k=a[i]; o.append((tuple(a[i+1:i+1+k]),a[i+1+k],a[i+2+k])); i+=k+3
    return N,r,[x for x in o if x[2]>0]
def v(exe,g,extra):
    N,r0,E_=g; f=f'{C}i{pid}.txt'; open(f,'w').write(f"{N} {len(E_)} {r0}\n"+'\n'.join(f"{len(s)} {' '.join(map(str,s))} {t} {c}" for s,t,c in E_)+'\n')
    r=subprocess.run([C+exe,f,'--seconds',str(T),'--threads','1','--tt-mb','1024']+extra,capture_output=True,text=True)
    try: j=json.loads(r.stdout.strip().split('\n')[-1]); return {'win':'W','loss':'L','lose':'L'}.get(j['result'],'?' if j['result']=='unknown' else j['result']),round(float(j['seconds']),2)
    except Exception as e: return 'ERR '+(r.stderr or r.stdout)[:100],0
def c(g):
    N,r0,E_=g; h=f"{N} {len(E_)}\n"+'\n'.join(f"{len(s)} {' '.join(map(str,s))} {t} {c} {c}" for s,t,c in E_)+'\n'
    r=subprocess.run(['./core',str(T),'16','3000','1'],input=h+'-20 LIVE 300000\n-20 NOISE 3\n'+f"{r0} 0\n",capture_output=True,text=True).stdout; m=r.strip().split('\n')[-1]
    if not m: return 'ERR',0
    w=m.split(); return m[0],float(w[w.index('p')-1][:-1])
Q=[]
d=json.load(open('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_v6_late42/testset.json'))
GD='/home/user/AI-/.work/game1218/'; Q+=[('대국',k,load(next(p for p in (GD+x+'/'+k+'/in.txt' for x in ('late','more')) if os.path.exists(p)))) for k in d]
u=set(NM+G+['꾼둑꾼둑']); _,b,_,_=pred(u,{},loops=False); ys=[s for s in Sy if s not in b]; random.Random(5).shuffle(ys); Q+=[('N판',y,graph([w for w in W if w not in u],y)) for y in ys[:30]]
for k,(st,nm,g) in enumerate(Q):
    if k%n!=part: continue
    print(json.dumps([st,nm,v('v5',g,[]),v('v6',g,['--init','3','--eps','0.5']),c(g)],ensure_ascii=False),flush=True)
