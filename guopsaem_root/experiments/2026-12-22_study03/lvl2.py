import sys; from slack import *; from dead2 import reduce; from multiprocessing import Pool
D=open('reduced2.txt').read().split(); pl=lambda s,h=():[w for w in D if w[0] in (s,conv(s)) and w not in h]
def job(h):
    W=[w for w in D if w not in h]; s=h[-1][-1]; v,W2,_=reduce(W,s)
    if v!='?': return h,v,0,None,None
    nm,R,f,U,bd=slack(W2,s,4,1); return h,nm,(sum(U.values()) if U else None),U,(bd and round(bd/1000,1))
if __name__=='__main__':
    J=[(x,r) for x in pl('면') if x not in('면플란넬','면후란넬','면절정쟁') for r in pl(x[-1],(x,))]; print(len(J))
    with Pool(3) as p: R=[]
    p=Pool(3)
    for r in p.imap_unordered(job,J): R.append(r); print(".",end="",flush=True)
    by={}
    for r in R: by.setdefault(r[0][0],[]).append(r)
    for x,L in by.items():
        L.sort(key=lambda r:(r[2] is None,r[2])); print(x,'|',' ; '.join(f"{r[0][1]}={r[2]}{'('+r[1]+')' if r[1] in 'WL' else ''}[{''.join(k*v for k,v in (r[3] or {}).items())}]" for r in L[:7]))
