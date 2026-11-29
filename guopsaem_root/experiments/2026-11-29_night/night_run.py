#!/usr/bin/env python3
"""Night run (2026-11-29): continue the basic presentations of 면 and 팰 (3,683 words) from their saved states, one segment.

usage: night_run.py SEGMENT SYL:TT_MB:KEEP [SYL:TT_MB:KEEP ...]
  SEGMENT k (1..4): the target search time inside each state after this segment is 600 + 5,400 * k seconds (A1 gave 600 s);
  this run asks the solver for the difference to the seconds really carried in the state now, so an interrupted segment
  is completed, never repeated or extended. A position whose ledger says 'solved' is skipped.
Search only: no --proof. When the solver finds the result, its final state (with the proven root) is saved; the ledger
then says '탐색 결론 있음 · 검증 대기'. The certificate is written later, one position at a time, from that state.
Each position: solver_v5, 1 thread, --tt-load/--tt-save its state.tt, checkpoint every max(60, 60*TT_MB/1024) s,
--tt-save-max KEEP. Before starting, free disk minus the checkpoint copies of all jobs must stay >= 4 GiB.
Writes WORK/<syl>/seg<k>.json and updates LEDGER.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'tools'))
import solve_common as sc  # noqa: E402

WORK = Path('/home/user/AI-/.work/guop3683_A1')
LEDGER = G / 'experiments' / '2026-11-29_night' / 'ledger.json'
# NSEG was 4 for the night of 2026-11-29; segment 5 (basic 면 only) was added afterwards by the user and Astra
# (one more 5,400 s, cumulative 27,600 s). Never raised automatically.
BASE, SEG, NSEG = 600.0, 5400.0, 5
SOLVER = '/home/user/AI-/.work/measure/solver_v5'
GIB = 2 ** 30


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    k = int(sys.argv[1])
    assert 1 <= k <= NSEG
    jobs = [a.split(':') for a in sys.argv[2:]]
    led = json.loads(LEDGER.read_text(encoding='utf-8')) if LEDGER.exists() else {'positions': {}}
    plan = []
    for syl, ttmb, keep in jobs:
        d = WORK / syl
        p = led['positions'].setdefault(syl, {'status': '미확정', 'segments': []})
        carried = sc.state_carried_seconds(d / 'state.tt') or 0.0
        secs = round(BASE + SEG * k - carried, 3)
        if p['status'] != '미확정' or secs < 5:
            print(json.dumps({'syl': syl, 'skip': p['status'], 'carried': carried}, ensure_ascii=False), flush=True)
            continue
        plan.append((syl, int(ttmb), int(keep), secs, carried))
    need = sum(sc.state_file_bytes(t, kp) for _, t, kp, _, _ in plan)
    free = shutil.disk_usage(WORK).free
    if free - need < 4 * GIB:
        raise SystemExit(f'disk: free {free / GIB:.2f} GiB, checkpoints need {need / GIB:.2f} GiB, 4 GiB must stay free; not started')

    def one(job):
        syl, ttmb, keep, secs, carried = job
        d = WORK / syl
        st = d / 'state.tt'
        before = sha(st)
        if Path(str(st) + '.tmp').exists():
            Path(str(st) + '.tmp').unlink()
        every = max(60.0, 60.0 * ttmb / 1024)
        cmd = [SOLVER, str(d / 'in.txt'), '--seconds', str(secs), '--tt-mb', str(ttmb), '--threads', '1', '--tt-load', str(st),
               '--tt-save', str(st), '--checkpoint-seconds', str(every), '--tt-save-max', str(keep)]
        t0 = time.time()
        r = subprocess.run(cmd, capture_output=True, text=True)
        sol = sc.parse_solver_output(r.stdout, r.returncode)
        after_carried = sc.state_carried_seconds(st)
        rec = {'segment': k, 'syllable': syl, 'started': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(t0)),
               'ended': time.strftime('%Y-%m-%d %H:%M:%S'), 'wall_seconds': round(time.time() - t0, 1), 'cmd': cmd[1:],
               'carried_before': carried, 'asked_seconds': secs, 'carried_after': after_carried,
               'state_sha256_before': before, 'state_sha256_after': sha(st) if st.exists() else None, 'solver': sol,
               'stderr_tail': r.stderr[-2000:]}
        saved_ok = st.exists() and (sol.get('tt_saves') or 0) > 0 and not sol.get('tt_save_error') and (after_carried or 0) > carried
        rec['state_saved_ok'] = saved_ok
        if sol.get('result') in ('win', 'loss'):
            rec['status'] = '탐색 결론 있음 · 검증 대기' if saved_ok else '탐색 결론 있음 · 상태 저장 실패'
        else:
            rec['status'] = '미확정' if saved_ok else '상태 저장 실패'
        (d / f'seg{k}.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding='utf-8')
        return rec

    with ThreadPoolExecutor(len(plan) or 1) as ex:
        recs = list(ex.map(one, plan))
    led = json.loads(LEDGER.read_text(encoding='utf-8')) if LEDGER.exists() else {'positions': {}}
    for rec in recs:
        p = led['positions'].setdefault(rec['syllable'], {'status': '미확정', 'segments': []})
        s = rec['solver']
        p['segments'] = [x for x in p['segments'] if x['segment'] != k] + [{
            'segment': k, 'asked_seconds': rec['asked_seconds'], 'search_seconds': s.get('seconds'), 'mid_calls': s.get('mid_calls'),
            'tt_loaded': s.get('tt_loaded'), 'carried_before': rec['carried_before'], 'carried_after': rec['carried_after'],
            'result': s.get('result'), 'state_saved_ok': rec['state_saved_ok'], 'state_sha256': rec['state_sha256_after'],
            'started': rec['started'], 'ended': rec['ended'], 'backup': None}]
        p['status'] = rec['status'] if rec['status'] != '미확정' else p['status']
        print(json.dumps({'syl': rec['syllable'], 'segment': k, 'result': s.get('result'), 'seconds': s.get('seconds'),
                          'carried_after': rec['carried_after'], 'saved_ok': rec['state_saved_ok'], 'status': rec['status']},
                         ensure_ascii=False), flush=True)
    LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
