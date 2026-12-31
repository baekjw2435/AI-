"""lk.py 글자 묶음,.. : 묶음에서 글자가 이기는 상자들의 이기는 수 분포와, 조건이 적은(일반적인) 상자들"""
import sys,os
y0,libs=sys.argv[1],sys.argv[2]; os.environ['LIB']=libs; sys.argv=['x','lkz','1','sa_0','1','zz','lp/rsh.txt']
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
NB=set(ev('NB','').split(',')); OFF=0; seed(); S=list(B.S); y=B.ix[y0]; pc=gi['팡청현']; print('상자',len(Lib.Y)); mv=collections.Counter(); best=[]
av=cap.copy()
for w in ev('BLOCK').split(','):
    if w in gi: av[gi[w]]-=1
for i in range(len(Lib.Y)):
    if Lib.Y[i]!=y or (Lib.R[i]&1)!=int(ev('RR','1')): continue
    k=Lib.KD[i]; cs=struct.unpack(f'<{len(Lib.CS[i])//4}I',bytes(Lib.CS[i])); u={c&0xffff:(c>>16&255,c>>24) for c in cs}
    m=B.g[k[0]][0] if len(k) else '규칙'; free_=not(pc in u and u[pc][1]==0); mv[m,free_]+=1
    if free_: need=[(g,av[g]-hi) for g,(lo,hi) in u.items() if hi!=255 and hi<av[g]]; (not (NB&{B.g[g][0] for g,_ in need})) and best.append((sum(n for _,n in need),m,[B.g[g][0] for g,_ in need],[B.g[g][0] for g,(lo,hi) in u.items() if lo>0]))
print('이기는 수(팡청현이 살아 있어도 되는가)',mv.most_common(20)); best.sort(key=lambda z:z[0]); [print(n,m,'| 쓰여 있어야:',' '.join(u),'| 남아 있어야:',len(l),' '.join(l)[:160]) for n,m,u,l in best[:14]]
import collections as c2; q=sorted(b[0] for b in best); print('쓰여 있어야 하는 단어 수 분포',q[:5],q[len(q)//2] if q else None,len(q))
