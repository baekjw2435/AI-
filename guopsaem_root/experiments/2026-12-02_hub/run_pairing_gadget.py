import json, subprocess, sys, time
from pathlib import Path
from collections import defaultdict
G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'verifier_v3')); sys.path.insert(0, str(G / 'pairing'))
from verify_v3 import ModelV3
import gadget
OUT = Path(sys.argv[1])
DIC = G / 'words_3683.txt'
m = ModelV3(DIC.read_bytes(), 3683)
gw = defaultdict(list)
for x in m.words:
    gw[m.word_group(x)].append(x)
cur, cnt, used = m.position({'initial_syllable': '면', 'history': []})
core, st = m.normalize(cur, cnt)
positions = [('면', [])]
for g in m.available[cur]:
    if core[g]:
        positions.append((min(gw[g]), [min(gw[g])]))
res = []
for name, hist in positions:
    pos = {'initial_syllable': '면', 'history': hist}
    pf = OUT / f'pos_{len(res)}.json'
    pf.write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    rec = {'position': pos}
    for mode in ('canonical', 'raw'):
        t0 = time.time()
        r = subprocess.run([sys.executable, str(G / 'pairing' / 'find_pairing.py'), '--dictionary', str(DIC), '--expected-word-count', '3683',
                            '--position', str(pf), '--mode', mode, '--seconds', '60', '--out', str(OUT / f'cert_{len(res)}_{mode}.json')],
                           capture_output=True, text=True)
        rec[f'pairing_{mode}'] = (r.stdout.strip().splitlines() or [''])[-1][:300]
        rec[f'pairing_{mode}_s'] = round(time.time() - t0, 2)
    c, k, _ = m.position(pos)
    nk, s2 = m.normalize(c, k)
    if s2 == -1:
        t0 = time.time()
        gg = gadget.find(m, c, nk, seconds=60.0)
        rec['gadget'] = None if gg is None else {k2: gg[k2] for k2 in gg if k2 in ('S', 'M', 'status')}
        rec['gadget_raw_type'] = type(gg).__name__
        rec['gadget_s'] = round(time.time() - t0, 2)
    else:
        rec['static'] = s2
    res.append(rec)
    print(json.dumps(rec, ensure_ascii=False)[:600], flush=True)
(OUT / 'summary.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
