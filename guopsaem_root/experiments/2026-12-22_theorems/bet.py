"""Why does 벳 flip 면?  Follow the forced line 면벨벳 -> 벳탁 / 벳짚 in the small lists, inside the full list's words."""
from flips_syllables import *
FULL = (R / 'site/words_2948.txt').read_text().split()
for s in '벳벚짚넬잎': print(s, 'from:', [w for w in FULL if w[0] == s], '| into:', [w for w in FULL if w[-1] == s])
def fl(K): K = set(K); return [w for w in FULL if w[-1] in K and (w[0] in K or any(conv(x) == w[0] for x in K))]
def after(W, hist):
    m = ModelV3('\n'.join(sorted(W)).encode(), 0); v, c, _ = m.position({'initial_syllable': '면', 'history': hist}); core, st = m.normalize(v, c)
    if st != -1: return 'LW'[st] + '(static)'
    p = f'/tmp/claude-0/s/277957607726/scratchpad/growth/bet_{os.getpid()}.txt'; open(p, 'wb').write(m.numeric_input(v, c))
    r = subprocess.run(['/home/user/AI-/.work/fast/solver_v6', p, '--seconds', '12', '--tt-mb', '512', '--threads', '1', '--init', '3', '--eps', '0.5'], capture_output=True, text=True); return json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1])['result']
def job4(a):
    k, add = a; W = fl(grow.order[:k] + add); H = lambda h: after(W, h) if all(w in W for w in h) else '-'
    return k, add, len(W), {'면': H([]), '면벨벳': H(['면벨벳']), '면벨벳 벳탁': H(['면벨벳', '벳탁']), '면벨벳 벳짚': H(['면벨벳', '벳짚']), '면벚': H(['면벚']), '면벚 벚꽃잎': H(['면벚', '벚꽃잎'])}
if __name__ == '__main__':
    J = [(k, a) for k in (20, 24) for a in ([], ['벳'], ['벳', '짚'], ['벚'], ['벚', '잎'], ['벳', '짚', '벚', '잎'])]
    with Pool(3) as p:
        for r in p.imap(job4, J): print(*r, flush=True)
