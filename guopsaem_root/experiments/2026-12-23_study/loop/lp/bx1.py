import sys
sys.argv=['x']+sys.argv[1:]; exec(open('lp/reb.py').read().split("if __name__")[0]); from naive import acc
root,B=load(sys.argv[1]); L=list(B); out=collections.defaultdict(list); inn=collections.defaultdict(list)
for g,ws in enumerate(e.g):
    inn[ws[0][-1]].append(g)
    for a in acc[ws[0]]: out[a].append(g)
for t in sys.argv[2:]:
    c,i=t.split('#'); y,r,cd,ks=B[L[int(i)]]; print('==',c,'상자 자리',e.S[y],'WL'[1-r],'조건',len(cd),'가지',[nm(g) for g,z in ks][:8]); print('  나가는',[(nm(g),len(e.g[g]),cd.get(g,'')) for g in out[c]]); print('  하한 있는 것',[(nm(g),v) for g,v in cd.items() if v[0]>0][:14]); K={g for g,z in ks}; print('  안 적힌 수',[(nm(g),cd.get(g)) for g in out[e.S[y]] if g not in K and cd.get(g,(0,9))[1]>0][:10])
import os
if os.environ.get('CH'):
    t,chain=os.environ['CH'].split(':'); y,r,cd,ks=B[L[int(t)]]
    for c in chain: print(' ',c,[(nm(g),len(e.g[g]),cd.get(g,'')) for g in out[c]][:14])
