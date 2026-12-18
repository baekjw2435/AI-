import json, collections, statistics
from pathlib import Path
T = {p['id']: p for p in json.loads(Path('testset_v1.json').read_text(encoding='utf-8'))}
R = [json.loads(l) for l in Path('results.jsonl').read_text(encoding='utf-8').splitlines()]
by = collections.defaultdict(list)
for r in R: by[r['position']].append(r)
rows = []; ph = collections.defaultdict(lambda: collections.Counter())
for pid, p in sorted(T.items(), key=lambda kv: ('EML'.index(kv[0][0]), kv[0])):
    rs = by.get(pid, [])
    c = collections.Counter(r['status'] for r in rs)
    W = [r for r in rs if r.get('move_value') == 'W']; L = [r for r in rs if r.get('move_value') == 'L']
    n = len(p['children'])
    if W: pv = 'W (승리수 확정)'
    elif len(L) == n: pv = 'L (모든 수 패 확정)'
    else: pv = '미정'
    rows.append({'id': pid, 'phase': p['phase'], 'ply': p['ply'], 'syllable': p['syllable'], 'core_words': p['core_words'],
                 'legal_groups': n, 'legal_words': p['legal_words'], 'computed': len(rs), 'win_moves': len(W), 'loss_moves': len(L),
                 'unknown': c['unknown'], 'not_run': c['not_run_time_limit'], 'rejected': c['verify_rejected'] + c['proof_failed'],
                 'position_value': pv, 'all_classified': len(W) + len(L) == n})
    for k in ('legal_groups',): ph[p['phase']][k] += n
    ph[p['phase']]['positions'] += 1
    ph[p['phase']]['decided'] += len(W) + len(L)
    ph[p['phase']]['unknown'] += c['unknown']; ph[p['phase']]['not_run'] += c['not_run_time_limit']
    ph[p['phase']]['rejected'] += c['verify_rejected'] + c['proof_failed']
    ph[p['phase']]['value_known'] += pv != '미정'; ph[p['phase']]['all_classified'] += len(W) + len(L) == n
ver = [r for r in R if r['status'] == 'verified']
tim = {'search_s': [r['solver']['seconds'] for r in ver], 'emit_s': [r['solver'].get('emit_seconds', 0) for r in ver],
       'verify_wall_s': [r['verify_wall'] for r in ver], 'proof_nodes': [r['solver'].get('proof_nodes', 0) for r in ver]}
def q(x): 
    x = sorted(x); return {'n': len(x), 'median': x[len(x)//2] if x else None, 'p90': x[int(len(x)*.9)] if x else None, 'max': x[-1] if x else None}
summary = {'positions': rows, 'by_phase': {k: dict(v) for k, v in ph.items()}, 'timing_verified': {k: q(v) for k, v in tim.items()},
           'statuses': dict(collections.Counter(r['status'] for r in R)), 'within_2s_search': sum(1 for r in ver if r['solver']['seconds'] <= 2)}
Path('summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding='utf-8')
for r in rows: print(r['id'], r['syllable'], 'ply', r['ply'], 'core', r['core_words'], 'legal', r['legal_groups'], 'W', r['win_moves'], 'L', r['loss_moves'], '?', r['unknown'], 'notrun', r['not_run'], 'rej', r['rejected'], r['position_value'], f"({r['computed']}/{r['legal_groups']})")
print(json.dumps(summary['by_phase'], ensure_ascii=False)); print(summary['statuses'], 'within2', summary['within_2s_search']); print(json.dumps(summary['timing_verified']))
