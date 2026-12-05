#!/usr/bin/env python3
"""어인정 조회 채널용 공격 단어 목록을 만듭니다.

끄글 도구의 공격 단어 목록과 같은 규칙으로 계산합니다. 표준 어인정 사전으로 만든 결과는
받은 `공격단어_목록.txt`와 10,579개 전부, 깊이까지 같습니다(`--check`로 확인).

규칙
- 자리 = 받은 음절 X. X 또는 X의 두음 음절로 시작하는 단어를 낼 수 있습니다(표준두음법칙).
- 회문 = X를 받았을 때 낼 수 있고 X로 끝나는 단어. 짝수 개면 서로 지워지고, 홀수 개면 하나가
  남은 것으로 봅니다. 그래서 자리는 (음절, 남은 회문 수의 홀짝)입니다.
- 다른 음절에서 Y의 회문을 내면(두음으로 낼 수 있을 때) 그 회문은 쓰였으므로, 상대는
  '회문 하나가 줄어든 Y'를 받습니다. 예: 롬에서 놈놈놈을 내면 상대는 회문 없는 놈을 받습니다.
- 되짚기: 낼 단어가 없으면 0수 패. 지는 자리로 보내는 단어가 있으면 승(가장 빠른 것),
  모든 단어가 이기는 자리로 가면 패(가장 늦은 것).
- 끝까지 정해지지 않은 음절끼리의 돌림 짝(X→Y 단어와 Y→X 단어)은 적은 쪽 개수만큼 지우고
  다시 계산합니다. 더 지울 것이 없을 때까지 되풀이합니다.
- 공격 단어 = 내면 상대가 지는 자리를 받는 단어. 깊이 = 1 + 그 자리의 패 수. 깊이 1 = 한방.
- 목록은 받은 음절별로 적습니다(두음으로 낼 수 있는 단어 포함). 이기는 단어가 모두 회문
  (끝 음절의 회문: 꾐→꾐꾐, 룩→눅눅)뿐인 음절은 끄글 목록처럼 적지 않습니다.
  받을 수 없는 음절(어떤 단어도 그 음절로 끝나지 않음)도 시작 음절이 될 수 있으므로 같은 규칙으로 적습니다.

중간말잇기(--mid): 다음 사람은 끝에서 두 번째 음절을 받습니다. 나머지 규칙은 같습니다.
  2글자 단어는 첫 음절로 돌아오므로 그 음절의 회문입니다. 끄글 중간 목록과 맞추려면
  표준 어인정은 3글자 단어만(--min-len 3 --max-len 3), 복합 어인정은 2글자 이상을 씁니다.
  --dollim-out: 돌림 짝(X→Y 단어, Y→X 단어, X≠Y)을 적습니다. 계산에서 지운 짝 전부와
  끝까지 정해지지 않은 음절 사이의 짝 전부입니다.

사용
  python3 scripts/eoinjeong/build_eoin_attack.py 사전.txt -o 공격.txt --title "표준 어인정"
  python3 scripts/eoinjeong/build_eoin_attack.py 사전.txt --check 받은_공격단어_목록.txt
  python3 scripts/eoinjeong/build_eoin_attack.py 사전.txt --mid --min-len 3 --max-len 3 --check 받은_중간.txt
"""
import argparse
import collections
import hashlib
import heapq
import re
import sys
from pathlib import Path


def conv(syl):
    """받은 음절로 대신 시작할 수 있는 두음 음절(없으면 None). main.py의 dueum과 같은 규칙."""
    o = ord(syl) - 0xAC00
    if not 0 <= o <= 11171:
        return None
    c, rest = divmod(o, 588)
    j = rest // 28
    if c == 5 and j in (2, 6, 7, 12, 17, 20):   # ㄹ + ㅑㅕㅖㅛㅠㅣ → ㅇ
        return chr(0xAC00 + 11 * 588 + rest)
    if c == 5 and j in (0, 1, 8, 11, 13, 18):   # ㄹ + ㅏㅐㅗㅚㅜㅡ → ㄴ
        return chr(0xAC00 + 2 * 588 + rest)
    if c == 2 and j in (6, 12, 17, 20):         # ㄴ + ㅕㅛㅠㅣ → ㅇ
        return chr(0xAC00 + 11 * 588 + rest)
    return None


