"""sel.py : 빌려 줄 풀린 조각 고르기. 막힌 자리의 겉조각(더 큰 조각에 안 들어가는 것)을 먼저, 그다음 최근 것부터 한도까지"""
import json,os,re
def keep(N,BK):      # 끝까지 막아 둔 단계는 남은 것으로 적어 둔다
    try: st=[l.split() for l in open(f'lp/{N}.st')]; r=open(f'lp/{N}.ck.rest').read().split(); a=[l[0] for l in st if len(l)>1 and {w.split('/')[0] for w in l[1:]}<=set(BK) and l[0] not in r]
    except Exception: return
    if a: open(f'lp/{N}.ck.rest','w').write('\n'.join(r+a)+'\n')
def sel(A,J,lim,n=300,L='lp/'):
    pt=set(J['part'].values()); G=[g for g in J['good'] if g not in pt]; key={}; xs=set()
    try:
        for l in open(f'{L}{A}.llog'):
            m=re.search(r'★ 조각 (\S+) (\d+:\S+)',l) or re.search(r'조각 더함 (\S+) (\d+:\S+)',l)
            if m: key[m[1]]=m[2].rstrip('#')
    except OSError: pass
    if os.path.exists(f'{L}{A}.key'): key.update(l.split()[:2] for l in open(f'{L}{A}.key') if len(l.split())>1)
    try: xs={str(i[0]) for i in json.load(open(f'{L}{A}.need'))}
    except Exception: pass
    xs|={k.split(':')[0] for k in list(key.values())[-40:]}
    def z(g):
        try: return os.path.getsize(f'{L}{g}.ck')
        except OSError: return None
    Z={g:z(g) for g in G}; ks={}
    for g in G:
        if g in key and Z[g] is not None: ks.setdefault(key[g],[]).append(g)
    def sup(k):
        x,e=k.split(':'); e=e.split(','); return any(f"{x}:{','.join(e[:i])}" in ks for i in range(1,len(e)))
    a=[]; skip=set()
    for k,v in ks.items():
        b=min(v,key=lambda g:Z[g]); skip|=set(v)
        if not sup(k): skip.discard(b); k.split(':')[0] in xs and a.append(b)
    o=[]; t=0
    for g in a[::-1]+[g for g in reversed(G) if g not in skip and g not in a]:
        if Z[g] is None or t+Z[g]>lim or len(o)>=n: continue
        t+=Z[g]; o.append(g)
    s=set(o); return [g for g in G if g in s]
