import json, collections, sys
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
from pathlib import Path
L = Path('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_labels_v1')
I = [json.loads(l) for l in open(L / 'labels_v1.jsonl')]
F = collections.defaultdict(dict)
for l in open(L / 'features_v1.jsonl'):
    f = json.loads(l); F[f['item']][f['group']] = f
c = collections.Counter(); hard = []
for it in I:
    if not (it['n_W'] and it['n_L']): continue
    c['positions'] += 1
    W = [m for m in it['moves'] if m['value'] == 'W']; Lm = [m for m in it['moves'] if m['value'] == 'L']
    for w in W:
        for l in Lm:
            sw = F[it['id']][w['group']]['next_static'] != -1; sl = F[it['id']][l['group']]['next_static'] != -1
            k = 'both_static' if sw and sl else 'only_L_static' if sl else 'only_W_static' if sw else 'neither_static'
            c[k] += 1; c['pairs'] += 1
            if k == 'neither_static': hard.append((it['id'], it['vertex'], w['word'], l['word']))
print(dict(c)); print('neither-static pairs:', hard)
# position-level: non-static, >=2 legal options, value known
M = ModelV3((L.parent / '2026-12-19_testset_v1' / 'words_2942.txt').read_bytes(), 2942)
cnt = collections.Counter(); sel = []
for it in I:
    if it['position_value'] not in ('W', 'L') or it['legal_groups'] < 2: continue
    v, k, u = M.position(it['position']); S, st = M.normalize(v, k)
    if st != -1: cnt['static_' + it['position_value']] += 1; continue
    cnt[it['position_value']] += 1; sel.append(it['id'])
print('non-static, >=2 options, value known:', dict(cnt), len(sel))
json.dump(sel, open('b_positions.json', 'w'))
