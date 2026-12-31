"""ab.py 이름 바탕 길목들 초 : 길목에서 외길(LN) 뒤 뻑을 우리가 받았을 때, A=뻑하면(상대가 면) B=뻑뻑 뻑하면(우리가 면). 둘을 묻고, 안 풀리면 답을 하나씩 묻는다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); mn=ix['면']; LN=[e.gi[t] for t in os.environ.get('LN','뉘우춤,춤가락,낙타사슴,슴뻑').split(',')]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [(g,int(a[g])) for g in range(N) if a[g]>0 and y in src[g]]
for x in [int(t) for t in NM.split(',')]:
    u=pre+[int(t) for t in path(x)]+LN; a=u+[e.gi['뻑하면']]; b=u+[e.gi['뻑뻑'],e.gi['뻑하면']]
    for nme,q,want in (('A 상대 면',a,'L'),('B 우리 면',b,'W')):
        t0=time.time(); r0=ask(mn,q,LM,1)[0]; o_=[]
        if r0 not in 'LW':
            for g,c in kids(mn,q):
                z=ask(to[g],q+[g],LM*.4,1)[0]; o_.append((z,nm(g)+(f'x{c}' if c>1 else '')))
        print(x,nme,'=',r0,'(바라는 것',want+')','| 낸 쪽이 지는 답',sum(z=='W' for z,_ in o_),'낸 쪽이 이기는 답',[w_ for z,w_ in o_ if z=='L'],'모름',[w_ for z,w_ in o_ if z not in 'LW'],f'{time.time()-t0:.0f}초',flush=True)
w.close()
