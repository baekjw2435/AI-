#!/usr/bin/env python3
"""kkroot 증명 검증기 — 엔진 코드와 독립 구현.

엔진을 믿지 않고 원래 규칙만으로 증명을 확인한다.
  - 단어 파일을 직접 읽고 SHA-256으로 엔진과 같은 데이터인지 확인
  - 이긴다고 주장한 쪽: 기록된 단어가 규칙상 합법인지 확인
  - 진다고 주장한 쪽: 합법인 모든 수를 직접 나열해 전부 반박되는지 확인
  - 같은 상태가 다시 나오면(정확히 같은 상태만) 이미 확인한 결과를 재사용
대칭 처리는 '첫 음절과 끝 음절이 같은 단어끼리는 서로 바꿔도 게임이 같다'는 자명한 사실 하나만 사용.

사용법: python3 verify.py <단어파일> <증명파일 또는 폴더> [...] [--no-start-dueum]
"""
import hashlib
from pathlib import Path
import sys
import threading


def dueum(c):
    """표준 두음 1회: ㄹ→ㄴ(ㅏㅐㅗㅚㅜㅡ), ㄹ→ㅇ(ㅑㅕㅖㅛㅠㅣ), ㄴ→ㅇ(ㅕㅛㅠㅣ)"""
    o = ord(c) - 0xAC00
    if not 0 <= o < 11172:
        return None
    cho, jung, jong = o // 588, (o % 588) // 28, o % 28
    to = None
    if cho == 5 and jung in (0, 1, 8, 11, 13, 18):
        to = 2
    elif cho == 5 and jung in (2, 6, 7, 12, 17, 20):
        to = 11
    elif cho == 2 and jung in (6, 12, 17, 20):
        to = 11
    if to is None:
        return None
    return chr(0xAC00 + to * 588 + jung * 28 + jong)


def load_words(path):
    words = set()
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            rest = line.split(':', 1)[1] if ':' in line else line
            for t in rest.replace(',', ' ').replace('　', ' ').split():
                if not all('가' <= ch <= '힣' for ch in t):
                    raise SystemExit(f'한글 음절이 아닌 단어: {t}')
                words.add(t)
    return sorted(words)


class Game:
    def __init__(self, words):
        self.words = words
        self.sha = hashlib.sha256('\n'.join(words).encode('utf-8')).hexdigest()
        self.mult = {}                      # (첫, 끝) → 단어 수
        self.word_group = {}
        for w in words:
            gk = (w[0], w[-1])
            self.mult[gk] = self.mult.get(gk, 0) + 1
            self.word_group[w] = gk
        self.by_start = {}
        for gk in sorted(self.mult):
            self.by_start.setdefault(gk[0], []).append(gk)

    def legal_groups(self, syl, used, root, start_dueum):
        starts = {syl}
        if not root or start_dueum:
            d = dueum(syl)
            if d:
                starts.add(d)
        out = []
        for s in starts:
            for gk in self.by_start.get(s, ()):
                if used.get(gk, 0) < self.mult[gk]:
                    out.append(gk)
        out.sort()
        return out


class Fail(Exception):
    pass


