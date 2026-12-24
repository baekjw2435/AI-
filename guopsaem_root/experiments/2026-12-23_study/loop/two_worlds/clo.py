"""clo.py : 고리 정리로 닫은 글자 이름표.
 자리(남은 수 av, 지금 글자 cur)에서 이름표 W/L을 낮은 순서부터 붙인다. 이름표는 그 뒤로 어떻게 두든 그 글자에 (이름표 없는 글자에서) 닿는 순간의 값이다.
 (가) 고리 아닌 남은 수가 모두 W 글자로 가면: 남은 고리 수가 짝수면 L, 홀수면 W.
 (나) 남은 수 하나가 L 글자로 가면 W.
 (다) 남은 고리 수가 홀수이고, 지금 글자에서 닿을 수 있는 이름표 없는 글자에서 그 글자로 오는 남은 단어(고리 빼고)가 모두 합쳐 1개 이하이면 W (고리 정리).
"""
import pickle
Z=pickle.load(open('/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/pb6.av.pkl','rb')); SL,G,gi,src,AV=Z['SL'],Z['g'],Z['gi'],Z['src'],Z['av']; ix={x:i for i,x in enumerate(SL)}; N=len(G); NS=len(SL)
last=[ix[g[0][-1]] for g in G]; MV=[[g for g in range(N) if AV[g]>0 and y in src[g]] for y in range(NS)]
LOOP=[[g for g in MV[y] if last[g]==y] for y in range(NS)]; EX=[[g for g in MV[y] if last[g]!=y] for y in range(NS)]
INN=[[g for g in range(N) if AV[g]>0 and last[g]==y and not(set(src[g])=={y})] for y in range(NS)]   # y로 오는 묶음(자기만의 고리는 뺌)
def closure(av,cur=None,rule3=True,why=None):
    """돌려주는 값: 글자마다 True(W)/False(L)/None. cur가 주어지면 그 글자의 이름표도 '지금 막 닿은' 것으로 본다."""
    lab=[None]*NS; ex=[[last[g] for g in EX[y] if av[g]>0] for y in range(NS)]; nl=[sum(av[g] for g in LOOP[y]) for y in range(NS)]; exg=[[g for g in EX[y] if av[g]>0] for y in range(NS)]
    while True:
        ch=True
        while ch:
            ch=False
            for y in range(NS):
                if lab[y] is not None: continue
                a=True
                for g,z in zip(exg[y],ex[y]):
                    if lab[z] is False: lab[y]=True; ch=True; a=None; 
                    if a is None:
                        if why is not None: why[y]=('나',g)
                        break
                    if lab[z] is None: a=False
                if a: lab[y]=(nl[y]%2==1); ch=True; 
                if a and why is not None: why[y]=('가',nl[y])
        if not rule3: return lab
        # 닿을 수 있는 이름표 없는 글자
        if cur is None: R={y for y in range(NS) if lab[y] is None}
        else:
            # 지금 글자는 이름표가 있어도 값은 정해졌으므로 이름표 없을 때만 뜻이 있다
            R={cur}; q=[cur]
            while q:
                y=q.pop()
                if lab[y] is not None and y!=cur: continue
                for g,z in zip(exg[y],ex[y]):
                    if lab[z] is None and z not in R: R.add(z); q.append(z)
        new=None
        for y in range(NS):
            if lab[y] is not None or nl[y]%2==0 : continue
            if y not in R: continue
            c=sum(av[g] for g in INN[y] if av[g]>0 and any(s in R and s!=y and lab[s] is None for s in src[g]))
            if c<=(0 if y==cur else 1): new=y; break
        if new is None: return lab
        lab[new]=True
        if why is not None: why[new]=('다',[G[g][0] for g in INN[new] if av[g]>0 and any(s in R and s!=new and lab[s] is None for s in src[g])])
def lstr(lab): return 'W '+''.join(SL[y] for y in range(NS) if lab[y])+'\nL '+''.join(SL[y] for y in range(NS) if lab[y] is False)+'\n? '+''.join(SL[y] for y in range(NS) if lab[y] is None)
if __name__=='__main__':
    a=closure(AV,ix['면'],False); print('규칙 가,나만'); print(lstr(a)); w={}; b=closure(AV,ix['면'],True,w); print('고리 정리까지'); print(lstr(b))
    for y,v in w.items():
        if v[0]=='다' or a[y] is None: print(SL[y],'LW'[b[y]],v[0],G[v[1]][0] if v[0]=='나' else v[1])
