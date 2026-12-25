import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/b'); from r6 import *
pa=['둑슨','슨몽','몽둥이춤','춤가락']
for nm,root,U in [('몽','몽',['둑슨','슨몽']),('락','락',pa)]:
    for seed in [{},{'둑':'L','꽝':'W'},{'둑':'W','꽝':'L'}]:
        lab,live=closure([root],set(U),seed,set()); P=lambda s:[w for w in out[s] if w not in U and lab.get(w[-1])!='W']
        E={w[-1] for w in P(root)}; res=[]
        for w in P(root):
            u=w[-1]
            if u==root: continue
            N={v[-1] for v in P(u) if v!=w}
            if N<=E: res.append(f"{w}→{{{','.join(sorted(N))}}}")
        print('##',nm,seed,'나감',len(E),'훔치기 짝',len(res),':',' '.join(res))
