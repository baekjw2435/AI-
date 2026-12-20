#!/usr/bin/env python3
"""12번 문제(궐) 보기 ㄱ·ㄴ·ㄷ를 verify_v4로 다시 확인한다(계산기 solver_v5는 돌리지 않음).

증명서는 534단어 나눠 풀기(results/roots_split)에서 이미 수락된 것을 그대로 쓰고,
국면 파일은 문제에 나온 단어 그대로 새로 만든다. 수락 조건 8개는 solve_common.verify와 같다.
  ㄱ. 궐 → 졸궐 → 둔졸   : B(둘 차례) 패여야 함  (R008_U012 증명서)
  ㄴ. 궐 → 혼궐 → 빙혼   : B 패여야 함           (R008_U019 증명서)
  ㄷ. 궐 → 혼궐 → 혼혼   : B 승이어야 함          (R008_U015 증명서; 혼신결혼·혼종혼·혼혼은 같은 묶음이라 계산기 입력이 같음)
"""
import json, os, sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'verifier_v3'))
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'tools'))
from verify_v3 import ModelV3
import solve_common as sc

OUT = Path(__file__).resolve().parent
DIC = REPO / 'apmal_root' / 'words_534.txt'
PROOF = REPO / 'apmal_root' / 'results' / 'roots_split' / 'proof'
ITEMS = [('g', ['졸궐', '둔졸'], 'L', 'R008_U012'),
         ('n', ['혼궐', '빙혼'], 'L', 'R008_U019'),
         ('d', ['혼궐', '혼혼'], 'W', 'R008_U015')]
model = ModelV3(DIC.read_bytes(), 534)
for key, words, want, unit in ITEMS:
    res_path = OUT / f'res_{key}.json'
    if res_path.exists() and json.loads(res_path.read_text()).get('accepted'):
        continue
    pos = {'initial_syllable': '궐', 'history': [w[::-1] for w in words]}
    pos_path = OUT / f'pos_{key}.json'
    pos_path.write_text(json.dumps(pos, ensure_ascii=False))
    rv, counts, _ = model.position(pos)
    inp_path = OUT / f'in_{key}.txt'
    inp_path.write_bytes(model.numeric_input(rv, counts))
    t0 = time.time()
    ok, rec = sc.verify(DIC, 534, pos_path, PROOF / f'{unit}.v4.gz', inp_path, want, nodes=10**9)
    out = {'statement': key, 'words_original': words, 'want_for_player_to_move': want,
           'proof_from': f'apmal_root/results/roots_split/proof/{unit}.v4.gz', 'accepted': ok,
           'wall_verify_seconds': round(time.time() - t0, 1), 'verify': rec}
    res_path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(time.strftime('%H:%M:%S'), key, words, want, 'accepted' if ok else 'NOT accepted', rec.get('acceptance'), flush=True)
