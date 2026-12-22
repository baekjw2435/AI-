import sys; secs=sys.argv[1]; PB=sys.argv[2]; sets=[tuple('면'+x if x in('겅','긍','대칭','벚','억','쟁','착','혜') else {'사':'면사포구름','첩':'면역첩','험':'면접시험','객':'면회객'}[x] for x in a.split(',')) for a in sys.argv[3:]]; sys.argv=['x','2','%s'%secs,PB]
exec(open('pairs.py').read().split("if __name__")[0])
if __name__=='__main__':
    with Pool(3) as P:
        for S,v,n,o in P.imap_unordered(run,sets): print(v,len(S),' '.join(S),n,o,flush=True)
