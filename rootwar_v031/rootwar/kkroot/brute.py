#!/usr/bin/env python3
"""완전탐색 기준기 (작은 단어 목록 전용). 단어 하나하나를 따로 다루고, 대칭·정리를 전혀 쓰지 않는다.
사용법: python3 brute.py <단어파일> [--no-start-dueum]  → "음절\tWIN|LOSS" 출력"""
import sys
from functools import lru_cache
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from verify import dueum, load_words


def main():
    path = sys.argv[1]
    sd = '--no-start-dueum' not in sys.argv
    words = load_words(path)
    keys = []
    for line in open(path, encoding='utf-8-sig'):
        line = line.strip()
        if ':' in line and not line.startswith('#'):
            keys.append(line.split(':', 1)[0].strip())
    starts = sorted(set(keys)) if keys else sorted({w[0] for w in words} | {w[-1] for w in words})
    idx = {w: i for i, w in enumerate(words)}

    def moves(syl, root):
        ss = {syl}
        if not root or sd:
            d = dueum(syl)
            if d:
                ss.add(d)
        return [i for i, w in enumerate(words) if w[0] in ss]

    @lru_cache(maxsize=None)
    def win(syl, root, used):
        for i in moves(syl, root):
            if not (used >> i) & 1:
                if not win(words[i][-1], False, used | (1 << i)):
                    return True
        return False

    for s in starts:
        print(f"{s}\t{'WIN' if win(s, True, 0) else 'LOSS'}")


if __name__ == '__main__':
    main()
