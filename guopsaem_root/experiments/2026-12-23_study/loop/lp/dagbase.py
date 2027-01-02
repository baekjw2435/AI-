import sys; sys.argv=['x','n']; exec(open('dag.py').read().split("if __name__")[0]); import collections
Q=[l.split() for l in open('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-23_study/loop/certs/nx_e.q')]; kn={q[0]:q[1]=='W' for q in Q}
for nm,rem in (('E판',set(Q[0][2:])),('온전한 판',set())):
    w,L,src=board(rem); out=collections.defaultdict(set)
    for x in w:
        for s in src[x[0]]: out[s].add(x[-1])
    V={}
    while True:
        ch=False
        for l in L:
            if l in V: continue
            if any(V.get(e) is False for e in out[l] if e!=l): V[l]=True; ch=True
            elif l not in out[l] and all(V.get(e) is True for e in out[l]): V[l]=False; ch=True
        if not ch: break
    hard=[l for l in kn if l not in V]; print(nm,'쉬운 규칙만으로 정해지는 글자',len(V),'/',len(L),'안 정해지는 글자',len(L)-len(V))
    if nm=='E판':
        print('확인된 답과 어긋남',sum(V[l]!=kn[l] for l in V if l in kn),'어려운 글자',len(hard),'그중 승',sum(kn[l] for l in hard)); H={l:kn[l] for l in hard}; r=run(rem,25,3,H,'E판 어려운 글자만')
