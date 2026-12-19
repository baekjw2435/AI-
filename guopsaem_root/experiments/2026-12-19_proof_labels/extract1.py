"""Level 1: for each verified losing move (child C), classify the opponent's moves at C.
 - the proof's root move g: sub-proof of the root's L child, re-checked as a standalone certificate for C+g;
 - every other legal move whose next position is statically decided: one-node certificate.
Every claim is a standalone certificate accepted by verify_v4 (all acceptance conditions)."""
import json, time
from multiprocessing import Pool
from common import *
OUT = Path('l1'); OUT.mkdir(exist_ok=True)
def jobs():
    R = [json.loads(l) for l in open(GT / 'results.jsonl', encoding='utf-8')]
    J = []
    for r in R:
        if r['status'] != 'verified': continue
        J.append(r)
    return J
def run(r):
    pid, ci = r['position'], r['child']
    cdir = GT / 'ground_truth' / pid / f'{ci:02d}'
    cpos = json.loads((cdir / 'pos.json').read_text(encoding='utf-8'))
    hdr, nodes = load_proof(cdir / 'proof.v4.gz')
    root = nodes[-1]
    v, cnt, used, S, st = state_of(cpos)
    rootmove = root['m'][0][0] if root['m'] else None
    moves = []
    for g in M.available[v]:
        if cnt[g] == 0: continue
        w = word_for(g, used)
        gpos = dict(cpos); gpos['history'] = list(cpos['history']) + [w]
        gv, gcnt, gused, GS, gst = state_of(gpos)
        rec = {'group': g, 'word': w, 'words': [x for x in GW[g] if x not in used][:5], 'next': M.names[gv], 'static': gst,
               'proof_root_move': g == rootmove, 'best_group': g == r['solver'].get('best_group')}
        d = OUT / pid / f'{ci:02d}' / f'g{g}'
        lines = None; want = None
        if gst != -1:
            lines = [json.dumps({'id': 0, 'r': 'W' if gst == 1 else 'L', 'm': []}, separators=(',', ':'))]; want = 'W' if gst == 1 else 'L'
            rec['how'] = 'static'
        elif g == rootmove:
            x = root['m'][0][1]
            # identity: the proof's child state must equal the standalone position's state
            cv, CS, cst = M.child(v, S, g)
            rec['identity'] = (cv == gv and CS == GS)
            if rec['identity']:
                lines = subproof(nodes, x); want = nodes[x]['r']
                rec['how'] = 'subproof'
        if lines is None:
            rec['status'] = 'unknown'; moves.append(rec); continue
        write_case(d, gpos, gv, gcnt, lines, hdr)
        t0 = time.time(); ok, vr = verify(d, want, len(lines))
        rec.update({'status': 'verified' if ok else 'verify_rejected', 'verify': vr, 'verify_wall': round(time.time() - t0, 3),
                    'proof_nodes': len(lines), 'result_next': want,
                    # value of the move for the player at C: next position lost for its mover -> winning move
                    'move_value': ('W' if want == 'L' else 'L') if ok else None})
        moves.append(rec)
    return {'position': pid, 'child': ci, 'c_words': r['words'], 'c_vertex': M.names[v], 'c_static': st,
            'proof_sha256': r['verify']['proof_sha256'], 'root_move': rootmove, 'best_group': r['solver'].get('best_group'),
            'root_move_eq_best': rootmove == r['solver'].get('best_group') if rootmove is not None else None, 'moves': moves}
if __name__ == '__main__':
    J = jobs()
    with Pool(3) as p, open('level1.jsonl', 'w', encoding='utf-8') as f:
        for res in p.imap(run, J):
            f.write(json.dumps(res, ensure_ascii=False) + '\n'); f.flush()
            ms = res['moves']
            print(res['position'], res['child'], res['c_words'][0], 'moves', len(ms), 'W', sum(m.get('move_value') == 'W' for m in ms), 'L', sum(m.get('move_value') == 'L' for m in ms), 'unk', sum(m['status'] == 'unknown' for m in ms), 'rej', sum(m['status'] == 'verify_rejected' for m in ms), flush=True)
