"""lad2.py 이름 일꾼수 첫증명 총초 바탕 막은목록파일 : drv2(뼈대 따라가기)로 막은 단어를 무리로 되살린다. 되면 무리를 두 배, 안 되면 반으로. 순서는 새로 드러나는 판이 작은 것부터(글자별)
환경 ROOT0=뿌리 글자, BLK0=바탕에서 이미 쓴 단어, SEED0=씨앗, STEP=한 계단 한도(초)"""
import sys,os,subprocess,time,json,collections; sys.path[:0]=['.','lp','cross']
from minb import minboard,EX,acc
nm,N,cur,T,base,fn=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),sys.argv[5],sys.argv[6]; ev=os.environ.get
left=open(fn).read().strip().split(','); used=ev('BLK0').split(','); seed=dict(x.split('=') for x in ev('SEED0','').split(',') if x); root=ev('ROOT0'); step=float(ev('STEP','90')); t0=time.time(); P=lambda *a: print(f'{time.time()-t0:6.0f}',*a,flush=True)
def size(b): A,_,_,lv=minboard(root,set(used)|set(b),seed); return len(lv)
def order(left):
    """글자(끝 글자)마다 되살렸을 때 늘어나는 단어 수"""
    g=collections.defaultdict(list); [g[w[-1]].append(w) for w in left]; b0=size(left); L=set(left)
    r=[(size(L-set(ws))-b0,-len(ws),z) for z,ws in g.items()]; r.sort(); return [(z,g[z],d) for d,_,z in r]
k=int(ev('K','1')); i=int(ev('I0','0')); skip={}
while left and time.time()-t0<T:
    od=[x for x in order(left)]; od.sort(key=lambda x:skip.get(x[0],0)); gr=od[:k]; W=[w for _,ws,_ in gr for w in ws]; out=f'{nm}_{i+1}'; t=time.time()
    e=dict(os.environ,WORD=','.join(W)); subprocess.run(['python3',ev('DRV','lp/drv2.py'),nm+'r',N,cur,str(step),out,base],env=e,stdout=open(f'lp/{nm}r.log','w'),stderr=subprocess.STDOUT)
    L=[l for l in open(f'lp/{nm}r.log',errors='ignore')]; ok=any('ALL PROVED' in l for l in L); s=[l for l in L if ' 상자 ' in l and '막은' in l]
    P('됨' if ok else '안됨','무리',k,'단어',len(W),''.join(z for z,_,_ in gr),f'{time.time()-t:.0f}초','남은 단어',len(left)-(len(W) if ok else 0),(s[-1].split('막은')[0].strip() if s else ''),'판',size(set(left)-set(W)) if ok else '')
    if ok: cur=out; i+=1; left=[w for w in left if w not in set(W)]; k=min(k*2,16); open(f'lp/{nm}.left','w').write(','.join(left)); open(f'lp/{nm}.cur','w').write(cur)
    else:
        if k==1: skip[gr[0][0]]=skip.get(gr[0][0],0)+1; 
        k=max(1,k//2)
        if k==1 and skip and min(skip.get(z,0) for z,_,_ in od)>=1: step*=2; P('한도를 늘림',step); skip={}
P('끝',cur,len(left))
