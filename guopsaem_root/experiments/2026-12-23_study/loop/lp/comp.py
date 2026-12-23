import sys,lzma,collections,os; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G
n=sys.argv[1]; e=static(NM+G); val,sup,ex,al=e; g=[l.split() for l in open(f'lp/{n}.grp')]; S=open(f'lp/{n}.syl').read().split(); red=[i for i,ws in enumerate(g) if ws[0] not in set(NM+G) and ws[-1][-1] not in val and any(x not in val for x in acc[ws[0]])]; rs=set(red)
lo=collections.Counter(); hi=collections.Counter(); N=0; nl=[]; nh=[]; tg=collections.Counter()
for k,l in enumerate(lzma.open(f'lp/{n}.cert.xz','rt')):
    if k%4: continue
    a=l.split('|')[0].split(); N+=1; L=H=0
    for t in a[4:]:
        i,x,y=map(int,t.split(','))
        if i not in rs: continue
        if x>0: lo[i]+=1; L+=1
        if y>=0: hi[i]+=1; H+=1
    nl.append(L); nh.append(H)
nl.sort(); nh.sort(); m=len(nl)//2; print('상자',N,'남아야 하는 단어 수 가운데/90%',nl[m],nl[len(nl)*9//10],'쓰였어야 하는 단어',nh[m],nh[len(nh)*9//10])
print('남아야 함:',' '.join(f'{g[i][0]}{c*100//N}' for i,c in lo.most_common(90)))
