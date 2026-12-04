#!/usr/bin/env python3
"""Build a 구없샘 word list from a list made only of syllable lines (2026-12-04: the list without 돌림단어).

usage: python3 tools/build_lines.py SOURCE [OUT_DIR] [OLD_WORDS]
  SOURCE     e.g. source/list_2026-12-04_no_dolim.txt
  OUT_DIR    default . (writes words_<N>.txt and syllables_<M>.txt there)
  OLD_WORDS  default words_3683.txt (only for the comparison printed at the end)

Format: one line "X : w1, w2, ..." per start syllable X, listing the words a player who receives X may play
(words starting with X or with conv(X), the engine's one-way dueum rule in verifier_v3). A word may be listed
under several lines (its own syllable and the syllables whose conv() is its first syllable).
The word list is every distinct word, sorted, one per line (the same format as words_3683.txt).
Checks (any failure stops the build): Hangul only; one line per syllable; no repeated word inside a line;
each word is listed only under a syllable it can follow; each line lists EVERY word of the list it can take.
"""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'verifier_v3'))
from verify_v3 import conv  # noqa: E402


def main():
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT
    old = Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT / 'words_3683.txt'
    syl, order = {}, []
    for ln, line in enumerate(src.read_text(encoding='utf-8-sig').splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        assert ':' in line, f'line {ln}: not a syllable line: {line[:30]!r}'
        s, rest = line.split(':', 1)
        s = s.strip()
        ws = [w.strip() for w in rest.split(',')]
        assert all(ws), f'line {ln}: empty word'
        assert len(s) == 1 and s not in syl, f'line {ln}: bad or repeated syllable {s!r}'
        assert len(set(ws)) == len(ws), f'line {ln}: a word repeated inside the line'
        for w in ws:
            assert w[0] in (s, conv(s)), f'line {ln}: {w} cannot follow {s}'
        syl[s] = ws
        order.append(s)
    words = sorted({w for ws in syl.values() for w in ws})
    assert all(all(0xAC00 <= ord(c) <= 0xD7A3 for c in w) for w in words), 'non-Hangul word'
    for s, ws in syl.items():
        want = {w for w in words if w[0] in (s, conv(s))}
        assert set(ws) == want, f'syllable {s}: misses {sorted(want - set(ws))[:5]}'
    wpath = out / f'words_{len(words)}.txt'
    spath = out / f'syllables_{len(order)}.txt'
    wpath.write_text('\n'.join(words) + '\n', encoding='utf-8')
    spath.write_text('\n'.join(order) + '\n', encoding='utf-8')
    print(f'{wpath.name}: {len(words)} words (sha256 {hashlib.sha256(wpath.read_bytes()).hexdigest()})')
    print(f'{spath.name}: {len(order)} start syllables; entries with repeats {sum(len(v) for v in syl.values())}')
    no_line = sorted({w[0] for w in words} - set(syl))
    print('first syllables with no line of their own (their words are listed under a dueum line):', ' '.join(no_line),
          '|', sum(1 for w in words if w[0] in no_line), 'words')
    if old.exists():
        ow = set(old.read_text(encoding='utf-8').split())
        add, rem = sorted(set(words) - ow), sorted(ow - set(words))
        print(f'against {old.name}: +{len(add)} words, -{len(rem)} words', ' '.join(add[:20]))


if __name__ == '__main__':
    main()
