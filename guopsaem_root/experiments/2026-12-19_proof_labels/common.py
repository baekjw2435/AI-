import json, gzip, hashlib, sys
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/tools')
from verify_v3 import ModelV3
import solve_common as sc
GT = Path('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_testset_v1')
DIC = GT / 'words_2942.txt'; NW = 2942
M = ModelV3(DIC.read_bytes(), NW)
GW = {}
for w in sorted(M.words):
    GW.setdefault(M.word_group(w), []).append(w)
def load_proof(p):
    with gzip.open(p, 'rt') as f:
        hdr = json.loads(f.readline()); nodes = [json.loads(l) for l in f]
    return hdr, nodes
def state_of(pos):
    v, cnt, used = M.position(pos)
    S, st = M.normalize(v, cnt)
    return v, cnt, used, S, st
def skey(v, S):
    return hashlib.sha256(bytes([v >> 8, v & 255]) + S).hexdigest()
def word_for(g, used):
    for w in GW[g]:
        if w not in used: return w
    return None
def write_case(d, pos, v, cnt, proof_lines, hdr_base):
    d.mkdir(parents=True, exist_ok=True)
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    inp = M.numeric_input(v, cnt); (d / 'in.txt').write_bytes(inp)
    h = dict(hdr_base); h['root'] = len(proof_lines) - 1; h['input_sha256'] = hashlib.sha256(inp).hexdigest()
    with gzip.open(d / 'proof.v4.gz', 'wt') as f:
        f.write(json.dumps({'format': 'route-proof-v4', 'groups': h['groups'], 'vertices': h['vertices'], 'root': h['root'], 'input_sha256': h['input_sha256']}, separators=(',', ':')) + '\n')
        for l in proof_lines: f.write(l + '\n')
def subproof(nodes, x):
    """nodes reachable from x, renumbered in original id order (children have smaller ids)."""
    seen = {x}; st = [x]
    while st:
        i = st.pop()
        for g, c in nodes[i]['m']:
            if c not in seen: seen.add(c); st.append(c)
    ids = sorted(seen); new = {o: n for n, o in enumerate(ids)}
    out = []
    for o in ids:
        nd = nodes[o]
        out.append(json.dumps({'id': new[o], 'r': nd['r'], 'm': [[g, new[c]] for g, c in nd['m']]}, separators=(',', ':')))
    return out
def verify(d, want, n=0):
    ok, r = sc.verify(DIC, NW, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt', want, n)
    return ok, {k: r.get(k) for k in ('verified', 'result_for_player_to_move', 'state_storage', 'proof_sha256', 'acceptance', 'exit_code', 'error')}
