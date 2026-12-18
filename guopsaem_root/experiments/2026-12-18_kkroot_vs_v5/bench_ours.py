"""Our solver_v5 on every start syllable of a word list (basic position, no word used), search only.
usage: bench_ours.py WORDS SECONDS TT_MB OUT.tsv [SYL,SYL,...]"""
import json, subprocess, sys, time
sys.path.insert(0, '/home/user/AI-/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
words, secs, ttmb, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
data = open(words, 'rb').read()
m = ModelV3(data, 0)
syls = sys.argv[5].split(',') if len(sys.argv) > 5 else sorted(m.starts)
done = set()
try:
    for l in open(out, encoding='utf-8'): done.add(l.split('\t')[0])
except FileNotFoundError: pass
for s in syls:
    if s in done: continue
    cur, cnt, _ = m.position({'initial_syllable': s, 'history': []})
    core, st = m.normalize(cur, cnt)
    if st != -1:
        row = [s, 'WIN' if st == 1 else 'LOSS', '0', '0', 'static']
    else:
        open('/home/user/AI-/.work/bench/in_ours.txt', 'wb').write(m.numeric_input(cur, cnt))
        t0 = time.time()
        r = subprocess.run(['/home/user/AI-/.work/measure/solver_v5', '/home/user/AI-/.work/bench/in_ours.txt', '--seconds', str(secs),
                            '--tt-mb', ttmb, '--threads', '1'], capture_output=True, text=True)
        j = json.loads(r.stdout.strip().split('\n')[-1])
        res = {'win': 'WIN', 'loss': 'LOSS'}.get(j['result'], 'UNKNOWN')
        row = [s, res, str(j['mid_calls']), str(round(j['seconds'] * 1000)), str(round((time.time() - t0) * 1000))]
    open(out, 'a', encoding='utf-8').write('\t'.join(row) + '\n')
    print('\t'.join(row), flush=True)
