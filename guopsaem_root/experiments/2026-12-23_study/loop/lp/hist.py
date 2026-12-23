import sys; sys.path[:0]=['lp']; from exp import *; import re
p,t=sys.argv[1],float(sys.argv[2]); B=board(); Sy,ix,g,A=B; F1=[w for w in W if w in A and w[0]=='면']
q=subprocess.Popen(['./lp/duoh','24','0','1','0','1',str(ix['면'])],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True); gi={w:i for i,(k,L) in enumerate(g) for w in L}
Y=['면'+x for x in p.split('+')]; u=[gi[w] for w in F1 if w not in Y]
o,e=q.communicate(f'{len(Sy)} {len(g)}\n'+''.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(L)}\n" for k,L in g)+f"{t} {ix['면']} {len(u)} {' '.join(map(str,u))}\n"); print(p,o.strip()); l=e.split('\n'); print(' '.join(f"{a.split(':')[0]}{Sy[int(a.split(':')[1])]}{int(a.split(':')[2])//1000}k" for a in l[0].split())); print(l[1])
