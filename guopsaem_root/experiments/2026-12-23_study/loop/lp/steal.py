"""steal.py 이름 바탕 길목들 초 : A(뻑하면만 씀)와 B(뻑뻑도 씀)에서 끔·듬·슴·짐을 받으면 이기나. A 에서 받는 쪽이 늘 이기면 그 글자로 보내는 수는 쓸모가 없고, 훔치기가 막히지 않는다. 그 글자로 가는 남은 말, 거기서 나가는 남은 말도 적는다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); LN=[e.gi[t] for t in '뉘우춤,춤가락,낙타사슴,슴뻑'.split(',')]
f=lambda g,a:nm(g)+(f'x{int(a[g])}' if a[g]>1 else '')
for i,x in enumerate(int(t) for t in NM.split(',')):
    u=pre+[int(t) for t in path(x)]+LN; pa=u+[e.gi['뻑하면']]; pb=pa+[e.gi['뻑뻑']]; a=np.array(cap); np.subtract.at(a,pa,1); print(x)
    for X in '끔듬슴짐':
        y=ix[X]; inn=[g for g in range(N) if a[g]>0 and to[g]==y]; out=[g for g in range(N) if a[g]>0 and y in src[g]]
        for nme,q in (('A',pa),('B',pb)):
            r0=ask(y,q,LM,1); print('  ',X,nme,'받으면',r0[0],f'{r0[1]:.1f}',end=' ')
            if nme=='A': print('이기는 말',[nm(g) for g in out if ask(to[g],q+[g],LM*.4,1)[0]=='L'],end=' ')
        print('| 들어오는',[f(g,a) for g in inn],'나가는',[f(g,a) for g in out],flush=True)
w.close()
