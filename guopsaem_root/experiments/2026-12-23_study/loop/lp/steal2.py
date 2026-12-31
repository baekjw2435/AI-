"""steal2.py 이름 바탕 길목들 초 : 끔·듬·슴으로 가는 말의 앞 글자 T 마다, A 와 B 에서 받으면 이기나, B 에서 이기는 말, T 로 들어오는 남은 말"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); LN=[e.gi[t] for t in '뉘우춤,춤가락,낙타사슴,슴뻑'.split(',')]
f=lambda g,a:nm(g)+(f'x{int(a[g])}' if a[g]>1 else '')
for x in (int(t) for t in NM.split(',')):
    u=pre+[int(t) for t in path(x)]+LN; pa=u+[e.gi['뻑하면']]; pb=pa+[e.gi['뻑뻑']]; a=np.array(cap); np.subtract.at(a,pa,1); print(x); XS=[ix[c] for c in '끔듬슴']; XW=[g for g in range(N) if a[g]>0 and to[g] in XS]; T=sorted({m for g in XW for m in src[g]},key=lambda m:Sy[m])
    for y in T:
        inn=[g for g in range(N) if a[g]>0 and to[g]==y]; out=[g for g in range(N) if a[g]>0 and y in src[g]]; ra=ask(y,pa,LM,1); rb=ask(y,pb,LM,1)
        print('  ',Sy[y],'A',ra[0],'B',rb[0],'| B에서 이기는 말',[f(g,a) for g in out if ask(to[g],pb+[g],LM*.4,1)[0]=='L'],'| 뻑으로 이어지는 말',[f(g,a) for g in XW if y in src[g]],'| 나가는 말 수',len(out),'| 들어오는',len(inn),[f(g,a) for g in inn][:14],flush=True)
w.close()
