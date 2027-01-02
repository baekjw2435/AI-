import sys,json,collections; k=int(sys.argv[1]); sys.argv=['x','n']; exec(open('dag.py').read().split("if __name__")[0]); import io,contextlib
H=json.load(open('lose.js')); out=[]; nd=[0]
def closure(w,L,src):
    o=collections.defaultdict(set)
    for x in w:
        for s in src[x[0]]: o[s].add(x[-1])
    V={}
    while True:
        ch=False
        for l in L:
            if l in V: continue
            if any(V.get(q) is False for q in o[l] if q!=l): V[l]=True; ch=True
            elif l not in o[l] and all(V.get(q) is True for q in o[l]): V[l]=False; ch=True
        if not ch: return V
for i,(s,r,v,t,rem,_) in enumerate(H):
    if i%4!=k: continue
    w,L,src=board(set(rem))
    if closure(w,L,src).get(s) is not None: nd[0]+=1; continue
    if len(out)>=28: continue
    with contextlib.redirect_stdout(io.StringIO()): res=run(set(rem),1.35,i)
    w,L,src=board(set(rem)); c=closure(w,L,src).get(s)
    p=[q['val'][s] for q in res]; out.append((s,r,v,p[0],sum(p),len(p),c,res[0]['cut']))
json.dump(out,open(f'hl{k}.js','w'))

print('규칙으로 이미 정해져 건너뛴 것',nd[0])
