import sys
fn,n=sys.argv[1],int(sys.argv[2]); L=open(fn).read().split('\n'); M=int(L[0].split()[1]); h=L[:M+1]; q=[x for x in L[M+2:] if x]
for i in range(n): open(f'{fn}{i}','w').write('\n'.join(h+[str(len(q[i::n]))]+q[i::n])+'\n')
