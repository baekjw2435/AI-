import sys,os,collections,subprocess; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
PP=subprocess.Popen
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); E=os.environ; rs=sorted([x for x in range(n0) if L[x] and V[x]<0 and TR[x]>=1.9],key=lambda x:len(path(x)))
pre=[e.gi[w] for w in E['PRE'].split(',')]; bl=[e.gi[w] for w in E['BLK'].split(',') if w]; f=open('lp/near.in','w'); f.write(f'{len(rs)} {len(e.g)}\n')
for x in rs:
    a=[len(g) for g in e.g]
    for g in pre+path(x): a[g]-=1
    for g in bl: a[g]=0
    f.write(f"{Y[x]} {R[x]} {' '.join(map(str,a))}\n")
f.close(); subprocess.Popen=PP; r=subprocess.run(['lp/near1','lp/near.in',f'lp/{A}.hd',f'lp/{BN}.ck'],capture_output=True,text=True).stdout.splitlines()
for x,l in zip(rs,r): print(e.S[Y[x]],'LW'[R[x]],len(path(x)),'하나만 어긋난 것:',' '.join(('없음:' if q.split(':')[0]=='0' else '남음:')+e.g[int(q.split(':')[1])][0]+'×'+q.split(':')[2] for q in sorted(l.split('||')[1].split(),key=lambda q:-int(q.split(':')[2]))[:9]))
