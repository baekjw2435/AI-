"""rebase.py 옛증명 새증명 새바탕 되살릴단어,.. : 증명을 '단어가 더 든' 바탕으로 옮긴다(더 든 단어는 쓴 단어로 적는다). 묶음과 글자 번호만 다시 매긴다. 환경은 새 바탕의 것(BLOCK, CAND, HOLE)"""
import sys,os,subprocess
o,n,base,add=sys.argv[1:5]; AD=[w for w in add.split(',') if w]; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("C=Cores(None,None)")]; k=s.index("CAND=set"); sys.argv=['x','zrb%d'%os.getpid(),'1',o,'1','zz',base]; exec(s)
C=Cores(None,None); B=C.B; SY,si,G,ad=B.frame(); SL=list(B.S); gi=B.gi; C.stop()
OG=[l.split() for l in open(f'lp/{o}.grp')]; OS=open(f'lp/{o}.syl').read().split()
NG={w:i for i,ws in enumerate(G) for w in ws}; mp={}; split=[]
for i,ws in enumerate(OG):
    if not ws: continue
    g={NG[w] for w in ws}
    if len(g)>1 or set(G[min(g)])!=set(ws): split.append((ws,[G[x] for x in g]))
    mp[i]=min(g)
SX=list(SY); OX={i:SX.index(x) for i,x in enumerate(OS) if x in SX}; sp={i for i,ws in enumerate(OG) if any(ws==x[0] for x in split)}
print('묶음',len(OG),'→',len(G),'글자',len(OS),'→',len(SX),'갈라진 묶음',split[:6])
x=subprocess.Popen(f'xz -T2 -1 -c > lp/{n}.cert.xz',shell=True,stdin=subprocess.PIPE,text=True); c=0
for l in subprocess.Popen(f'xz -dc lp/{o}.cert.xz',shell=True,stdout=subprocess.PIPE,text=True).stdout:
    h,k=l.rstrip('\n').split('|'); f=h.split(); y=OX[int(f[1])]
    cs=[tuple(t.split(',')) for t in f[4:]]; assert not any(int(t[0]) in sp for t in cs); kd=[t.split(',') for t in k.split()]; assert not any(int(t[0]) in sp for t in kd)
    x.stdin.write(' '.join([f[0],str(y),f[2],f[3]]+[','.join((str(mp[int(t[0])]),)+t[1:]) for t in cs])+' |'+(' ' if k.startswith(' ') else '')+' '.join(f'{mp[int(g)]},{b}' for g,b in kd)+'\n'); c+=1
x.stdin.close(); x.wait(); open(f'lp/{n}.grp','w').write('\n'.join(' '.join(w) for w in G)+'\n'); open(f'lp/{n}.syl','w').write(' '.join(SX)+'\n')
q=open(f'lp/{o}.q').read().split(); open(f'lp/{n}.q','w').write(' '.join(q[:2]+[w for w in dict.fromkeys(q[2:]+AD)])+'\n'); print('상자',c)
