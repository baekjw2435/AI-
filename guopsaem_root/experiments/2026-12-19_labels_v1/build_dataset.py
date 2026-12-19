#!/usr/bin/env python3
"""Labelled positions for later study (2026-12-19). One record per position: every raw legal move with its value
for the player to move: 'W' (winning move), 'L' (losing move) or '?' (unknown). Only standalone certificates
accepted by verify_v4 count; '?' stays '?'. Values are in the root model (no FLOOD, no off-list words).
Sources: v1 (testset_v1 ground truth), supp (testset_supp_v1 ground truth), proof_l1 (next positions of the
47 losing moves, from their certificates), proof_l2 (positions inside those certificates).
family: union of items that share a proof or any position/next-position state; fold 0-4 by hash of the family."""
import json, sys, hashlib, collections
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
S = Path('/tmp/claude-0/s/277957607726/scratchpad')
GT = Path('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_testset_v1')
M = ModelV3((GT / 'words_2942.txt').read_bytes(), 2942)
def skey(pos):
    v, cnt, used = M.position(pos); S_, st = M.normalize(v, cnt)
    return hashlib.sha256(bytes([v >> 8, v & 255]) + S_).hexdigest(), v, cnt, used, st, S_
def child_pos(pos, w):
    p = dict(pos); p['history'] = list(pos.get('history', [])) + [w]; return p
items = []
SEEN = {}; DUP = collections.Counter()
def add(item_id, source, pos, moves, value, origin_links, extra=None):
    k, v, cnt, used, st, S_ = skey(pos)
    if source == 'proof_l2' and k in SEEN:
        DUP[source] += 1; return
    SEEN.setdefault(k, item_id)
    it = {'id': item_id, 'source': source, 'state': k, 'position': pos, 'vertex': M.names[v],
          'core_words': sum(S_) if st == -1 else 0, 'legal_groups': len(moves), 'position_value': value,
          'moves': moves, 'links': sorted(set(origin_links))}
    if extra: it.update(extra)
    n = collections.Counter(m['value'] for m in moves)
    it['n_W'], it['n_L'], it['n_unknown'] = n['W'], n['L'], n['?']
    it['fully_classified'] = n['?'] == 0
    items.append(it)
def from_testset(tag, tfile, rfile):
    T = json.load(open(tfile, encoding='utf-8')); R = {}
    if rfile.exists():
        for l in open(rfile, encoding='utf-8'):
            r = json.loads(l); R[(r['position'], r['child'])] = r
    for p in T:
        moves = []
        for ci, ch in enumerate(p['children']):
            r = R.get((p['id'], ci), {})
            val = r.get('move_value') if r.get('status') == 'verified' else None
            moves.append({'group': ch['group'], 'word': ch['words'][0], 'next': ch['target'], 'value': val or '?',
                          'status': r.get('status', 'not_run'), 'evidence': f"{tag}:{p['id']}/{ci:02d}" if val else None})
        vals = [m['value'] for m in moves]
        pv = 'W' if 'W' in vals else ('L' if all(x == 'L' for x in vals) else '?')
        add(f"{tag}:{p['id']}", tag, p['position'], moves, pv, [f"{tag}:{p['id']}"],
            {'ply': p['ply'], 'phase_or_bin': p.get('phase') or p.get('bin'), 'match_id': p['match_id'],
             'next_states': [skey(child_pos(p['position'], ch['words'][0]))[0] for ch in p['children']]})
