"""If A may use only the first words S (the others are deleted), is there a complete reservation plan?  -> 'A loses when he restricts himself to S'."""
import sys, time, itertools, json; from multiprocessing import Pool; from c2 import plan, replay; from dead2 import reduce
F=open('dict.txt').read().split(); FW='면긍 면사포구름 면억 면쟁 면접시험 면착 면혜 면회객'.split(); EX={'면절정쟁','면플란넬','면후란넬','면흉','면벨벳'}
def run(a):
    S,secs=a; drop=EX|({'면겅','면대칭','면벚','면역첩'}|set(FW))-set(S); W=[w for w in F if w not in drop]; v,W,_=reduce(W,'면')
    if v!='?': return S,v,len(W),0
    p=plan(W,'면',0,secs,1)
    if p is None: return S,'표 없음',len(W),0
    if p=='time': return S,'시간',len(W),0
    try: g,n=replay(W,'면',p[0],p[1],20000); return S,'표' if not g else '오류',len(W),len(p[0])
    except AssertionError: return S,'표(재생 큼)',len(W),len(p[0])
if __name__=='__main__':
    k=int(sys.argv[1]); secs=float(sys.argv[2]); t=time.time(); res={}
    with Pool(3) as P:
        for S,v,n,r in P.imap_unordered(run,[(S,secs) for S in itertools.combinations(FW,k)]): res[','.join(S)]=v; print(S,v,n,r,'%.0f'%(time.time()-t),flush=True)
    json.dump(res,open(f'keep{k}.json','w'),ensure_ascii=False)
