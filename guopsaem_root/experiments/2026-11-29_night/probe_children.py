#!/usr/bin/env python3
"""Look up the first moves of a root in a saved solver_v5 state, without searching (2026-11-29, Astra's request).

usage: probe_children.py STATE.tt PROBE_DIR OUT.json
  PROBE_DIR/children.tsv and PROBE_DIR/children/c_<k>.txt come from tools/children.py (one child position per
  legal reduced group of the root, one representative unused word each).

For each child, solver_v5 is started on the child's input with a tiny table, --nodes 1 and --tt-save, only to get
the key (h0, h1) the solver gives that position (the saved file's header holds the root key and the game graph).
The key is then looked up in STATE.tt (records {k0, k1, C, D}: k0, k1 = the position key, pn = C & 0xFFFFFFFF,
dn = C >> 32, work = D & 0xFFFFFFFF). The game graph of every child must equal the one of STATE.tt, or the keys
are not comparable and the script stops.

Values are for the player to move AT THE CHILD (the opponent of the root player):
  pn == 0: stored as a win for the opponent  -> that first move loses for the root player (search record only)
  dn == 0: stored as a loss for the opponent -> that first move wins for the root player (search record only)
  else   : stored, undecided; or not in the saved table at all
Nothing here is a verdict: only a certificate accepted by verify_v4 counts. pn/dn of undecided records are not
written out (they are not distances). The child's own tiny run (at most 1,024 node visits from an empty table) is
reported apart as child_run_result; it reads nothing from STATE.tt.
"""
import json
import struct
import subprocess
import sys
from pathlib import Path

import numpy as np

SOLVER = '/home/user/AI-/.work/measure/solver_v5'
HDR = struct.Struct('<8sQQQQiiiiQQ')   # magic, graph0, graph1, root0, root1, init, init_div, wpn, reserved, count, created


def header(path):
    with open(path, 'rb') as f:
        return HDR.unpack(f.read(HDR.size))


def main():
    state, pdir, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    h = header(state)
    with open(state, 'rb') as f:
        f.seek(HDR.size)
        a = np.fromfile(f, dtype='<u8', count=4 * h[9]).reshape(-1, 4)
    rows = [ln.split('\t') for ln in (pdir / 'children.tsv').read_text(encoding='utf-8').splitlines() if ln.strip()]
    res = []
    for name, group, word, line in rows:
        inp, tt = pdir / 'children' / f'{name}.txt', pdir / 'children' / f'{name}.tt'
        r = subprocess.run([SOLVER, str(inp), '--tt-mb', '64', '--threads', '1', '--nodes', '1', '--tt-save', str(tt),
                            '--tt-save-max', '1'], capture_output=True, text=True)
        js = json.loads(r.stdout.strip().splitlines()[-1])
        ch = header(tt)
        if (ch[1], ch[2]) != (h[1], h[2]):
            raise SystemExit(f'{name}: different game graph, keys not comparable')
        hit = np.nonzero((a[:, 0] == ch[3]) & (a[:, 1] == ch[4]))[0]
        e = {'child': name, 'group': int(group), 'word': word, 'key': [f'{ch[3]:016x}', f'{ch[4]:016x}'],
             'child_run_result': js.get('result'), 'child_run_mid_calls': js.get('mid_calls')}
        if len(hit) == 0:
            e['stored'] = 'not_in_table'
        else:
            C, D = int(a[hit[0], 2]), int(a[hit[0], 3])
            pn, dn = C & 0xFFFFFFFF, C >> 32
            e['work'] = D & 0xFFFFFFFF
            e['stored'] = 'win_for_opponent' if pn == 0 else 'loss_for_opponent' if dn == 0 else 'undecided'
        tt.unlink()
        res.append(e)
    counts = {k: sum(1 for e in res if e['stored'] == k) for k in ('win_for_opponent', 'loss_for_opponent', 'undecided', 'not_in_table')}
    doc = {'state': str(state), 'state_records': int(h[9]), 'root_key': [f'{h[3]:016x}', f'{h[4]:016x}'],
           'note': 'search records from the saved table only; not verdicts (verify_v4 decides)', 'counts': counts, 'children': res}
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps(counts))
    for e in res:
        print(e['child'], e['group'], e['word'], e['stored'], e.get('work'), e['child_run_result'])


if __name__ == '__main__':
    main()
