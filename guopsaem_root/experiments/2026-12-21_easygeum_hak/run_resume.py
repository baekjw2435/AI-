"""Resumable 1-hour pass (after the 2026-12-21 01:2x KST container restart killed the first one, which had no checkpoints).
Same position and solver options as run.py; each job checkpoints its search state every 120 s (the 4,000,000 entries
with the most work, about 128 MB) and, when started again, loads it and searches only TOTAL - carried seconds, where
carried is the search time recorded inside the state file. Groups already in OUT are skipped, so the whole
driver can simply be started again after a restart. Certificates: verify_v4 with all acceptance conditions.
usage: run_resume.py TOTAL_SECONDS OUT.jsonl group ..."""
import json, sys, subprocess, time, os
from multiprocessing import Pool
from pathlib import Path
import run as R
sc = R.sc
WORK = Path('/tmp/claude-0/s/277957607726/scratchpad/easy/runs_resume')
TT = os.environ.get('TT_MB', '3072')

def job(a):
    g, total = a
    ws = R.G[g]; d = WORK / f'g{g}'; d.mkdir(parents=True, exist_ok=True)
    pos = {'initial_syllable': '학', 'history': [ws[0]]}
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    v, cnt, used = R.M.position(pos)
    (d / 'in.txt').write_bytes(R.M.numeric_input(v, cnt))
    st = d / 'state.tt'; proof = d / 'proof.v4.gz'
    if Path(str(st) + '.tmp').exists(): Path(str(st) + '.tmp').unlink()
    if proof.exists(): proof.unlink()
    carried = (sc.state_carried_seconds(st) or 0.0) if st.exists() else 0.0
    left = max(1.0, total - carried)
    cmd = [R.SOLVER, str(d / 'in.txt'), '--seconds', '%.1f' % left, '--tt-mb', TT, '--threads', '1', '--init', '3', '--eps', '0.5',
           '--proof', str(proof), '--proof-format', 'v4', '--tt-save', str(st), '--checkpoint-seconds', '120', '--tt-save-max', '4000000']
    if st.exists(): cmd += ['--tt-load', str(st)]
    t0 = time.time(); r = subprocess.run(cmd, capture_output=True, text=True); wall = time.time() - t0
    lines = [l for l in r.stdout.splitlines() if l.startswith('{"result')]
    s = json.loads(lines[-1]) if lines else {'result': 'error', 'tail': (r.stdout + r.stderr)[-300:]}
    row = {'group': g, 'words': ws, 'end': R.M.names[R.M.edges[g][1]], 'site_loss': bool(R.SITE_LOSS & set(ws)), 'budget_total': total,
           'carried_before': carried, 'resumed': carried > 0, 'result_opponent': s.get('result'), 'seconds_this_run': s.get('seconds'),
           'total_search_seconds': round(carried + (s.get('seconds') or 0), 2), 'nodes': s.get('nodes'), 'wall': round(wall, 2),
           'proof_nodes': s.get('proof_nodes'), 'ended_kst': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(time.time() + 9 * 3600))}
    if s.get('result') in ('win', 'loss') and proof.exists():
        ok, vr = sc.verify(R.DIC, R.NW, d / 'pos.json', proof, d / 'in.txt', 'W' if s['result'] == 'win' else 'L', s.get('proof_nodes') or 0)
        row['verified'] = ok
        row['move'] = ('패' if s['result'] == 'win' else '승') if ok else None
        if not ok: row['verify_detail'] = {k: vr.get(k) for k in ('verified', 'result_for_player_to_move', 'acceptance', 'exit_code', 'error')}
        if ok and st.exists(): st.unlink()
    return row

if __name__ == '__main__':
    total = float(sys.argv[1]); out = Path(sys.argv[2]); gs = [int(x) for x in sys.argv[3:]]
    done = {json.loads(l)['group'] for l in open(out)} if out.exists() else set()
    todo = [g for g in gs if g not in done]
    print('todo', len(todo), 'already done', len(done & set(gs)), time.strftime('%H:%M:%S'), flush=True)
    with open(out, 'a') as f, Pool(3) as pool:
        for row in pool.imap_unordered(job, [(g, total) for g in todo]):
            f.write(json.dumps(row, ensure_ascii=False) + '\n'); f.flush()
            print(row['words'][0], row['result_opponent'], row['total_search_seconds'], row.get('move'), flush=True)
    print('done', time.strftime('%H:%M:%S'), flush=True)