from_testset('v1', GT / 'testset_v1.json', GT / 'results.jsonl')
SUPP = Path(sys.argv[1]) if len(sys.argv) > 1 else S / 'supp'
from_testset('supp', SUPP / 'testset_supp_v1.json', SUPP / 'results.jsonl')
# proof_l1: next positions of every verified move of v1 and supp (value from the original certificate)
for tag, lf, base in (('v1', S / 'ex/level1.jsonl', GT / 'ground_truth'), ('supp', S / 'ex/level1_supp.jsonl', SUPP / 'run')):
    for l in open(lf, encoding='utf-8'):
        r = json.loads(l)
        ref = f"{tag}:{r['position']}/{r['child']:02d}"
        cpos = json.loads((base / r['position'] / f"{r['child']:02d}" / 'pos.json').read_text(encoding='utf-8'))
        moves = [{'group': m['group'], 'word': m['word'], 'next': m['next'],
                  'value': m['move_value'] if m['status'] == 'verified' else '?', 'status': m['status'], 'how': m.get('how'),
                  'evidence': (f"proof_l1:{ref}/g{m['group']}" if m.get('how') != 'position_certificate_L' else f"{ref} (position certified L)") if m['status'] == 'verified' else None,
                  'proof_move': m['proof_root_move']} for m in r['moves']]
        add(f"proof_l1:{ref}", 'proof_l1', cpos, moves, r.get('c_value', 'W'), [f"{tag}:{r['position']}"], {'value_evidence': ref})
# proof_l2: positions inside those certificates; every one re-checked with its own sub-proof
for tag, lf in (('v1', S / 'ex/level2.jsonl'), ('supp', S / 'ex/level2_supp.jsonl')):
    for l in open(lf, encoding='utf-8'):
        r = json.loads(l)
        if r['status'] != 'verified': continue
        iid = f"proof_l2:{tag}:{r['key'][:16]}"
        moves = []
        for m in r['moves']:
            if m.get('move_value'): val, ev = m['move_value'], iid + ('' if m.get('how') == 'node_certificate' else f"/g{m['group']}")
            elif r['r'] == 'L': val, ev = 'L', iid + ' (position certified L, so every move loses)'
            else: val, ev = '?', None
            moves.append({'group': m['group'], 'word': m['word'], 'next': M.names[M.edges[m['group']][1]], 'value': val,
                          'evidence': ev, 'proof_move': m['in_proof']})
        links = [(o.split('/')[0] if ':' in o else 'v1:' + o.split('/')[0]) for o in r['origins']]
        add(iid, 'proof_l2', r['pos'], moves, r['r'], links, {'depth_below_move': r['depth'], 'proof_nodes': r['proof_nodes']})
# families: union-find over links and shared states (position state or next-position state)
par = {}
def f(x):
    par.setdefault(x, x)
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
def u(a, b): par[f(a)] = f(b)
for it in items:
    keys = ['item:' + it['id']] + it['links'] + ['state:' + it['state']] + ['state:' + k for k in it.get('next_states', [])]
    for k in keys[1:]: u(keys[0], k)
fam = collections.defaultdict(list)
for it in items: fam[f('item:' + it['id'])].append(it)
names = {}
for root, its in fam.items():
    tops = sorted({it['id'] for it in its if it['source'] in ('v1', 'supp')}) or sorted(it['id'] for it in its)
    names[root] = 'F:' + '+'.join(tops)
for it in items:
    it['family'] = names[f('item:' + it['id'])]
    it['fold'] = int(hashlib.sha256(('fold-2026-12-19|' + it['family']).encode()).hexdigest(), 16) % 5
    it.pop('next_states', None)
out = Path('labels_v1.jsonl')
with open(out, 'w', encoding='utf-8') as fo:
    for it in items: fo.write(json.dumps(it, ensure_ascii=False) + '\n')
# summary
by = collections.defaultdict(collections.Counter)
for it in items:
    c = by[it['source']]; c['positions'] += 1; c['moves'] += it['legal_groups']; c['W_moves'] += it['n_W']; c['L_moves'] += it['n_L']
    c['unknown_moves'] += it['n_unknown']; c['fully_classified'] += it['fully_classified']; c['value_' + it['position_value']] += 1
    c['mixed_WL'] += (it['n_W'] > 0 and it['n_L'] > 0)
print(json.dumps(by, ensure_ascii=False, indent=0))
fs = collections.Counter(it['family'] for it in items)
print('skipped proof_l2 duplicates of earlier items', dict(DUP))
print('families', len(fs), 'largest', fs.most_common(5))
print('folds', collections.Counter(it['fold'] for it in items))
