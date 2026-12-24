"""libflt.py 틀증명서 새이름 묶음.. : 묶음마다 HOLE 규칙으로 검사해 옳은 상자만 남겨 새이름_묶음 으로 저장한다"""
import sys,lzma,pickle,struct,numpy as np,subprocess,os,json,hashlib
t=sys.argv[1]; pre=sys.argv[2]; F=json.load(open('lp/rsh.frame.json')); NL=len(F['G']); S=open(f'lp/{t}.syl').read().split(); sm=[S.index(x) for x in F['SL']]
G=[l.split() for l in open(f'lp/{t}.grp')]; assert G[:NL]==F['G']
l=next(iter(lzma.open(f'lp/{t}.cert.xz','rt'))); open('lp/add.txt','w').write('\n'.join(z for z in l.split('|')[0].split()[4:] if int(z.split(',')[0])>=NL)+'\n')
for L in sys.argv[3:]:
    Y,R,CS,KD=pickle.load(lzma.open(f'lp/{L}.lib.xz')); n=len(Y); f=f'/dev/shm/flt_{L}.bin'
    with open(f,'wb') as o:
        o.write(struct.pack('<I',n)); o.write(np.array([sm[y] for y in Y],dtype='<u2').tobytes()); o.write(np.array([r&1 for r in R],dtype='u1').tobytes()); o.write(np.array([len(c)//4 for c in CS],dtype='<u4').tobytes()); o.write(np.array([len(k)//8 for k in KD],dtype='<u4').tobytes()); o.write(b''.join(CS)); o.write(b''.join(KD))
    r=subprocess.run(['lp/libflt','dict.txt',f'lp/{t}.syl',f'lp/{t}.grp','lp/add.txt',f,f+'.ok'],capture_output=True,text=True); print(L,r.stdout.strip(),r.stderr[-200:],flush=True); ok=np.fromfile(f+'.ok',dtype='u1'); os.remove(f); os.remove(f+'.ok')
    I=np.flatnonzero(ok); ix=np.full(n,-1,dtype=np.int64); ix[I]=np.arange(len(I)); K=[]; J=[]
    kids=[np.frombuffer(KD[i],dtype='<u4') for i in I]
    # 근거 목록에 버린 상자가 남아 있으면(쓰이지 않는 군더더기) 그 근거만 뺀다
    for k in kids:
        z=ix[k[1::2]]; m=z>=0; q=np.empty(2*int(m.sum()),dtype='<u4'); q[0::2]=k[0::2][m]; q[1::2]=z[m]; K.append(q.tobytes())
    pickle.dump(([Y[i] for i in I],[R[i]&1 for i in I],[CS[i] for i in I],K),lzma.open(f'lp/{pre}_{L}.lib.xz','wb',preset=0),4); print('  남김',len(I),'/',n,flush=True)
