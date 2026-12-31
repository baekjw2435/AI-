"""oneout.py 이름 바탕 길목 초 : 온전한 판에서 묶음 하나를 한 벌만(또는 모두) 뺀 판을 물어, 빼면 곧바로 풀리는 말(열쇠 말)을 모은다. 큰 글자(면 쟁 락 틀 객 급 탁 첩 름 억 겅 칭 벚 긍 휼 균 궤)에 닿은 말부터"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','100')); T0=time.time(); y0=ix[os.environ.get('Y0','뉘')]
x=int(NM); u=pre+[int(t) for t in path(x)]; u+= [e.gi[w_] for w_ in os.environ.get('ADD','').split(',') if w_]; a=np.array(cap); np.subtract.at(a,u,1); hub=[ix[c] for c in '면쟁락틀객급탁첩름억겅칭벚긍휼균궤' if c in ix]; o0=ask(y0,u,2,1); print('온전한 판',o0)
def rk(g): return min([hub.index(to[g])] if to[g] in hub else [99])+min([hub.index(m) for m in src[g] if m in hub] or [99])
K=sorted([g for g in range(N) if a[g]>0 and to[g]>=0],key=rk); hit=[]; q0=0
for g in K:
    if time.time()-T0>PT: break
    q,t=ask(y0,u+[g],LM,1); q0+=1
    if q in 'LW': hit.append((nm(g)+(f'({int(a[g])}벌 중 하나)' if a[g]>1 else ''),q,round(t,2)))
print('물은 것',q0,'/',len(K),'빼면 풀리는 말',len(hit),' '.join(f'{h}:{q}{t}' for h,q,t in hit)); w.close()
