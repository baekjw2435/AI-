"""value of 면 when A (and B) may use only the first words S.  solver, not a certificate."""
import sys; ks=int(sys.argv[1]); secs=sys.argv[2]; PB=sys.argv[3]; only=sys.argv[4].split(',') if len(sys.argv)>4 else None; sys.argv=['x']
import itertools, json, time; from multiprocessing import Pool; from dead2 import reduce; from cmp import *
F=open('dict.txt').read().split(); FW='면겅 면긍 면대칭 면벚 면사포구름 면억 면역첩 면쟁 면접시험 면착 면혜 면회객'.split(); ALL={w for w in F if w[0]=='면'}
def run(S):
    W=[w for w in F if w not in ALL or w in S]; v,W,_=reduce(W,'면')
    if v!='?': return S,v,len(W),''
    m=ModelV3('\n'.join(W).encode(),len(W)); s,c,_=m.position({'initial_syllable':'면','history':[]}); c,st=m.normalize(s,c)
    o='LW'[st] if st!=-1 else subprocess.run(['./t10',secs,'6000000','16','80','/dev/null',PB],input=text(m,s,c),capture_output=True,text=True).stdout.strip().split(' | ')[0]
    return S,o[0],len(W),o[1:90]
if __name__=='__main__':
    t=time.time(); res={}
    L=[tuple(only)] if only else list(itertools.combinations(FW,ks))
    with Pool(3) as P:
        for S,v,n,o in P.imap_unordered(run,L): res[','.join(S)]=v; print(v,' '.join(S),n,o,'%.0f'%(time.time()-t),flush=True)
    if not only: json.dump(res,open(f'pairs{ks}_{secs}_{PB}.json','w'),ensure_ascii=False)
