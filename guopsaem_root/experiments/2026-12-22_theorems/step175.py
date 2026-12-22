"""149 words -> 175 words adds 칭, 궤, 척, 벚.  Which of them moves the answer or the lean of 면?"""
import sys, json, subprocess; sys.path.insert(0, '/tmp/claude-0/s/277957607726/scratchpad/growth')
import grow; from flips_syllables import lst, ModelV3; from multiprocessing import Pool
def job(a):
    add, hist = a; W = lst(grow.order[:28] + list(add)); m = ModelV3('\n'.join(W).encode(), 0)
    if any(h not in W for h in hist): return a, len(W), '-'
    v, c, _ = m.position({'initial_syllable': '면', 'history': list(hist)}); core, st = m.normalize(v, c)
    if st != -1: return a, len(W), 'LW'[st]
    f = f'/tmp/claude-0/s/277957607726/scratchpad/growth/st_{"".join(add)}_{"".join(hist)}.txt'; open(f, 'wb').write(m.numeric_input(v, c))
    r = subprocess.run(['/home/user/AI-/.work/fast/solver_v6', f, '--seconds', '16', '--tt-mb', '1024', '--threads', '1', '--init', '3', '--eps', '0.5'], capture_output=True, text=True)
    j = json.loads([l for l in r.stdout.splitlines() if l.startswith('{"result')][-1]); return a, len(W), (j['result'], j.get('root_pn', j.get('pn')), j.get('root_dn', j.get('dn')), round(j['seconds'], 1))
if __name__ == '__main__':
    J = [((x,), ()) for x in '칭궤척벚'] + [(tuple('칭궤척벚'), (w,)) for w in ('면대칭', '면벚', '면회객', '면겅', '면사포구름', '면역첩')]
    with Pool(3) as p:
        for r in p.imap(job, J): print(*r, flush=True)
