import sys; secs=sys.argv[1]; k=int(sys.argv[2]); pool_=sys.argv[3].split(','); part=sys.argv[4] if len(sys.argv)>4 else ''; sys.argv=['x','2',secs,'0']
exec(open('pairs.py').read().split("if __name__")[0])
NM={'사':'면사포구름','첩':'면역첩','험':'면접시험','객':'면회객'}; nm=lambda x: NM.get(x,'면'+x)
if __name__=='__main__':
    out={}
    with Pool(3) as P:
        for S,v,n,o in P.imap_unordered(run,[tuple(map(nm,c)) for c in itertools.combinations(pool_,k) if all(p in c for p in part)]): out.setdefault(v,[]).append((''.join({v:k for k,v in NM.items()}.get(x,x[1:]) for x in S),o.split('expanded=')[-1].split()[0] if o else ''))
    for v,L in out.items(): print(v,len(L),' '.join(f'{a}({b})' for a,b in sorted(L)))