def firsts(x):
    a = conv(x)
    return (x, a) if a and a != x else (x,)


def is_hangul_word(w):
    return bool(w) and all(0xAC00 <= ord(ch) <= 0xD7A3 for ch in w)


def read_words(path):
    words, seen, bad = [], set(), 0
    with open(path, encoding="utf-8-sig") as fp:
        for line in fp:
            w = line.strip()
            if not w:
                continue
            if not is_hangul_word(w):
                bad += 1
                continue
            if w not in seen:
                seen.add(w)
                words.append(w)
    return words, bad


def last_syllable(w):
    return w[-1]


def middle_syllable(w):
    """중간말잇기: 끝에서 두 번째 음절."""
    return w[-2]


class AttackModel:
    def __init__(self, words, nx=last_syllable):
        self.words = words
        self.nx = nx            # 단어를 내면 상대가 받는 음절
        self.by_first = collections.defaultdict(list)
        for w in words:
            self.by_first[w[0]].append(w)
        self.nodes = sorted(set(nx(w) for w in words))
        self.removed = frozenset()

    def moves(self, x, removed=None):
        removed = self.removed if removed is None else removed
        out = []
        for f in firsts(x):
            out += [w for w in self.by_first.get(f, ()) if w not in removed]
        return out

    def _solve_once(self, removed):
        nx = self.nx
        cnt = {x: sum(1 for w in self.moves(x, removed) if nx(w) == x) for x in self.nodes}

        def land(w):
            y = nx(w)
            if w[0] in firsts(y):        # y의 회문: 쓰였으므로 하나 줄어듦
                return (y, (cnt[y] - 1) % 2)
            return (y, cnt[y] % 2)

        succ = {}
        for x in self.nodes:
            base = {land(w) for w in self.moves(x, removed) if nx(w) != x}
            succ[(x, 0)] = base
            succ[(x, 1)] = base | {(x, 0)}
        pred = collections.defaultdict(list)
        for s, ts in succ.items():
            for t in ts:
                pred[t].append(s)
        val, left, heap = {}, {s: len(ts) for s, ts in succ.items()}, []
        for s, n in left.items():
            if n == 0:
                val[s] = ("L", 0)
                heap.append((0, s))
        heapq.heapify(heap)
        while heap:
            _, t = heapq.heappop(heap)
            vt, dt = val[t]
            for s in pred[t]:
                if s in val:
                    continue
                if vt == "L":
                    val[s] = ("W", dt + 1)
                    heapq.heappush(heap, (dt + 1, s))
                else:
                    left[s] -= 1
                    if left[s] == 0:
                        d = max(val[u][1] for u in succ[s]) + 1
                        val[s] = ("L", d)
                        heapq.heappush(heap, (d, s))
        return val, cnt, land

    def _cancel(self, region, removed, pairs=None):
        rm = set()
        region = sorted(region)
        out = {x: self.moves(x, removed) for x in region}
        for i, x in enumerate(region):
            for y in region[i + 1:]:
                a = [w for w in out[x] if self.nx(w) == y and w not in rm]
                b = [w for w in out[y] if self.nx(w) == x and w not in rm]
                m = min(len(a), len(b))
                rm.update(a[:m])
                rm.update(b[:m])
                if pairs is not None:
                    pairs.extend(zip(a[:m], b[:m]))
        return rm

    def solve(self):
        removed = frozenset()
        rounds = 0
        self.cancelled_pairs = []
        while True:
            rounds += 1
            val, cnt, land = self._solve_once(removed)
            undecided = {x for x in self.nodes if (x, cnt[x] % 2) not in val}
            new = self._cancel(undecided, removed, self.cancelled_pairs) - removed
            if not new:
                break
            removed = frozenset(removed | new)
        self.val, self.cnt, self.land = val, cnt, land
        self.removed, self.undecided, self.rounds = removed, undecided, rounds
        return self

    def depth_of(self, w):
        """w를 내면 이기는 공격 단어일 때 깊이, 아니면 None."""
        if w in self.removed:
            return None
        v = self.val.get(self.land(w))
        return v[1] + 1 if v and v[0] == "L" else None

    def is_palindrome_type(self, w):
        """w가 받는 음절의 회문인가(그 음절을 받았을 때 낼 수 있고 그 음절로 돌아옴)."""
        return w[0] in firsts(self.nx(w))

    def attacks_received(self, x):
        """x를 받았을 때의 공격 단어 {단어: 깊이}. 회문으로만 이기는 음절은 빈 목록(끄글 목록과 같음)."""
        out = {}
        for w in self.moves(x):
            d = self.depth_of(w)
            if d is not None:
                out[w] = d
        if out and all(self.is_palindrome_type(w) for w in out):
            return {}
        return out

    def cycle_pairs(self):
        """돌림 짝 (X→Y 단어, Y→X 단어), X≠Y: 지운 짝 전부 + 끝까지 정해지지 않은 음절 사이의 짝 전부."""
        nx, none = self.nx, frozenset()
        out = {p for a, b in self.cancelled_pairs for p in ((a, b), (b, a))}
        for x in sorted(self.undecided):
            for w in self.moves(x, none):
                y = nx(w)
                if y == x or y not in self.undecided:
                    continue
                for v in self.moves(y, none):
                    if nx(v) == x:
                        out.add((w, v))
        return sorted(out)

    def all_attacks(self):
        """{받은 음절: {단어: 깊이}} — 받을 수 없는 음절(시작 음절)도 포함."""
        out = {}
        for x in sorted(set(self.nodes) | set(self.by_first)):
            a = self.attacks_received(x)
            if a:
                out[x] = a
        return out


