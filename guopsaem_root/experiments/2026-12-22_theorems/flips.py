"""Control for 'answers did not change from 60 to 149 words': how often do answers flip when words are removed at random?
Two controls: (a) delete a random share of the 125-word list; (b) nested lists that add the same words in a random order."""
import json, random, subprocess, sys, os, tempfile
from multiprocessing import Pool
from theorems import *
P = Path(__file__).parent / 'practice'; W24 = (P / 'words_k24.txt').read_text().split(); SY = '면 름 꾼 둑 락 꽝 쇄 형 균 슨 춤 겅 몽 틀 급 첩'.split()
def values(W):
    m = ModelV3('\n'.join(sorted(W)).encode(), 0); out = {}
    with tempfile.TemporaryDirectory() as d:
        for s in SY:
            try: v, c, _ = m.position({'initial_syllable': s, 'history': []})
            except Exception: out[s] = 'L'; continue            # nobody can play from it: the holder loses
            core, st = m.normalize(v, c)
            if st != -1: out[s] = 'LW'[st]; continue
            open(d + '/i', 'wb').write(m.numeric_input(v, c))
            r = subprocess.run(['/home/user/AI-/.work/fast/solver_v6', d + '/i', '--seconds', '3', '--tt-mb', '16', '--threads', '1', '--init', '3', '--eps', '0.5'], capture_output=True, text=True)
            j = json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1])['result']; out[s] = {'win': 'W', 'loss': 'L'}.get(j, '?')
    return out
def job(a):
    kind, x, seed = a; rng = random.Random(f'{a}'); W = W24[:]; rng.shuffle(W)
    return a, values(W[:round(len(W) * x)])
if __name__ == '__main__':
    base = values(W24); print('base', ''.join(base[s] for s in SY), SY)
    X = [.95, .9, .8, .63, .48]                      # .63 = 79 words, .48 = 60 words, the sizes of the nested lists
    with Pool(3) as p: R1 = p.map(job, [('random', x, i) for x in X for i in range(24)], chunksize=2)
    json.dump([[*a, v] for a, v in R1], open('flips.json', 'w'), ensure_ascii=False)
    for x in X:
        Q = [v for a, v in R1 if a[1] == x]; per = {s: sum(v[s] == base[s] for v in Q) for s in SY}; un = sum(v[s] == '?' for v in Q for s in SY)
        print(f'{round(125*x)} words kept: same answer {sum(per.values())}/{len(Q)*len(SY)} (unsolved {un}); lists with all 16 the same {sum(all(v[s]==base[s] for s in SY) for v in Q)}/{len(Q)}', per)
