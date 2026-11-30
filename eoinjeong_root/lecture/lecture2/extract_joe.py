#!/usr/bin/env python3
"""2강(죄 보호막전) 장면 데이터: ~죄 보호막 증명서(examples/joe)와 전체 사전에서 화면에 쓸 단어 목록을 뽑는다.
usage: python3 eoinjeong_root/lecture/lecture2/extract_joe.py   → data_joe.json
"""
import gzip, glob, json, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SH = HERE.parent.parent / 'shield'
sys.path.insert(0, str(SH))
from shield_core import Graph  # noqa: E402

J = SH / 'examples' / 'joe'
def load(n):
    p = J / f'present_죄_{n}'
    if p.is_dir():
        data = b''.join(open(x, 'rb').read() for x in sorted(glob.glob(str(p) + '/*.json.gz.part*')))
        return json.loads(gzip.decompress(data))
    return json.load(gzip.open(str(p) + '.json.gz', 'rt', encoding='utf-8'))
def child(N, node, w):
    t = node['t'] - 1 if node['t'] > 0 else 0
    for uu in (sorted(set(node['used']) | {w}), sorted(node['used'])):
        k = f"{w[-1]}|{t}|{','.join(uu)}"
        if k in N:
            return k
    return None
def follow(n, path):
    d = load(n); N = d['nodes']; k = d['root']
    for w in path:
        nd = N[k]
        k = nd['child'] if nd['v'] == 'W' and nd.get('word') == w and nd.get('child') else child(N, nd, w)
    return N, k
def lnode(N, k):
    """지는 자리: 낼 수 있는 모든 수와 상대의 받아치는 수"""
    nd = N[k]; out = []
    for w in nd['words']:
        c = child(N, nd, w); cn = N[c] if c else {}
        out.append([w, cn.get('word') or ''])
    return {'x': nd['x'], 't': nd['t'], 'moves': out}

g = Graph()
def starts(s):
    return sorted(g.firsts(s)) if hasattr(g, 'firsts') else []
D = {}
D['cont'] = {s: g.cont(s) for s in '죄칩닥샷션꾼슨튠틀톱급핀때'}
D['words'] = {s: [w for w in g.words if w[0] == s] for s in '샷션꾼슨'}
D['tune'] = [w for w in g.words if w[0] == '튠']
# 보호막 2: 받은 쪽 96가지
d2 = load(2); N2 = d2['nodes']; D['joe2'] = N2[d2['root']]['words']
# 보호막 3: 칩@1 14가지(보호막 0 판정 잎이라 받아치는 수 없음)
N, k = follow(3, ['죄칩']); D['chip1'] = lnode(N, k)
N, k = follow(6, ['죄칩']); D['chip4'] = lnode(N, k)
N, k = follow(7, ['죄칩', '칩샷']); D['shot4'] = lnode(N, k)
N, k = follow(8, ['죄의밑바닥']); D['dak6'] = lnode(N, k)
N, k = follow(8, ['죄의밑바닥', '닥터두리틀', '틀톱']); D['top4'] = lnode(N, k)
N, k = follow(8, ['죄의밑바닥', '닥터두리틀', '틀톱', '톱스핀', '핀급']); D['geup2'] = lnode(N, k)
N, k = follow(10, ['죄의밑바닥', '닥터두리틀', '틀려도괜찮아어때']); D['ttae6'] = lnode(N, k)
N, k = follow(12, ['죄칩']); D['chip10'] = lnode(N, k)
d7 = load(7); N7 = d7['nodes']; D['joe6'] = N7[d7['root']]['words']
json.dump(D, open(HERE / 'data_joe.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: (len(v['moves']) if isinstance(v, dict) and 'moves' in v else (len(v) if isinstance(v, list) else v)) for k, v in D.items()})
print('cont', D['cont']); print('words', D['words']); print('튠', D['tune'])
