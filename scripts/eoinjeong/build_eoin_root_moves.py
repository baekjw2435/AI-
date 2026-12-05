#!/usr/bin/env python3
"""표준 어인정 루트 음절 173개의 첫 수 유불리 파일을 만듭니다(봇 !공격의 🟢 유리 · 🔴 불리).

출처는 eoinjeong_root 연구 결과뿐입니다.
- results/roots/res : 아무 단어도 안 쓴 채 음절을 받았을 때 받은 쪽 승·패
- results/first/res : 받은 쪽의 모든 첫 수를 둔 뒤 상대(둘 차례) 승·패
verify_v4 수락 조건을 통과한(accepted) 결과만 씁니다. 하나라도 미확정이면 파일을 만들지 않습니다.
표는 eoinjeong_root/RESULTS_KO.md 2절과 같습니다(tools/report.py와 같은 순서).

사용
  python3 scripts/eoinjeong/build_eoin_root_moves.py -o eoin_standard_root_moves.txt
"""
import argparse
import hashlib
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
STUDY = REPO / "eoinjeong_root"
sys.path.insert(0, str(STUDY / "tools"))
import report  # noqa: E402  (eoinjeong_root/tools/report.py: load, legal, ModelV3)


def build():
    """[(음절, '승'|'패', 이기는 수, 지는 수)] — 미확정이 있으면 ValueError."""
    m = report.ModelV3((STUDY / "words_621.txt").read_bytes(), 621)
    syls = (STUDY / "syllables_173.txt").read_text(encoding="utf-8").split()
    res = {}
    for stage in ("roots", "first"):
        for r in report.load(stage):
            if not r["accepted"]:
                raise ValueError(f"미확정 결과가 있습니다: {stage} {r['id']}")
            res[(r["position"]["initial_syllable"], tuple(r["position"]["history"]))] = r["result_for_player_to_move"]
    rows = []
    for s in syls:
        root = res.get((s, ()))
        if root not in ("W", "L"):
            raise ValueError(f"{s}: 받은 쪽 승패가 확정되지 않았습니다")
        win, lose = [], []
        for w in report.legal(m, s, []):
            r = res.get((s, (w,)))
            if r not in ("W", "L"):
                raise ValueError(f"{s} → {w}: 확정되지 않았습니다")
            (win if r == "L" else lose).append(w)    # 둔 뒤 상대가 지면 이기는 수
        rows.append((s, "승" if root == "W" else "패", win, lose))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args()
    rows = build()
    dict_sha = hashlib.sha256((STUDY / "words_621.txt").read_bytes()).hexdigest()[:16]
    lines = [
        "# 표준 어인정 루트 음절 173개 — 아무 단어도 안 쓴 채 받았을 때 받은 쪽의 첫 수 유불리(모두 확정).",
        f"# 출처: eoinjeong_root/results/roots·first (verify_v4 수락만), 루트 사전 words_621.txt sha256 {dict_sha}.",
        "# scripts/eoinjeong/build_eoin_root_moves.py 로 만들었습니다. RESULTS_KO.md 2절과 같습니다.",
        "# 음절 | 받은 쪽 승·패 | 이기는 수(유리) | 지는 수(불리)",
    ]
    for s, tag, win, lose in rows:
        lines.append(f"{s} | {tag} | {', '.join(win) or '없음'} | {', '.join(lose) or '없음'}")
    Path(args.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    n_w = sum(1 for r in rows if r[1] == "승")
    print(f"[저장] {args.out}: {len(rows)}음절 (받은 쪽 승 {n_w} · 패 {len(rows) - n_w}), "
          f"첫 수 {sum(len(r[2]) + len(r[3]) for r in rows)}개")


if __name__ == "__main__":
    main()
