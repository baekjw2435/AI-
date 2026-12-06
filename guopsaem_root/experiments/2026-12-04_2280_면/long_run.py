#!/usr/bin/env python3
"""One long search-only run of a position (2026-12-06, overnight): solver_v5 without --proof.

usage: long_run.py DIR SECONDS TT_MB KEEP
DIR holds in.txt and pos.json; DIR/state.tt is loaded if it exists and rewritten at every checkpoint
(the in-memory table stays: no restart, so no table is lost between checkpoints). If the solver finds the result,
its final state (with the proven root) is saved; the certificate is written later by reloading that state
(--tt-load + --proof), then checked with verify_v4. Writes DIR/run_<started>.json.
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'tools'))
import solve_common as sc  # noqa: E402

SOLVER = '/home/user/AI-/.work/measure/solver_v5'
GIB = 2 ** 30


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    d, secs, ttmb, keep = Path(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    st = d / 'state.tt'
    need = sc.state_file_bytes(ttmb, keep) * 2
    free = shutil.disk_usage(d).free
    if free - need < 4 * GIB:
        raise SystemExit(f'disk: free {free / GIB:.2f} GiB, checkpoints need {need / GIB:.2f} GiB; not started')
    carried = sc.state_carried_seconds(st) if st.exists() else 0.0
    before = sha(st) if st.exists() else None
    cmd = [SOLVER, str(d / 'in.txt'), '--seconds', str(secs), '--tt-mb', str(ttmb), '--threads', '1',
           '--tt-save', str(st), '--checkpoint-seconds', str(max(60, 60 * ttmb / 1024)), '--tt-save-max', str(keep)]
    if st.exists():
        cmd += ['--tt-load', str(st)]
    started = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    lines = [ln for ln in r.stdout.splitlines() if ln.startswith('{"result')]
    sol = json.loads(lines[-1]) if lines else {'result': 'error', 'returncode': r.returncode, 'tail': r.stdout[-300:]}
    after_carried = sc.state_carried_seconds(st) if st.exists() else None
    rec = {'dir': str(d), 'position': json.loads((d / 'pos.json').read_text(encoding='utf-8')), 'cmd': cmd,
           'started': started, 'ended': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), 'wall_seconds': round(time.time() - t0, 1),
           'asked_seconds': secs, 'carried_before': carried, 'carried_after': after_carried,
           'state_sha256_before': before, 'state_sha256_after': sha(st) if st.exists() else None,
           'solver': sol, 'stderr_tail': r.stderr[-500:]}
    rec['state_saved_ok'] = bool(st.exists() and after_carried and after_carried > carried and not sol.get('tt_save_error'))
    (d / f"run_{started.replace(' ', '_').replace(':', '')}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps({'dir': d.name, 'result': sol.get('result'), 'seconds': sol.get('seconds'), 'mid_calls': sol.get('mid_calls'),
                      'carried_after': after_carried, 'saved_ok': rec['state_saved_ok']}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
