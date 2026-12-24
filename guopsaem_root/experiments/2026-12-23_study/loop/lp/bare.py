"""bare.py 초 [빼는단어,..] : 표준입력 '글자 쓴단어,..' 를 묶음 없이 풀이기 하나로 푼다. 사전은 pb6에서 막은 단어(팡청현은 살림)와 빼는 단어를 아예 없앤 것. 답과 상자(조건)를 보여 준다"""
import sys,pickle,subprocess,os,time
sec=float(sys.argv[1]); drop=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
Z=pickle.load(open('lp/pb6.av.pkl','rb')); SL,G,gi,src=Z['SL'],Z['g'],Z['gi'],Z['src']; ix={x:i for i,x in enumerate(SL)}; av=list(Z['av'])
for w in drop: av[gi[w]]-=1
assert min(av)>=0
p=subprocess.Popen(['nice','-n','19','./lp/coreP6n',str(sec),os.environ.get('TT','4'),'3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
p.stdin.write(f'{len(SL)} {len(G)}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {ix[G[g][0][-1]]} {len(G[g])} {av[g]}\n" for g in range(len(G))))
for l in sys.stdin:
    a=l.split()
    if not a: continue
    u=[gi[w] for w in a[1].split(',')] if len(a)>1 else []; t=time.time(); p.stdin.write(f"{ix[a[0]]} {len(u)} {' '.join(map(str,u))}\n"); p.stdin.flush(); r=p.stdout.readline().split(); c=[]
    if ':' in r:
        for z in r[r.index(':')+1:]:
            g,lo,hi=map(int,z.split(',')); c.append(' '.join(G[g][:3])+(f'≥{lo}' if lo else '')+(f'≤{hi}' if hi<len(G[g]) else ''))
    print(l.strip().replace(',',' ')[:150],':',r[0] if r else 'X',f'{time.time()-t:.1f}초 조건 {len(c)}',' / '.join(c)[:600],flush=True)
p.stdin.close(); p.kill()
