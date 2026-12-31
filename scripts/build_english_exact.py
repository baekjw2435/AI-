"""english_exact.bin 만들기: 영어 끄투의 모든 단어를 보호막마다 끝까지 수읽기한 결과.

    python scripts/build_english_exact.py [작업폴더] [층마다 초]

tools/english_exact.cpp 를 g++ 로 컴파일해 층(다음 사람 보호막)마다 돌리고 결과를 합친다.
작업폴더에 `층_몫.txt` 가 모두 있으면 그 층은 다시 계산하지 않는다. 층 0~4와 6은 몇 분이면 다 풀리고,
5는 준 시간만큼, 7은 다음 사람이 이기는 단어만 풀린다. 못 푼 단어와 층 8 이상은 바로 아래층 결과로 미룬 추정(GUESS)을 넣는다.
english_words.txt 나 EXCLUDED_WORDS 를 바꾸면 새 작업폴더로 다시 만들어야 한다.
"""
from collections import Counter
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import english_engine as engine  # noqa: E402

SOLVED_LAYERS = 8        # 이 위로는 갈래가 너무 많아 추정만 넣는다


def main(argv):
    work = Path(argv[0] if argv else "english_exact_work")
    seconds = argv[1] if len(argv) > 1 else "400"
    work.mkdir(parents=True, exist_ok=True)
    lines = engine.DEFAULT_PATH.read_text(encoding="utf-8-sig").splitlines()
    words = tuple(sorted({w for line in lines if (w := engine.normalize_word(line))} - engine.EXCLUDED_WORDS))
    listing, program = work / "words.txt", work / "english_exact"
    listing.write_text("\n".join(words) + "\n", encoding="utf-8")
    dictionary = engine.EnglishDictionary(words)
    index, codes, below = {w: i for i, w in enumerate(words)}, [0] * len(words), None
    jobs = max(1, (os.cpu_count() or 2) - 1)
    for layer in range(engine.EXACT_LAYERS):
        solved = [0] * len(words)
        if layer < SOLVED_LAYERS and not list(work.glob(f"{layer}_*.txt")):
            if not program.exists():
                subprocess.run(["g++", "-O2", "-std=c++17", "-o", program, ROOT / "tools/english_exact.cpp"], check=True)
            hints = [f"{path.name.split('_')[0]}:{path}" for path in sorted(work.glob("[0-9]*_*.txt"))]
            running = [subprocess.Popen([program, listing, str(layer), str(part), str(jobs), seconds,
                                         work / f"{layer}_{part}.txt", *hints]) for part in range(jobs)]
            if any([p.wait() for p in running]):
                raise SystemExit(f"층 {layer} 계산 실패")
        for path in work.glob(f"{layer}_*.txt"):
            for line in path.read_text().splitlines():
                word, result = line.split()
                solved[index[word]] = int(result)
        guessed = [0] * len(words) if below is None else dictionary.raise_layer(below, layer)
        below, seen, need = [], Counter(), engine.required(layer + 1)
        for i, word in enumerate(words):
            result = solved[i] or guessed[i]
            below.append(result)
            if layer and dictionary.follow_count(word) < need:
                continue                        # 보호막 layer+1 에서 낼 수 없는 단어는 쓸 일이 없다
            if not result:
                raise SystemExit(f"층 {layer}: {word} 결과 없음")
            codes[i] |= (result | (0 if solved[i] else engine.GUESS)) << (4 * layer)
            seen[result, bool(solved[i])] += 1
            seen["틀림"] += bool(layer and solved[i] and solved[i] != guessed[i])
        print(f"다음 사람 보호막 {layer}: 승 {seen[1, True]:,} · 패 {seen[2, True]:,} 확정 / "
              f"승 {seen[1, False]:,} · 패 {seen[2, False]:,} 추정 / 추정이 확정과 달랐던 단어 {seen['틀림']}")
    engine.EXACT_PATH.write_bytes(engine.encode_exact(words, codes))
    print(f"{engine.EXACT_PATH.name} {engine.EXACT_PATH.stat().st_size:,}바이트")


if __name__ == "__main__":
    main(sys.argv[1:])
