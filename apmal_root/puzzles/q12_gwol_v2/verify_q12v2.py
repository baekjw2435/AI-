#!/usr/bin/env python3
"""12번 어려운 판(궐) 보기 ㄱ·ㄴ·ㄷ를 verify_v4로 확인한다(계산기 solver_v5는 돌리지 않음).

  ㄱ. 궐 → 혼궐 빙혼 춘빙 룽징춘 희룽 궐희 졸궐 둔졸 : B(둘 차례) 패  (proof_g: R008_U019에서 잘라 낸 부분 증명서)
  ㄴ. 궐 → 혼궐 빙혼 춘빙 룽징춘 희룽 궐희 퇴궐 겸퇴 : B 패          (proof_n: R008_U019에서 잘라 낸 부분 증명서)
  ㄷ. 궐 → 퇴궐 겸퇴                                   : B 승          (R008_U001 증명서 그대로)
수락 조건 8개는 solve_common.verify와 같다.
"""
import json, sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'verifier_v3'))
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'tools'))
from verify_v3 import ModelV3
import solve_common as sc

OUT = Path(__file__).resolve().parent
DIC = REPO / 'apmal_root' / 'words_534.txt'
SPLIT = REPO / 'apmal_root' / 'results' / 'roots_split' / 'proof'
model = ModelV3(DIC.read_bytes(), 534)
ITEMS = [('g', 'L', OUT / 'proof_g.v4.gz', None),
         ('n', 'L', OUT / 'proof_n.v4.gz', None),
         ('d', 'W', SPLIT / 'R008_U001.v4.gz', ['퇴궐', '겸퇴'])]
for key, want, proof, words in ITEMS:
    res_path = OUT / f'res_{key}.json'
    if res_path.exists() and json.loads(res_path.read_text()).get('accepted'):
        continue
    pos_path, inp_path = OUT / f'pos_{key}.json', OUT / f'in_{key}.txt'
    if words is not None:
        pos = {'initial_syllable': '궐', 'history': [w[::-1] for w in words]}
        pos_path.write_text(json.dumps(pos, ensure_ascii=False))
        rv, counts, _ = model.position(pos)
        inp_path.write_bytes(model.numeric_input(rv, counts))
    pos = json.loads(pos_path.read_text())
    t0 = time.time()
    ok, rec = sc.verify(DIC, 534, pos_path, proof, inp_path, want, nodes=10**9)
    out = {'statement': key, 'words_original': [w[::-1] for w in pos['history']], 'want_for_player_to_move': want,
           'proof': str(proof.relative_to(REPO)), 'accepted': ok,
           'wall_verify_seconds': round(time.time() - t0, 1), 'verify': rec}
    res_path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(time.strftime('%H:%M:%S'), key, out['words_original'], want, 'accepted' if ok else 'NOT accepted',
          rec.get('acceptance'), flush=True)
