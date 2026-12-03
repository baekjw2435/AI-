#!/usr/bin/env python3
"""3강(템과 턴 보호막전) 장면 데이터: ~템·~턴 보호막 증명서(examples/tem, examples/teon)와 전체 사전에서 화면에 쓸 단어 목록을 뽑는다.
usage: python3 eoinjeong_root/lecture/lecture3/extract_l3.py   → data_l3.json
"""
import gzip, glob, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SH = HERE.parent.parent / 'shield'
sys.path.insert(0, str(SH))
from shield_core import Graph  # noqa: E402

def load(folder, syl, n):
    p = SH / 'examples' / folder / f'present_{syl}_{n}'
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
def follow(folder, syl, n, path):
    d = load(folder, syl, n); N = d['nodes']; k = d['root']
    for w in path:
        nd = N[k]
        k = nd['child'] if nd['v'] == 'W' and nd.get('word') == w and nd.get('child') else child(N, nd, w)
        assert k, (syl, n, path, w)
    return N, k
def lnode(N, k):
    """지는 자리: 낼 수 있는 모든 수와 상대의 받아치는 수"""
    nd = N[k]; out = []
    assert nd['v'] == 'L', (k, nd['v'])
    for w in nd['words']:
        c = child(N, nd, w); cn = N[c] if c else {}
        out.append([w, cn.get('word') or ''])
    return {'x': nd['x'], 't': nd['t'], 'moves': out}

g = Graph()
D = {}
D['cont'] = {s: g.cont(s) for s in '템턴펠딘슨츠쟁틀톱슛핀급꾼것렁즌션럽긋콕른득임불루블클누'}
D['words'] = {s: sorted(w for w in g.words if w[0] == s) for s in '딘턴'}
D['din2'] = lnode(*follow('tem', '템', 5, ['템펠', '펠라르고니딘']))
D['tsu3'] = lnode(*follow('tem', '템', 7, ['템펠', '펠라르고니딘', '딘쿤츠']))
D['din3'] = lnode(*follow('tem', '템', 8, ['템펠', '펠라르고니딘', '딘딘', '딘딘은딘딘']))
D['jaeng6'] = lnode(*follow('tem', '템', 9, ['템펠', '펠로폰네소스전쟁']))
D['shoot4'] = lnode(*follow('teon', '턴', 6, ['턴어라운드점프슛']))
D['tem7'] = lnode(*follow('teon', '턴', 9, ['턴키시스템']))
D['pel4'] = lnode(*follow('tem', '템', 6, ['템펠']))
json.dump(D, open(HERE / 'data_l3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: (f"{v['x']}@{v['t']} {len(v['moves'])}" if isinstance(v, dict) and 'moves' in v else v) for k, v in D.items() if k != 'cont'})
print('cont', D['cont'])
