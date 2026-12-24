import lzma,pickle,json,struct,sys,collections
c,fl=sys.argv[1:3]; F={int(x) for x in open(fl)}; B=json.load(open('lp/rsh.frame.json')); NL=len(B['G']); G=[l.split() for l in open(f'lp/{c}.grp')]; S=open(f'lp/{c}.syl').read().split(); assert G[:NL]==B['G']; si={x:i for i,x in enumerate(B['SL'])}; want={}
for l in lzma.open(f'lp/{c}.cert.xz','rt'):
    f=l.split(None,1)
    if int(f[0]) in F:
        h,k=l.split('|',1); f=h.split(); cs=frozenset((int(a),int(lo),int(hi)) for a,lo,hi in (t.split(',') for t in f[4:]) if int(a)<NL); want[(si[S[int(f[1])]],int(f[2]),cs)]=int(f[0])
print('찾을 상자',len(want))
for L in sys.argv[3:]:
    Y,R,CS,KD=pickle.load(lzma.open(f'lp/{L}.lib.xz')); n=0; ex=collections.Counter(); ys={(k[0],k[1]) for k in want}
    for i in range(len(Y)):
        if (Y[i],R[i]) in ys:
            cs=frozenset((x&0xffff,x>>16&255,-1 if x>>24==255 else x>>24) for x in struct.unpack('<%dI'%(len(CS[i])//4),CS[i]))
            if (Y[i],R[i],cs) in want: n+=1; ex[B['SL'][Y[i]]+'LW'[R[i]]+str(len(KD[i])//8)]+=1
    print(L,len(Y),'겹침',n,ex.most_common(8))
