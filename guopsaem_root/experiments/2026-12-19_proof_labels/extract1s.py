"""Level 1 for the supplementary set: next positions of every verified move (both kinds).
 root W (move was losing): proof root move -> standalone sub-proof; static next positions -> one-node certificates.
 root L (move was winning): proof moves -> standalone sub-proofs (each W); static ones -> one-node certificates;
   any other raw legal move -> L because the position itself is certified L."""
import json, time, sys
from multiprocessing import Pool
from common import *
SUPP = Path('/tmp/claude-0/s/277957607726/scratchpad/supp')
OUT = Path('l1s'); OUT.mkdir(exist_ok=True)
def run(r):
    pid, ci = r['position'], r['child']
    cdir = SUPP / 'run' / pid / f'{ci:02d}'
    cpos = json.loads((cdir / 'pos.json').read_text(encoding='utf-8'))
    hdr, nodes = load_proof(cdir / 'proof.v4.gz')
    root = nodes[-1]
    v, cnt, used, S, st = state_of(cpos)
    pm = {g: c for g, c in root['m']}
    moves = []
    for g in M.available[v]:
        if cnt[g] == 0: continue
        w = word_for(g, used)
        gpos = dict(cpos); gpos['history'] = list(cpos['history']) + [w]
        gv, gcnt, gused, GS, gst = state_of(gpos)
        rec = {'group': g, 'word': w, 'words': [x for x in GW[g] if x not in used][:5], 'next': M.names[gv], 'static': gst,
               'proof_root_move': g in pm, 'best_group': g == r['solver'].get('best_group')}
        d = OUT / pid / f'{ci:02d}' / f'g{g}'
        lines = None; want = None
        if gst != -1:
            lines = [json.dumps({'id': 0, 'r': 'W' if gst == 1 else 'L', 'm': []}, separators=(',', ':'))]; want = 'W' if gst == 1 else 'L'
            rec['how'] = 'static'
        elif g in pm:
            cv, CS, cst = M.child(v, S, g)
            rec['identity'] = (cv == gv and CS == GS)
            if rec['identity']:
                lines = subproof(nodes, pm[g]); want = nodes[pm[g]]['r']; rec['how'] = 'subproof'
        if lines is None:
            if root['r'] == 'L':
                rec.update({'status': 'verified', 'how': 'position_certificate_L', 'move_value': 'L'})
            else:
                rec['status'] = 'unknown'
            moves.append(rec); continue
        write_case(d, gpos, gv, gcnt, lines, hdr)
        t0 = time.time(); ok, vr = verify(d, want, len(lines))
        rec.update({'status': 'verified' if ok else 'verify_rejected', 'verify': vr, 'verify_wall': round(time.time() - t0, 3),
                    'proof_nodes': len(lines), 'result_next': want, 'move_value': ('W' if want == 'L' else 'L') if ok else None})
        moves.append(rec)
    rm = root['m'][0][0] if root['r'] == 'W' and root['m'] else None
    return {'position': pid, 'child': ci, 'c_words': r['words'], 'c_vertex': M.names[v], 'c_static': st, 'c_value': root['r'],
            'proof_sha256': r['verify']['proof_sha256'], 'root_move': rm, 'best_group': r['solver'].get('best_group'),
            'root_move_eq_best': (rm == r['solver'].get('best_group')) if rm is not None else None, 'moves': moves}
if __name__ == '__main__':
    J = [json.loads(l) for l in open(SUPP / 'results.jsonl', encoding='utf-8')]
    J = [r for r in J if r['status'] == 'verified']
    with Pool(3) as p, open('level1_supp.jsonl', 'w', encoding='utf-8') as f:
        for res in p.imap(run, J):
            f.write(json.dumps(res, ensure_ascii=False) + '\n'); f.flush()
    import collections
    L = [json.loads(l) for l in open('level1_supp.jsonl')]
    print('records', len(L), collections.Counter((m['status'], m.get('move_value'), m.get('how')) for r in L for m in r['moves']))
    print('root move == best_group', collections.Counter(r['root_move_eq_best'] for r in L), 'rejected', sum(m['status'] == 'verify_rejected' for r in L for m in r['moves']))
