import json, sys, collections, statistics
from pathlib import Path
R = [json.loads(l) for l in open(sys.argv[1])]
OUT = Path(sys.argv[2])
VARS = sorted({r['variant'] for r in R})
res = {}
newly = collections.defaultdict(set)
for v in VARS:
    rs = [r for r in R if r['variant'] == v]
    c = collections.Counter()
    t = collections.defaultdict(list)
    for r in rs:
        s = r['summary'] or {}
        t['search_seconds'].append(s.get('search_seconds', 0))
        t['tt_alloc_seconds'].append(s.get('tt_alloc_seconds', 0))
        t['emit_seconds'].append(s.get('emit_seconds', 0))
        t['verify_seconds'].append(r['verify_wall'])
        t['solver_wall'].append(r['solver_wall'])
        t['total_wall'].append(r['solver_wall'] + r['verify_wall'])
        c['exit_nonzero'] += r['exit'] != 0
        c['extra_solver_groups'] += len(r['extra_solver_groups'])
        posval = None
        mv = r['moves']
        for m in mv:
            c['moves'] += 1
            c['gt_' + m['gt']] += 1
            if not m['in_solver']:
                c['not_in_solver'] += 1; continue
            if m.get('result') in ('win', 'loss'):
                kind = 'static' if m.get('stat', -1) != -1 else 'search'
                c['solved_' + kind] += 1
                if m.get('proof_error'): c['proof_error'] += 1
                if 'verified' in m:
                    c['verified_' + kind] += m['verified']
                    c['verify_failed'] += not m['verified']
                else:
                    c['no_proof_' + kind] += 1
                if m['gt'] in ('W', 'L'):
                    c['known_recovered'] += 1
                    if m['gt'] != m['move_value']: c['conflict'] += 1
                    if m.get('verified') and kind == 'search': c['known_recovered_search_verified'] += 1
                elif m.get('verified'):
                    c['new_' + kind + '_' + m['move_value']] += 1
                    newly[(r['position'], m['g'], m['move_value'])].add(v)
        vals = [m.get('move_value') if m.get('verified') else None for m in mv]
        if 'W' in vals: c['pos_value_W'] += 1
        elif all(x == 'L' for x in vals): c['pos_value_L'] += 1
        if all(x is not None for x in vals): c['pos_fully_classified'] += 1
    def st(a):
        return {'sum': round(sum(a), 3), 'median': round(statistics.median(a), 3), 'max': round(max(a), 3)}
    res[v] = {'counts': dict(c), 'time_per_position': {k: st(a) for k, a in t.items()}, 'positions': len(rs)}
# known moves recovered by search per variant, per source
by_src = {}
for v in VARS:
    cc = collections.Counter()
    for r in R:
        if r['variant'] != v: continue
        src = r['position'].split(':')[0]
        for m in r['moves']:
            if m.get('verified') and m.get('stat', -1) == -1: cc[src + '_search_verified'] += 1
            if m.get('verified') and m.get('stat', -1) != -1: cc[src + '_static_verified'] += 1
    by_src[v] = dict(cc)
res['_by_source'] = by_src
res['_newly_confirmed'] = [{'position': p, 'group': g, 'move_value': mv, 'variants': sorted(vs)} for (p, g, mv), vs in sorted(newly.items())]
json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
for v in VARS:
    c = res[v]['counts']; tp = res[v]['time_per_position']
    print(v, {k: c.get(k, 0) for k in ('moves', 'not_in_solver', 'solved_static', 'solved_search', 'verified_static', 'verified_search', 'verify_failed', 'proof_error', 'no_proof_search', 'conflict', 'known_recovered', 'known_recovered_search_verified', 'new_search_W', 'new_search_L', 'new_static_L', 'new_static_W', 'pos_value_W', 'pos_value_L', 'pos_fully_classified', 'exit_nonzero', 'extra_solver_groups')})
    print('   ', {k: (x['median'], x['max'], x['sum']) for k, x in tp.items()})
print(by_src)
print('newly confirmed (union):', len(res['_newly_confirmed']), collections.Counter(x['move_value'] for x in res['_newly_confirmed']))
