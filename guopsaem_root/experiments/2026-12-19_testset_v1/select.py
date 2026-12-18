import json, random, sys, hashlib
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
M = ModelV3(Path('words_2942.txt').read_bytes(), 2942)
C = json.load(open('candidates.json'))
def phase(c): return 'early' if c['ply'] < 6 else 'mid' if c['ply'] < 20 else 'late'
rng = random.Random(20261219)
C.sort(key=lambda c: c['input_sha256'])
by = {p: [c for c in C if phase(c) == p] for p in ('early', 'mid', 'late')}
for p in by: rng.shuffle(by[p])
# draw up to 12 per phase, one position per match overall, phases interleaved
picked = {p: [] for p in by}; usedm = set(); idx = {p: 0 for p in by}
while any(len(picked[p]) < 12 for p in by):
    for p in ('early', 'mid', 'late'):
        if len(picked[p]) >= 12: continue
        while idx[p] < len(by[p]) and by[p][idx[p]]['match_id'] in usedm: idx[p] += 1
        c = by[p][idx[p]]; idx[p] += 1
        usedm.add(c['match_id']); picked[p].append(c)
BUDGET = int(sys.argv[1])
k = 12
while sum(c['legal_groups'] for p in by for c in picked[p][:k]) > BUDGET: k -= 1
sel = [c for p in ('early', 'mid', 'late') for c in picked[p][:k]]
out = []
for n, c in enumerate(sel):
    c = dict(c); c['phase'] = phase(c); c['id'] = f"{c['phase'][0].upper()}{n % k + 1:02d}"
    pos = c['position']
    v, cnt, used = M.position(pos)
    kids = []
    for g in M.available[v]:
        if not cnt[g]: continue
        ws = sorted(w for w, gk in M.word_group_key.items() if M.group[gk] == g and w not in used)
        kids.append({'group': g, 'words': ws, 'target': M.names[M.edges[g][1]]})
    c['children'] = kids
    out.append(c)
print('per phase', k, 'positions', len(out), 'children', sum(len(c['children']) for c in out))
for c in out: print(c['id'], c['match_id'][:8], 'ply', c['ply'], c['syllable'], 'core', c['core_words'], 'legal', c['legal_groups'], c['phrase_rule'])
Path('testset_v1.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
