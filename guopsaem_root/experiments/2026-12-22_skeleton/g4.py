from cmp import *
def one4(a):
    k,s,secs,extra=a; W=grow.sub(k); m=ModelV3('\n'.join(W).encode(),len(W)); v,c,_=m.position({'initial_syllable':s,'history':[]}); c,st=m.normalize(v,c)
    if st!=-1: return k,len(W),s,'LW'[st]
    return k,len(W),s,extra,subprocess.run(['./t5',str(secs),'3000000']+extra,input=text(m,v,c),capture_output=True,text=True).stdout.strip()[:300]
if __name__=='__main__':
    secs=int(sys.argv[1]); ks=[int(x) for x in sys.argv[2].split(',')]; ex=[e.split('/') for e in sys.argv[4].split(',')] if len(sys.argv)>4 else [[]]
    with mp.Pool(2) as p:
        for r in p.imap(one4,[(k,s,secs,e) for k in ks for s in sys.argv[3] for e in ex]): print(*r,flush=True)
