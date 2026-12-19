"""Level 2: proof-internal positions (depth 2..DMAX below each losing move's child C).
Each node's position is rebuilt as a real position (C's history + one word per move on a shortest path),
kept only if its normalized state is byte-identical to the proof's state there, and then re-checked on its
own: the sub-proof rooted at that node is a standalone certificate verified by verify_v4 (all acceptance
conditions). At W nodes, other moves whose next position is statically decided get one-node certificates."""
import json, time, functools
from multiprocessing import Pool
from common import *
DMAX = 8
BASE = Path(sys.argv[1]); RUNS = Path(sys.argv[2]); TAG = sys.argv[3]; OUT = Path(sys.argv[4]); OUT.mkdir(exist_ok=True)
@functools.lru_cache(maxsize=4)
def proof(p):
    return load_proof(p)
def enumerate_nodes():
    R = [json.loads(l) for l in open(BASE / 'results.jsonl', encoding='utf-8')]
    U = {}; stats = {'nodes': 0, 'identity_fail': 0}
    seen_proof = {}
    for r in R:
        if r['status'] != 'verified': continue
        sha = r['verify']['proof_sha256']
        origin = f"{TAG}:{r['position']}/{r['child']:02d}"
        if sha in seen_proof:
            for k in seen_proof[sha]: U[k]['origins'].add(origin)
            continue
        cdir = RUNS / r['position'] / f"{r['child']:02d}"
        pf = str(cdir / 'proof.v4.gz'); hdr, nodes = proof(pf)
        cpos = json.loads((cdir / 'pos.json').read_text(encoding='utf-8'))
        v, cnt, used, S, st = state_of(cpos)
        root = len(nodes) - 1
        info = {root: (0, list(cpos['history']), set(used), v, S)}
        q = [root]; keys = []
        for i in q:
            d, hist, usd, cv, CS = info[i]
            if d >= DMAX: continue
            for g, c in nodes[i]['m']:
                if c in info: continue
                w = word_for(g, usd)
                nv, NS, nst = M.child(cv, CS, g)
                info[c] = (d + 1, hist + [w], usd | {w}, nv, NS); q.append(c)
                if d + 1 < 2: continue
                stats['nodes'] += 1
                pos = dict(cpos); pos['history'] = hist + [w]
                gv, gcnt, gused, GS, gst = state_of(pos)
                if not (gv == nv and GS == NS):
                    stats['identity_fail'] += 1; continue
                k = skey(nv, NS)
                if k not in U:
                    U[k] = {'key': k, 'proof': pf, 'node': c, 'r': nodes[c]['r'], 'depth': d + 1, 'pos': pos,
                            'vertex': M.names[nv], 'static': gst, 'origins': set()}
                U[k]['origins'].add(origin); keys.append(k)
        seen_proof[sha] = keys
    return U, stats
def run(u):
    hdr, nodes = proof(u['proof'])
    pos = u['pos']; v, cnt, used, S, st = state_of(pos)
    d = OUT / u['key'][:16]
    lines = subproof(nodes, u['node'])
    write_case(d, pos, v, cnt, lines, hdr)
    t0 = time.time(); ok, vr = verify(d, u['r'], len(lines))
    rec = {k: u[k] for k in ('key', 'r', 'depth', 'vertex', 'static')}
    rec.update({'origins': sorted(u['origins']), 'pos': pos, 'status': 'verified' if ok else 'verify_rejected',
                'verify': vr, 'verify_wall': round(time.time() - t0, 3), 'proof_nodes': len(lines)})
    moves = []
    pm = {g for g, c in nodes[u['node']]['m']}
    for g in M.available[v]:
        if cnt[g] == 0: continue
        w = word_for(g, used)
        m = {'group': g, 'word': w, 'in_proof': g in pm}
        if g in pm and ok:
            m['move_value'] = 'W' if u['r'] == 'W' else 'L'; m['how'] = 'node_certificate'
        else:
            gpos = dict(pos); gpos['history'] = list(pos['history']) + [w]
            gv, gcnt, gused, GS, gst = state_of(gpos)
            if gst != -1:
                dd = d / f'g{g}'
                write_case(dd, gpos, gv, gcnt, [json.dumps({'id': 0, 'r': 'W' if gst == 1 else 'L', 'm': []}, separators=(',', ':'))], hdr)
                ok2, vr2 = verify(dd, 'W' if gst == 1 else 'L', 1)
                m['how'] = 'static'; m['verified'] = ok2
                if ok2: m['move_value'] = 'L' if gst == 1 else 'W'
        moves.append(m)
    rec['moves'] = moves
    return rec
if __name__ == '__main__':
    t0 = time.time()
    U, stats = enumerate_nodes()
    print('enumerated', stats, 'unique states', len(U), round(time.time() - t0, 1), 's', flush=True)
    items = sorted(U.values(), key=lambda u: (u['proof'], u['node']))
    with Pool(3) as p, open(sys.argv[5], 'w', encoding='utf-8') as f:
        n = 0
        for rec in p.imap_unordered(run, items):
            f.write(json.dumps(rec, ensure_ascii=False) + '\n'); f.flush(); n += 1
            if n % 100 == 0: print(n, round(time.time() - t0), 's', flush=True)
    print('done', round(time.time() - t0, 1), 's')
