"""kkb.py x 1 증명서 0 x 바탕 : 증명에서 꽝·둑·꾼·슨·몽 상자를 뽑아 저장"""
import sys
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
pf=parse(cert0); ys={B.ix[c]:c for c in '꽝둑꾼슨몽못쇄'}; O={}; par=collections.defaultdict(list)
for b in range(len(pf.Y)):
    k=pf.KD[b]
    for z in k[1::2]:
        if pf.Y[z] in ys: par[z].append(b)
for b in range(len(pf.Y)):
    if pf.Y[b] in ys: O[b]=(ys[pf.Y[b]],'LW'[pf.R[b]],pf.p[b],bytes(pf.CS[b]),list(pf.KD[b]),[(SL[pf.Y[q]],'LW'[pf.R[q]],pf.p[q]) for q in par[b][:40]])
pickle.dump((O,[int(x) for x in cap],list(pf.pre)),open('lp/kkb.pkl','wb')); P(collections.Counter((v[0],v[1]) for v in O.values()))
