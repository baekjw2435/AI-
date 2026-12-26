import json,os,re,sys,glob
A=sys.argv[1]; L='lp/'; J=json.load(open(f'{L}{A}.lj')); pt=set(J['part'].values()); G=[g for g in J['good'] if g not in pt]
key={}
for l in open(f'{L}{A}.llog'):
    m=re.search(r'★ 조각 (\S+) (\d+:\S+)',l)
    if m: key[m[1]]=m[2].rstrip('#')
    m=re.search(r'조각 더함 (\S+)(?: (\d+:\S+))?',l)
    if m and m[2]: key[m[1]]=m[2].rstrip('#')
def z(g):
    f=f'{L}{g}.ck'
    return os.path.getsize(f) if os.path.exists(f) else None
last200=[];t=0
for g in reversed(G):
    s=z(g)
    if s is None or len(last200)>=200 or t+s>700e6: continue
    last200.append(g);t+=s
S=set(last200); ks={}
for g in G:
    if g in key: ks.setdefault(key[g],[]).append(g)
def sup(k):
    x,e=k.split(':'); e=e.split(',')
    return any(f"{x}:{','.join(e[:i])}" in ks for i in range(1,len(e)))
print('모두',len(G),'조각 이름 앎',sum(g in key for g in G),'빌리는 것',len(S),'MB',round(t/1e6),'압축돼 못 쓰는 것',sum(z(g) is None and os.path.exists(f'{L}{g}.ck.xz') for g in G),'아주 없는 것',sum(z(g) is None and not os.path.exists(f'{L}{g}.ck.xz') for g in G))
top=[k for k in ks if not sup(k)]
out=[k for k in top if not any(g in S for g in ks[k])]
print('겉조각',len(top),'그 가운데 못 빌리는 것',len(out))
for k in out: print('  ',k.replace('면회객,객첩,첩첩,첩시꽂','..'),[(g,z(g) and round(z(g)/1e6),os.path.exists(f'{L}{g}.ck.xz')) for g in ks[k]])
print('겉조각 MB',sum((z(ks[k][-1]) or 0) for k in top)/1e6)
