"""Is the pn/dn lean of an unfinished search a hint?  149-word list, answers known: stop the search early and compare the lean with the truth.  Then the 175-word list."""
import sys, json, subprocess; sys.path.insert(0, '/tmp/claude-0/s/277957607726/scratchpad/growth')
import grow; from multiprocessing import Pool
from theorems import ModelV3
T = {r['s']: r['value'] for r in json.load(open('transfer.json')) if r['k'] == 28}; T['둑'] = 'W'   # 둑: solver only
G = '/tmp/claude-0/s/277957607726/scratchpad/growth/'
def job(a):
    k, s, n = a; W = grow.sub(k); m = ModelV3(('\n'.join(W) + '\n').encode(), len(W)); v, c, _ = m.position({'initial_syllable': s, 'history': []}); core, st = m.normalize(v, c)
    if st != -1: return a, None
    f = G + f'lean_{k}_{s}.txt'; open(f, 'wb').write(m.numeric_input(v, c))
    r = subprocess.run(['/home/user/AI-/.work/fast/solver_v6', f, '--nodes', str(n), '--seconds', '8', '--tt-mb', '512', '--threads', '1', '--init', '3', '--eps', '0.5'], capture_output=True, text=True)
    j = json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1]); return a, (j['result'], j.get('root_pn', j.get('pn')), j.get('root_dn', j.get('dn')))
if __name__ == '__main__':
    S = grow.order[:16]
    with Pool(3) as p: O = dict(p.map(job, [(28, s, n) for s in S for n in (3000, 10000, 30000, 100000)] + [(32, s, 5000000) for s in S], chunksize=1))
    for n in (3000, 10000, 30000, 100000):
        q = [(s, O[28, s, n]) for s in S if O[28, s, n] and O[28, s, n][0] == 'unknown' and O[28, s, n][1] is not None]
        print(n, 'visits, unfinished:', len(q), 'lean agrees with the truth:', sum(('W' if a < b else 'L') == T[s] for s, (r, a, b) in q), [(s, T[s], a, b) for s, (r, a, b) in q])
    print('175 words:', [(s, O[32, s, 5000000]) for s in S])
