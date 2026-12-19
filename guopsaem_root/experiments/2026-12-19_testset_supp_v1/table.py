#!/usr/bin/env python3
"""results.jsonl -> table.tsv (one row per legal move group). value: L = 확정 패배 수(검증 통과),
W = 확정 승리 수, ? = 미확정(60초 안에 못 풂). pn/dn은 미확정 수의 참고값일 뿐 승패가 아님."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
T = {p['id']: p for p in json.load(open(H / 'testset_supp_v1.json', encoding='utf-8'))}
rows = ['\t'.join(['position', 'bin', 'ply', 'syllable', 'core_words', 'child', 'words', 'next', 'value', 'status',
                   'search_s', 'emit_s', 'verify_s', 'proof_nodes', 'mid_calls', 'ref_pn', 'ref_dn'])]
for l in open(H / 'results.jsonl', encoding='utf-8'):
    r = json.loads(l); s = r.get('solver', {}); p = T[r['position']]
    ok = r['status'] == 'verified'
    val = ('L' if s['result'] == 'win' else 'W') if ok else '?'
    rows.append('\t'.join(map(str, [r['position'], p['bin'], p['ply'], p['syllable'], p['core_words'], r['child'],
        '/'.join(r['words'][:3]) + ('…' if len(r['words']) > 3 else ''), r['target'], val, r['status'],
        round(s.get('seconds', 0), 3), round(s.get('emit_seconds', 0), 3) if ok else '',
        r.get('verify_wall', '') if ok else '', s.get('proof_nodes', '') if ok else '', s.get('mid_calls', ''),
        '' if ok else s.get('pn', ''), '' if ok else s.get('dn', '')])))
(H / 'table.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
print(len(rows) - 1, 'rows')
