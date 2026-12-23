"""차례를 구별하는 풀이기로 온전한 a형을 묻는다. 이기려는 쪽 B만 정한 글자/단어를 안 쓴다. 'B 승'만 믿는다.
role.py 총초 "B가 못 가는 글자들" "B가 못 쓰는 단어,.." "쓴단어,..>글자:A|B(둘 차례)" ..."""
import sys,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; from naive import NM,G,W as WW,acc
class Role:
    def __init__(s,banz='',banw=(),used0=None,tt=14,live=300000,opts='NOISE 3;SEED 1',exe='./lp/coreR'):
        u=set(used0 if used0 is not None else NM+G); al=[w for w in WW if w not in u]; ex=collections.defaultdict(list)
        for w in al:
            for x in acc[w]: ex[x].append(w)
        ok=[x for x in ex]; s.ix={x:i for i,x in enumerate(ok)}; n=len(ok); Z=2*n; g=collections.OrderedDict(); s.base=u
        for w in al: g.setdefault((tuple(s.ix[x] for x in acc[w]),w[-1],w[-1] in banz or w in banw),[]).append(w)
        L=[]; s.cw={}; s.g=[]
        for (sr,t,b),ws in g.items():
            i=len(L); s.g.append(ws); [s.cw.__setitem__(w,i) for w in ws]; k=len(ws); a=s.ix.get(t); a=(Z,Z) if a is None else (2*a+1,2*a)
            L.append(f"{len(sr)} {' '.join(str(2*x) for x in sr)} {a[0]} {k} {k}"); L.append(f"0 {a[1]} {k} {k}" if b else f"{len(sr)} {' '.join(str(2*x+1) for x in sr)} {a[1]} {k} {k}")
        s.p=subprocess.Popen([exe,'5',str(tt),'3000','0'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); s.p.stdin.write(f"{2*n+1} {len(L)}\n"+'\n'.join(L)+f'\n-20 LIVE {live}\n'); s.n=n; s.E=len(L)
        for o in opts.split(';'):
            if o: s.p.stdin.write('-20 '+o+'\n')
    def ask(s,used,y,bt,t):
        u=[s.cw[w] for w in used if w in s.cw]; s.p.stdin.write(f"-2 {t}\n{2*s.ix[y]+bt} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); s.last=s.p.stdout.readline()
        if not s.last: raise RuntimeError('풀이기 꺼짐')
        a=s.last.split(); s.sec=float(a[a.index('p')-1][:-1]); s.nodes=int(a[a.index('nodes')+1]); r=s.last[0]
        return '?' if r=='?' else ('B' if (r=='W')==bool(bt) else 'A')
    def id(s): return int(s.last.split(' id ')[1].split()[0])
    def save(s,name,Q):
        """Q=[(id,쓴단어,글자)] B 승만. 보통 검사기 vchk 형식으로 바꿔 저장: 검사기는 막음도 차례도 모르고 온전한 규칙으로 본다."""
        s.p.stdin.write(f"-3 {name}.raw {len(Q)} {' '.join(str(q[0]) for q in Q)}\n"); s.p.stdin.flush(); assert s.p.stdout.readline().strip()=='D'
        SY=open('lp/nx_b.syl').read().split(); si={x:i for i,x in enumerate(SY)}; nm={i:x for x,i in s.ix.items()}; bg=collections.OrderedDict(); [bg.setdefault((tuple(acc[w]),w[-1]),[]).append(w) for w in WW if w in s.base and acc[w]]
        G2=[' '.join(ws) for ws in s.g]+[' '.join(ws) for ws in bg.values()]; k=len(s.g); add=' '.join(f'{k+j},0,0' for j in range(len(bg))); res={}
        with open(name+'.cert','w') as f:
            for l in open(name+'.raw'):
                a,b=l.rstrip('\n').split('|'); a=a.split(); y=int(a[1]); r=int(a[2]); assert (y&1)==r,'B 승이 아닌 상자'; c=[t.split(',') for t in a[4:]]; ks=[t.split(',') for t in b.split()]
                f.write(f"{a[0]} {si[nm[y>>1]]} {r} {len(c)+len(bg)} "+' '.join(f'{int(t[0])>>1},{t[1]},{t[2]}' for t in c)+' '+add+' |'+''.join(f' {int(t[0])>>1},{t[1]}' for t in ks)+'\n')
        __import__('os').remove(name+'.raw'); open(name+'.grp','w').write('\n'.join(G2)+'\n'); open(name+'.syl','w').write(' '.join(SY)+'\n'); open(name+'.q','w').write('\n'.join(f"{y} {'W' if bt else 'L'} {' '.join(sorted(s.base)+[w for w in u if w not in s.base])}" for i,u,y,bt in Q)+'\n')
if __name__=='__main__':
    T,bz,bw,Q=float(sys.argv[1]),sys.argv[2],sys.argv[3].split(','),sys.argv[4:]; R=Role(bz.strip('-'),bw); t0=time.time(); res={}; t=1
    print('글자',R.n,'묶음',R.E//2,'막음',bz,sys.argv[3][:60],flush=True)
    while time.time()-t0<T and len(res)<len(Q):
        for q in Q:
            if q in res or time.time()-t0>T: continue
            a,y=q.split('>'); y,b=y.split(':'); r=R.ask([w for w in a.split(',') if w],y,int(b=='B'),min(t,T-(time.time()-t0)+.2))
            if r!='?': res[q]=r; print(q,'→',{'B':'B(이기려는 쪽) 승','A':'막으면 못 이김(어림)'}[r],'%.1f초 노드 %dk (모두 %.0f초)'%(R.sec,R.nodes//1000,time.time()-t0),flush=True)
        t*=2
    print('모름',[q for q in Q if q not in res],'%.0f초'%(time.time()-t0))
