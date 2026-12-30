"""unf2.py 이름 바탕 : 버티는 뿌리마다 앞 증명(되살린 단어가 막힌 판)의 길을 이 자리의 실제 판으로 옮겨 펼친다. 이미 푼 상자에 덮이면 멈춘다.
앞 증명에 없는 답(되살린 단어)이 나온 곳이 깨진 곳이다. 덮이지 않은 자리의 수와 깨진 곳의 수, 그 글자를 센다"""
import sys,os,time,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,nbase,eng
A,BN=sys.argv[1:3]; CAP=int(os.environ.get('CAP','20000')); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); q=nbase.load(f'lp/{BN}.ck')
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]; av=[len(g) for g in e.g]
for g in pre: av[g]-=1
OUT={}
for g_ in range(len(e.g)):
    for y_ in eng.acc[e.g[g_][0]]: OUT.setdefault(y_,[]).append(g_)
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); print('붙음',r.readline().strip(),flush=True)
def cov(Q):
    a=''
    for i in range(0,len(Q),100):
        b=Q[i:i+100]; w.write(f"-78 {len(b)} "+' '.join(f"{y} {len(pre)+len(u)} {' '.join(map(str,pre))} {' '.join(map(str,u))}" for y,u in b)+'\n'); w.flush(); a+=r.readline().split()[1]
    return a
def unfold(x0,u0):
    """되돌림: 자리 {열쇠:(상자, 쓴 것, 상태, 자식)}"""
    N={}; fr=[(x0,int(Y[x0]),tuple(u0))]; key=lambda y,u:(y,tuple(sorted(u))); unc=0; brk=[]; par={}; t0=time.time(); over=False
    while fr and not over:
        a=cov([(y,u) for _,y,u in fr]); nx=[]
        for (x,y,u),c in zip(fr,a):
            k=key(y,u); N[k]=[x,u,c,[]]
            if c!='?': continue
            unc+=1
            if x is None: brk.append(k); continue
            es=[(int(q.kg[j]),int(q.kn[j])) for j in range(q.ptr[x],q.ptr[x+1])]; cu=collections.Counter(u)
            if q.r[x]: kids=es
            else:
                m=dict(es); kids=[(g,m.get(g)) for g in OUT.get(e.S[y],()) if cu[g]<av[g]]
            for g,z in kids:
                if cu[g]>=av[g]: N[k][3].append((g,None)); continue
                y2=e.ix[e.g[g][0][-1]]; u2=u+(g,); k2=key(y2,u2); N[k][3].append((g,k2))
                if k2 not in N and k2 not in par: par[k2]=(k,g); nx.append((z,y2,u2))
        fr=nx; over=unc>CAP
    return N,unc,brk,par,over,time.time()-t0
if __name__=='__main__':
    xs=sorted((x for x in spl if x<n0 and V[x]<0 and L[x]),key=lambda x:(e.S[Y[x]],x)); G=os.environ.get('G','')
    for x in xs:
        if G and e.S[Y[x]] not in G: continue
        u=[int(g) for g in path(x)]; N,unc,brk,par,over,t=unfold(x,u); c=collections.Counter(); st=collections.Counter(v[2] for v in N.values())
        for k in brk: p,g=par[k]; c[f'{e.S[p[0]]}→{e.g[g][0]}']+=1
        fl=sum(v[2]!='?' and v[0] is not None and int(v[2])!=q.r[v[0]] for v in N.values())
        print(e.S[Y[x]],'LW'[R[x]],' '.join(e.g[g][0] for g in u[-3:]),'| 본 자리',len(N),'덮임 짐·이김',st['0'],st['1'],'안 덮임',unc,'넘침' if over else '','반대로 풀린 곳',fl,'깨진 곳',len(brk),dict(c.most_common(6)),f'{t:.1f}초',flush=True)
    w.close()
