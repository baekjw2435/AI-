"""Why do answers stay the same when the list grows?  Everything is stated inside the FULL 2,948-word list:
a small list = the full list with all other words already used.  So a theorem from the small list says exactly which words
of the full list must be gone ("absent"); it can then be tested on any larger list without guessing."""
import json, subprocess, sys, tempfile, os
from multiprocessing import Pool
from theorems import *
sys.path.insert(0, '/tmp/claude-0/s/277957607726/scratchpad/growth'); import grow
FULL = R / 'site' / 'words_2948.txt'; M = ModelV3(FULL.read_bytes(), 2948); X0 = Extractor(M); S = set(M.words)
SUB = {k: [w for w in grow.sub(k) if w in S] for k in (16, 20, 24, 28, 32)}; SUB[99] = list(M.words)
def counts(k):
    c = bytearray(len(M.edges))
    for w in SUB[k]: c[M.word_group(w)] += 1
    return bytes(c)
def job(a):
    k, s = a; v = M.vertex_of(s); c = counts(k); X = Extractor(M); red = X.reduced(c)
    pos = {'initial_syllable': s, 'history': [], 'initial_used_words': sorted(S - set(SUB[k]))}
    with tempfile.TemporaryDirectory() as d:
        json.dump(pos, open(d + '/p', 'w')); open(d + '/i', 'wb').write(M.numeric_input(v, c))
        subprocess.run(['/home/user/AI-/.work/fast/solver_v6', d + '/i', '--seconds', '5', '--tt-mb', '256', '--threads', '1', '--init', '3', '--eps', '0.5', '--proof', d + '/z.gz', '--proof-format', 'v4'], capture_output=True)
        if not os.path.exists(d + '/z.gz'): return dict(k=k, s=s, value='?')
        q = subprocess.run([sys.executable, str(R / 'verifier_v4/verify_v4.py'), '--dictionary', str(FULL), '--expected-word-count', '2948', '--position', d + '/p', '--proof', d + '/z.gz', '--input', d + '/i'], capture_output=True, text=True)
        a = json.loads(q.stdout); assert q.returncode == 0 and a['verified'] and a['state_storage'] == 'deflate-exact', a
        nodes = load_cert(d + '/z.gz')
    G = X.prove(v, red, int(nodes[-1][0]), len(nodes) - 1, lambda n, v, c: nodes[n][1]); assert X.holds(G, red)
    br = {}
    for K in SUB:
        if K > k:
            r = X.reduced(counts(K)); bad = [g for g, (lo, hi) in G if not lo <= r[g] <= hi]
            br[len(SUB[K])] = [w for g in bad for w in M.words if M.word_group(w) == g and w in SUB[K]][:6] + ([f'... {len(bad)} groups'] if len(bad) > 3 else [])
    names = lambda f: [next(w for w in SUB[k] if M.word_group(w) == g) for g, (lo, hi) in G if f(lo)]
    return dict(k=k, words=len(SUB[k]), s=s, value=a['result_for_player_to_move'], nodes=len(nodes), lemmas=X.made, need=sum(lo > 0 for _, (lo, hi) in G), absent=sum(lo == 0 for _, (lo, hi) in G), need_words=names(lambda lo: lo > 0), broken=br)
if __name__ == '__main__':
    print({k: len(v) for k, v in SUB.items()}, 'dropped (not in the full list)', [w for w in grow.sub(32) if w not in S])
    with Pool(3) as p: out = p.map(job, [(k, s) for k in (16, 20, 24, 28) for s in grow.order[:16]], chunksize=1)
    json.dump(out, open('transfer.json', 'w'), ensure_ascii=False, indent=0)
    for r in out:
        if r['value'] == '?': print(r['k'], r['s'], 'not solved in 5 s'); continue
        print(r['words'], r['s'], r['value'], 'nodes', r['nodes'], 'lemmas', r['lemmas'], 'need', r['need'], 'absent', r['absent'], '|', {K: ('HOLDS' if not b else b) for K, b in r['broken'].items() if K < 2948}, '| full: ', r['broken'].get(2948, ['HOLDS'])[-1:] )
    print('면 60:', out[0]['need_words'])
