#!/usr/bin/env python3
"""12번 '룽' 판 보기 ㄱ·ㄴ·ㄷ를 verify_v4로 확인한다(계산기 solver_v5는 돌리지 않음).

증명서는 534단어 나눠 풀기(results/roots_split)에서 이미 수락된 solver_v5 증명서를 그대로 쓰고,
국면 파일은 보기의 단어 그대로 새로 만든다. 수락 조건 8개는 solve_common.verify와 같다.
  ㄱ. 룽 → 헤르츠스프룽 → 헤헤 : B(둘 차례) 패  (R030_U006)
  ㄴ. 룽 → 얼룽 → 얼얼         : B 승           (R030_U001; 얼룽덜룽 등 '얼룽' 묶음 5개는 계산기 입력이 같음)
  ㄷ. B의 첫 단어 10개 모두 A가 이김. 묶음마다 하나씩 여기서 다시 확인:
      룽 → 희룽 → 곽희 (R030_U008), 룽 → 얼룽 → 웅얼 (R030_U002), 룽 → 헤룽헤룽 → 헤헤 (R030_U006)
      (나머지 같은 묶음 단어는 results/roots_split/res/R030_U002·U006·U008.json에 국면마다 수락 기록이 있음)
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
ITEMS = [('g', ['헤르츠스프룽', '헤헤'], 'L', 'R030_U006'),
         ('n', ['얼룽', '얼얼'], 'W', 'R030_U001'),
         ('d', ['희룽', '곽희'], 'L', 'R030_U008'),
         ('e', ['얼룽', '웅얼'], 'L', 'R030_U002'),
         ('h', ['헤룽헤룽', '헤헤'], 'L', 'R030_U006')]
for key, words, want, unit in ITEMS:
    res_path = OUT / f'res_{key}.json'
    if res_path.exists() and json.loads(res_path.read_text()).get('accepted'):
        continue
    pos = {'initial_syllable': '룽', 'history': [w[::-1] for w in words]}
    pos_path, inp_path = OUT / f'pos_{key}.json', OUT / f'in_{key}.txt'
    pos_path.write_text(json.dumps(pos, ensure_ascii=False))
    rv, counts, _ = model.position(pos)
    inp_path.write_bytes(model.numeric_input(rv, counts))
    t0 = time.time()
    ok, rec = sc.verify(DIC, 534, pos_path, SPLIT / f'{unit}.v4.gz', inp_path, want, nodes=10**9)
    out = {'statement': key, 'words_original': words, 'want_for_player_to_move': want,
           'proof': f'apmal_root/results/roots_split/proof/{unit}.v4.gz', 'accepted': ok,
           'wall_verify_seconds': round(time.time() - t0, 1), 'verify': rec}
    res_path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(time.strftime('%H:%M:%S'), key, words, want, 'accepted' if ok else 'NOT accepted', rec.get('acceptance'), flush=True)
