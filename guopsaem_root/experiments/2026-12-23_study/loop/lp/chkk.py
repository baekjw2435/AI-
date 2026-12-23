import sys
T={}
for f in ('lp/nk.q','lp/na_1.q') : T[f]={l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}
for fn,k in ((x.split(':')) for x in sys.argv[1:]):
    t=T['lp/nk.q' if k=='k' else 'lp/na_1.q']; R=[l.split() for l in open(fn)]; s=[r for r in R if r[1]!='?']; print(fn,'푼 것',len(s),'/',len(R),'승',sum(r[1]=='W' for r in s),'패',''.join(r[0] for r in s if r[1]=='L'),'| 대조',sum(r[0] in t for r in s),'틀림',[r[:2] for r in s if r[0] in t and t[r[0]]!=r[1]],'| 새로',len([r for r in s if r[0] not in t]))