def read_attack_list(path):
    """[음절] / 깊이 N : 단어, … 형식. {음절: {단어: 깊이}}"""
    out, sec = collections.defaultdict(dict), None
    with open(path, encoding="utf-8-sig") as fp:
        for line in fp:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("[") and s.endswith("]"):
                sec = s[1:-1]
                continue
            m = re.match(r"깊이\s*(\d+)\s*[:：]\s*(.*)", s)
            if not m or sec is None:
                continue
            d = int(m.group(1))
            for w in m.group(2).split(","):
                w = w.strip()
                if w and (w not in out[sec] or d < out[sec][w]):
                    out[sec][w] = d
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fp:
        for chunk in iter(lambda: fp.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_attack_file(path, attacks, title, dict_path, n_words, model):
    order = {}
    lines = [
        f"# {title} 공격 단어 — scripts/eoinjeong/build_eoin_attack.py 로 만들었습니다.",
        f"# 사전: {Path(dict_path).name} ({n_words:,}단어, sha256 {sha256(dict_path)[:16]})",
        f"# [음절] = 받은 음절(두음으로 낼 수 있는 단어 포함). 깊이 1 = 한방, 깊이 3·5·7… = 그 수 안에 이기는 공격.",
        f"# 정해지지 않은 음절(루트) {len(model.undecided)}개, 지운 돌림 짝 단어 {len(model.removed)}개.",
    ]
    for i, w in enumerate(model.words):
        order[w] = i
    for syl in sorted(attacks):
        lines.append(f"[{syl}]")
        by_depth = collections.defaultdict(list)
        for w, d in attacks[syl].items():
            by_depth[d].append(w)
        for d in sorted(by_depth):
            ws = sorted(by_depth[d], key=order.__getitem__)
            lines.append(f"깊이 {d} : " + ", ".join(ws))
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("dictionary")
    ap.add_argument("-o", "--out", help="만들 공격 단어 파일")
    ap.add_argument("--title", default="어인정")
    ap.add_argument("--check", help="받은 공격 단어 목록과 받은 음절별로 비교(깊이 포함)")
    ap.add_argument("--roots", help="받은 루트 단어 파일(음절 : 단어, …)과 루트 음절 비교")
    ap.add_argument("--mid", action="store_true", help="중간말잇기(끝에서 두 번째 음절로 잇기)")
    ap.add_argument("--min-len", type=int, default=1, help="이 길이 이상 단어만(중간은 2 이상)")
    ap.add_argument("--max-len", type=int, default=0, help="이 길이 이하 단어만(0 = 제한 없음)")
    ap.add_argument("--dollim-out", help="정해지지 않은 음절 사이 돌림 짝을 적을 파일")
    args = ap.parse_args()

    words, bad = read_words(args.dictionary)
    print(f"[사전] {len(words):,}단어 (한글 아닌 줄 {bad}개 제외)")
    lo = max(args.min_len, 2 if args.mid else 1)
    words = [w for w in words if len(w) >= lo and (not args.max_len or len(w) <= args.max_len)]
    if lo > 1 or args.max_len:
        print(f"[길이] {lo}~{args.max_len or '∞'}글자 단어만: {len(words):,}개")
    model = AttackModel(words, middle_syllable if args.mid else last_syllable).solve()
    print(f"[계산] {model.rounds}번 계산 · 정해지지 않은 음절 {len(model.undecided)}개 · 지운 돌림 짝 단어 {len(model.removed)}개")
    attacks = model.all_attacks()
    uniq = {w: d for a in attacks.values() for w, d in a.items()}
    print(f"[결과] 음절 {len(attacks):,}개 · 공격 단어 {len(uniq):,}개 (한방 {sum(1 for d in uniq.values() if d == 1):,}개)")
    ok = True

    if args.check:
        ref = read_attack_list(args.check)
        receivable = set(model.nodes)
        mism = []
        for x in sorted(receivable | set(ref)):
            got = model.attacks_received(x) if x in receivable else {}
            exp = ref.get(x, {})
            if got != exp:
                mism.append((x, len(got), len(exp),
                             sorted(set(got) - set(exp))[:5], sorted(set(exp) - set(got))[:5],
                             sorted(w for w in set(got) & set(exp) if got[w] != exp[w])[:5]))
        n_ref = sum(map(len, ref.values()))
        if mism:
            ok = False
            print(f"[대조] 다름: {len(mism)}개 음절")
            for row in mism[:20]:
                print("   ", row)
        else:
            print(f"[대조] 받은 목록과 같음: {len(ref)}개 음절 · {n_ref:,}개 (음절, 단어) · 깊이까지 모두 일치")

    if args.roots:
        given = set()
        with open(args.roots, encoding="utf-8-sig") as fp:
            for line in fp:
                if ":" in line:
                    given.add(line.split(":", 1)[0].strip())
        extra = given - model.undecided
        if extra:
            ok = False
            print(f"[루트] 받은 루트 음절 중 계산에서 정해진 것: {''.join(sorted(extra))}")
        else:
            print(f"[루트] 받은 루트 음절 {len(given)}개가 모두 정해지지 않은 음절({len(model.undecided)}개) 안에 있음")

    if args.out:
        write_attack_file(args.out, attacks, args.title, args.dictionary, len(words), model)
        print(f"[저장] {args.out}")

    if args.dollim_out:
        pairs = model.cycle_pairs()
        rule = "중간말잇기" if args.mid else "끝말잇기"
        lines = [f"# {args.title} {rule} 돌림 짝 — scripts/eoinjeong/build_eoin_attack.py 로 만들었습니다.",
                 f"# 사전: {Path(args.dictionary).name} (sha256 {sha256(args.dictionary)[:16]}), "
                 f"{lo}~{args.max_len or '∞'}글자 단어 {len(words):,}개",
                 f"# 돌림 짝 {len(pairs)}줄: 지운 짝 {len(model.cancelled_pairs)}쌍(양방향) + 정해지지 않은 음절 {len(model.undecided)}개 사이의 짝."
                 " 한 줄 = 앞 단어를 내면 상대가 뒤 단어로 되돌림."]
        lines += [f"{w}, {v}" for w, v in pairs]
        Path(args.dollim_out).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"[돌림] {len({x for w, _ in pairs for x in [w[0]]})}개 시작 음절 · {len(pairs)}줄 → {args.dollim_out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
