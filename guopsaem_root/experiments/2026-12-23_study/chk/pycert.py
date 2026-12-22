import sys; n=sys.argv[1]; sys.argv=['x']; from bx import *; import cert,time
G=[l.split() for l in open(n+'.grp')]; S=open(n+'.syl').read().split(); t=time.time()
root,X=cert.load(n+'.cert'); ix={s:i for i,s in enumerate(S)}; gi={w:g for g,ws in enumerate(G) for w in ws}; by=collections.defaultdict(list)
for i,(y,r,c,_) in X.items(): by[y,r].append((i,c))
Q=[]
for l in open(n+'.q'):
    a=l.split(); f=[len(ws) for ws in G]
    for w in a[2:]: f[gi[w]]-=1
    r=int(a[1]=='W')
    for i,c in by[ix[a[0]],r]:
        if all(lo<=f[g] and (hi<0 or f[g]<=hi) for g,(lo,hi) in c.items()): Q.append((i,a[0],a[2:],r)); break
    else: print('no box',l[:50])
print(n,'cert.py:',len(Q),*cert.check(F,G,S,n+'.cert',None,None,None,conv,Q),'%.0fs'%(time.time()-t))