def verify_file(game, proof_path, start_dueum=True, proof_data=None, line_info=None):
    if proof_data is None:
        proof_data = Path(proof_path).read_bytes()
    lines = proof_data.decode('utf-8').splitlines()
    hdr = {}
    i = 0
    if not lines or lines[0] != 'KKROOT-PROOF 1':
        raise Fail('머리글이 없음')
    i = 1
    while i < len(lines) and not lines[i].startswith('W ') and lines[i] not in ('END', 'TRUNCATED'):
        k, v = lines[i].split(' ', 1)
        if k in hdr:
            raise Fail('중복 머리글')
        hdr[k] = v
        i += 1
    if hdr.get('WORDS_SHA256') != game.sha:
        raise Fail('단어 데이터 SHA-256 불일치')
    start = hdr['START']
    claim = hdr['CLAIM']
    if hdr.get('START_DUEUM') != str(int(start_dueum)):
        raise Fail('제시 두음 설정 불일치')
    if len(start) != 1 or not '가' <= start <= '힣':
        raise Fail('시작 음절 오류')
    sd = start_dueum
    recs = lines[i:]
    if recs and recs[-1] == 'TRUNCATED':
        raise Fail('증명이 잘린 파일(TRUNCATED)')
    if not recs or recs[-1] != 'END':
        raise Fail('END 없음')
    recs = recs[:-1]
    pos = [0]
    memo = {}
    used = {}
    states = [0]

    # 정확한 상태 키를 압축 바이트열로 (해시 아님): 음절 코드포인트 + 루트 여부 + (그룹 번호, 사용 수) 정렬 목록.
    # 큰 증명(수백만 상태)에서 튜플 키가 메모리를 다 쓰는 문제 때문에 v0.3에서 표현만 바꿈. 같은 상태 ⇔ 같은 바이트열.
    gidx = {gk: i for i, gk in enumerate(sorted(game.mult))}
    def key(syl, root):
        items = sorted((gidx[g], c) for g, c in used.items() if c)
        b = bytearray(ord(syl).to_bytes(3, 'little')); b.append(1 if root else 0)
        for i, c in items: b += i.to_bytes(3, 'little'); b += c.to_bytes(2, 'little')
        return bytes(b)

    def play(gk):
        used[gk] = used.get(gk, 0) + 1

    def unplay(gk):
        used[gk] -= 1

    def win(syl, root):
        k = key(syl, root)
        if k in memo:
            if memo[k] == 'L':
                raise Fail('같은 상태가 승/패 양쪽으로 쓰임')
            return
        if pos[0] >= len(recs):
            raise Fail('레코드가 모자람')
        r = recs[pos[0]]
        pos[0] += 1
        if not r.startswith('W '):
            raise Fail(f'잘못된 레코드: {r}')
        w = r[2:]
        gk = game.word_group.get(w)
        if gk is None:
            raise Fail(f'목록에 없는 단어: {w}')
        if gk not in game.legal_groups(syl, used, root, sd):
            raise Fail(f'규칙 위반 수: {w} (현재 {syl})')
        play(gk)
        lose(gk[1], False)
        unplay(gk)
        memo[k] = gk  # winning group, also checked against the human-readable line
        states[0] += 1

    def lose(syl, root):
        k = key(syl, root)
        if k in memo:
            if memo[k] != 'L':
                raise Fail('같은 상태가 승/패 양쪽으로 쓰임')
            return
        for gk in game.legal_groups(syl, used, root, sd):
            play(gk)
            win(gk[1], False)
            unplay(gk)
        memo[k] = 'L'
        states[0] += 1

    if claim == 'WIN':
        win(start, True)
    elif claim == 'LOSS':
        lose(start, True)
    else:
        raise Fail('CLAIM 값 오류')
    if pos[0] != len(recs):
        raise Fail('남는 레코드가 있음')
    if line_info is not None:
        line_data, fields = line_info
        if len(fields) != 8:
            raise Fail('잘못된 결과표')
        text = line_data.decode('utf-8').splitlines()
        caption = ('주요 수순(선공 승, 후공은 증명이 가장 큰 응수 선택):' if claim == 'WIN'
                   else '선공의 모든 첫 수와 후공의 반박:')
        if text[:3] != [f'제시 음절: {start}', '결과: 선공 ' + ('승' if claim == 'WIN' else '패'), caption]:
            raise Fail('수순 머리글 불일치')

        def replay(moves):
            used.clear()
            seen = set()
            cur = start
            for j, word in enumerate(moves):
                group = game.word_group.get(word)
                if word in seen or group not in game.legal_groups(cur, used, j == 0, sd):
                    raise Fail(f'수순에서 재사용 또는 불법 단어 {word}')
                expected = group if (j % 2 == 0) == (claim == 'WIN') else 'L'
                if memo.get(key(cur, j == 0)) != expected:
                    raise Fail('수순과 증명 전략 불일치')
                seen.add(word)
                play(group)
                cur = group[1]
            if game.legal_groups(cur, used, not moves, sd):
                raise Fail('수순이 종료 전에 잘림')
            if memo.get(key(cur, not moves)) != 'L':
                raise Fail('수순 종료 상태 불일치')

        if claim == 'WIN':
            moves = []
            for j, line in enumerate(text[3:], 1):
                prefix = f'{j}. ' + ('선공 ' if j % 2 else '후공 ')
                if not line.startswith(prefix):
                    raise Fail('잘못된 수순 번호 또는 차례')
                moves.append(line[len(prefix):])
            if not moves or moves[0] != fields[2]:
                raise Fail('첫 수 불일치')
            replay(moves)
            longest = len(moves)
        else:
            remaining = set(game.legal_groups(start, {}, True, sd))
            longest = 0
            for line in text[3:]:
                first, sep, replies = line[2:].partition(' → ')
                group = game.word_group.get(first)
                if not line.startswith('- ') or not sep or group not in remaining:
                    raise Fail('잘못되거나 중복된 첫 수 묶음')
                remaining.remove(group)
                moves = [first] + replies.split()
                replay(moves)
                longest = max(longest, len(moves))
            if remaining:
                raise Fail('반박 수순 누락')
        if str(longest) != fields[3]:
            raise Fail('결과표와 주요 수순 길이 불일치')
    return start, claim, states[0]


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    game = Game(load_words(sys.argv[1]))
    sd = '--no-start-dueum' not in sys.argv[2:]
    paths = []
    expected = {}
    for arg in sys.argv[2:]:
        if arg == '--no-start-dueum':
            continue
        folder = Path(arg)
        if not folder.is_dir():
            paths.append(folder)
            continue
        files = sorted(folder.glob('*.proof'))
        paths.extend(files)
        summary = folder.parent / 'results.tsv'
        if folder.name == 'proofs' and summary.exists():
            for row in summary.read_text(encoding='utf-8').splitlines()[1:]:
                start, claim, *_ = row.split('\t')
                if claim in ('WIN', 'LOSS'):
                    name = folder / f'U+{ord(start):04X}.proof'
                    if name in expected:
                        print('FAIL 중복 결과', start)
                        return 1
                    expected[name] = row
            if set(files) != {p for p in expected if p.parent == folder}:
                print('FAIL 결과표와 증명 목록 불일치')
                return 1
    if not paths:
        print('FAIL 검증할 증명 없음')
        return 1
    ok = bad = 0
    for p in paths:
        try:
            proof_data = p.read_bytes()
            info = None
            if p in expected and (p.parent.parent / 'run.txt').exists():
                line_data = (p.parent.parent / 'lines' / (p.stem + '.txt')).read_bytes()
                info = (line_data, expected[p].split('\t'))
            start, claim, n = verify_file(game, p, sd, proof_data, info)
            if p in expected:
                row = expected[p]
                fields = row.split('\t')
                witnesses = [x[2:] for x in proof_data.decode().splitlines() if x.startswith('W ')]
                first = witnesses[0] if claim == 'WIN' else '-'
                if len(fields) != 8 or fields[:3] != [start, claim, first] or fields[4] != str(len(witnesses)):
                    raise Fail('결과표와 증명 불일치')
                out = p.parent.parent
                if (out / 'run.txt').exists():
                    mode = f'{game.sha} {int(sd)}'
                    if (out / 'run.txt').read_text().strip() != 'KKROOT-1 ' + mode:
                        raise Fail('실행 정보 불일치')
                    result = out / 'res' / (p.stem + '.tsv')
                    result_data = result.read_bytes()
                    if result_data.decode('utf-8') != row + '\n':
                        raise Fail('음절별 결과 불일치')
                    if info is None:
                        raise Fail('실행 정보 변경')
                    digest = hashlib.sha256(f'KKROOT-LINES-1 {mode} {start}\n'.encode())
                    for block in (result_data, proof_data, line_data):
                        digest.update(block)
                        digest.update(b'\0')
                    temp = result.with_suffix('.ok.tmp')
                    temp.write_text(digest.hexdigest() + '\n')
                    temp.replace(result.with_suffix('.ok'))
            print(f'OK\t{start}\t{claim}\t상태 {n}\t{p.name}')
            ok += 1
        except (Fail, KeyError, ValueError, OSError) as e:
            print(f'FAIL\t{p.name}\t{e}')
            bad += 1
    print(f'검증 통과 {ok} / 실패 {bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.setrecursionlimit(10_000_000)
    threading.stack_size(1 << 29)
    rc = [1]
    t = threading.Thread(target=lambda: rc.__setitem__(0, main()))
    t.start()
    t.join()
    sys.exit(rc[0])
