"""어인정 사전 조회: 표준 어인정·복합 어인정 전용 채널 두 곳.

자료(봇과 같은 폴더)
  eoin_standard_words.txt / eoin_complex_words.txt    단어 목록(한 줄에 한 단어)
  eoin_standard_attack.txt / eoin_complex_attack.txt  공격 단어([받은 음절] / 깊이 N : 단어, …)
  eoin_standard_roots.txt / eoin_complex_roots.txt    루트 단어(음절 : 단어, …)
  eoin_complex_dollim.txt                             돌림 단어(한 줄에 짝 하나: 단어, 단어)
  eoin_standard_root_moves.txt                        표준 루트 음절의 첫 수 유불리(음절 | 승·패 | 이기는 수 | 지는 수)
  eoin_standard_mid_attack.txt / eoin_complex_mid_attack.txt  중간말잇기 공격 단어(끄글 목록 그대로)
  eoin_standard_mid_dollim.txt / eoin_complex_mid_dollim.txt  중간말잇기 돌림 짝

공격·돌림 파일은 scripts/eoinjeong/build_eoin_attack.py, 루트 유불리는 build_eoin_root_moves.py로 만듭니다.
기존 표준·복합 자료와 섞지 않습니다.
"""
import asyncio
from collections import Counter, defaultdict
import heapq
from pathlib import Path
import re
import unicodedata

import discord


STANDARD = "표준 어인정"
COMPLEX = "복합 어인정"
CHANNEL_MODES = {1578693344479936622: STANDARD, 1578693445495824384: COMPLEX}
DATA_FILES = {
    STANDARD: {"words": "eoin_standard_words.txt", "attack": "eoin_standard_attack.txt",
               "roots": "eoin_standard_roots.txt", "dollim": None,
               "root_moves": "eoin_standard_root_moves.txt",
               "mid_attack": "eoin_standard_mid_attack.txt", "mid_dollim": "eoin_standard_mid_dollim.txt"},
    COMPLEX: {"words": "eoin_complex_words.txt", "attack": "eoin_complex_attack.txt",
              "roots": "eoin_complex_roots.txt", "dollim": "eoin_complex_dollim.txt",
              "root_moves": None,
              "mid_attack": "eoin_complex_mid_attack.txt", "mid_dollim": "eoin_complex_mid_dollim.txt"},
}
# 중간말잇기에 쓰는 단어 길이(끄글 중간 목록과 같음): 표준 어인정은 3글자만, 복합 어인정은 2글자 이상.
MID_LENGTH = {STANDARD: (3, 3), COMPLEX: (2, None)}
DICTIONARIES = {}

# 이 채널의 명령은 다섯 개뿐입니다. 긴 이름을 먼저 확인합니다(!장문종결 → !장문).
LOOKUP_COMMANDS = ("!장문종결", "!장문", "!종결", "!공격", "!중간")
KEEP_LONGEST = 30
MAX_PAGES = 15
FIELD_CAP = 1000
LURE_MAX = 7   # 공격 단어 중 이을 수가 이 이하이면 유도로 표시합니다.
COLOR = 0xF2C94C
COLOR_MUTED = 0x9AA4B2
COLOR_MID = 0xB07CFF
COLOR_WIN = 0x2ECC71    # 루트 음절: 받은 쪽 승
COLOR_LOSE = 0xE74C3C   # 루트 음절: 받은 쪽 패


# ---------------------------------------------------------------------------
# 한글 · 표준두음법칙 (main.py의 dueum과 같은 규칙)
# ---------------------------------------------------------------------------

def is_syllable(ch):
    return 0xAC00 <= ord(ch) <= 0xD7A3


def dueum(ch):
    o = ord(ch) - 0xAC00
    if not 0 <= o <= 11171:
        return None
    c, rest = divmod(o, 588)
    j = rest // 28
    if c == 5 and j in (2, 6, 7, 12, 17, 20):
        return chr(0xAC00 + 11 * 588 + rest)
    if c == 5 and j in (0, 1, 8, 11, 13, 18):
        return chr(0xAC00 + 2 * 588 + rest)
    if c == 2 and j in (6, 12, 17, 20):
        return chr(0xAC00 + 11 * 588 + rest)
    return None


def syllable_keys(syl):
    """받은 음절로 시작할 수 있는 음절: 그 음절과 두음 음절."""
    du = dueum(syl)
    return (syl, du) if du and du != syl else (syl,)


def clean_word(raw):
    w = unicodedata.normalize("NFC", raw.strip().lstrip("﻿"))
    return w if w and all(is_syllable(ch) for ch in w) else None


# ---------------------------------------------------------------------------
# 자료
# ---------------------------------------------------------------------------

def parse_attack_lines(lines):
    """[받은 음절] / 깊이 N : 단어, … → {음절: {단어: 깊이}}"""
    out, sec = defaultdict(dict), None
    for line in lines:
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("[") and s.endswith("]"):
            sec = s[1:-1].strip()
            continue
        m = re.match(r"깊이\s*(\d+)\s*[:：]\s*(.*)", s)
        if not m or not sec:
            continue
        d = int(m.group(1))
        for raw in m.group(2).split(","):
            w = clean_word(raw)
            if w and (w not in out[sec] or d < out[sec][w]):
                out[sec][w] = d
    return dict(out)


def parse_root_lines(lines):
    """음절 : 단어, … → {음절: (단어, …)}"""
    out = {}
    for line in lines:
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, rest = line.split(":", 1)
        key = key.strip()
        words = tuple(dict.fromkeys(w for w in map(clean_word, rest.split(",")) if w))
        if len(key) == 1 and is_syllable(key) and words:
            out[key] = tuple(dict.fromkeys(out.get(key, ()) + words))
    return out


def parse_root_move_lines(lines):
    """음절 | 승·패 | 이기는 수 | 지는 수 → {음절: ('W'|'L', (이기는 수…), (지는 수…))}"""
    out = {}
    for line in lines:
        if line.lstrip().startswith("#") or line.count("|") != 3:
            continue
        key, tag, win, lose = (c.strip() for c in line.split("|"))
        if len(key) != 1 or not is_syllable(key) or tag not in ("승", "패"):
            continue
        out[key] = ("W" if tag == "승" else "L", _cell_words(win), _cell_words(lose))
    return out


def _cell_words(cell):
    if cell == "없음":
        return ()
    return tuple(dict.fromkeys(w for w in map(clean_word, cell.split(",")) if w))


def parse_dollim_lines(lines):
    """단어, 단어 (한 줄에 짝 하나) → {단어: (짝, …)}"""
    out = defaultdict(list)
    for line in lines:
        if line.lstrip().startswith("#"):
            continue
        words = [w for w in map(clean_word, re.split(r"[,\t]", line)) if w]
        if len(words) != 2 or words[0] == words[1]:
            continue
        a, b = words
        if b not in out[a]:
            out[a].append(b)
        if a not in out[b]:
            out[b].append(a)
    return {w: tuple(ps) for w, ps in out.items()}


class EoinDictionary:
    """단어 전체는 메모리에 두지 않습니다(기존 봇 자료만으로도 메모리를 많이 씁니다).
    시작 음절별 단어 수·최장 30개·끝 음절별 최장 30개·회문만 두고, !종결은 파일을 다시 읽습니다."""

    def __init__(self, mode, words, attack_lines, root_lines=(), dollim_lines=(), words_path=None,
                 root_move_lines=(), mid_attack_lines=(), mid_dollim_lines=()):
        self.mode = mode
        self.words_path = words_path
        start_count = Counter()
        heads, tails = defaultdict(list), defaultdict(list)
        palindromes, mid_palindromes = defaultdict(list), defaultdict(list)
        mid_lo, mid_hi = MID_LENGTH.get(mode, (2, None))
        mid_lo = max(mid_lo, 2)
        kept = None if words_path else []
        n = 0
        for raw in words:
            w = clean_word(raw)
            if not w:
                continue
            n += 1
            if kept is not None:
                kept.append(w)
            start_count[w[0]] += 1
            if w[0] in syllable_keys(w[-1]):
                palindromes[w[-1]].append(w)
            # 중간말잇기 회문: 받은 음절(끝에서 두 번째)로 돌아오는 단어. 2글자 단어는 모두 회문입니다.
            if len(w) >= mid_lo and (mid_hi is None or len(w) <= mid_hi) and w[0] in syllable_keys(w[-2]):
                mid_palindromes[w[-2]].append(w)
            key = (len(w), w)
            for h in (heads[w[0]], tails[w[-1]]):
                if len(h) < KEEP_LONGEST:
                    heapq.heappush(h, key)
                elif key > h[0]:
                    heapq.heapreplace(h, key)
        self.word_count = n
        self._words = kept
        self.start_count = dict(start_count)
        self.longest = {s: tuple(w for _, w in sorted(h, reverse=True)) for s, h in heads.items()}
        self.longest_end = {s: tuple(w for _, w in sorted(h, key=lambda t: (-t[0], t[1])))
                            for s, h in tails.items()}
        self.palindromes = {s: tuple(sorted(set(ws))) for s, ws in palindromes.items()}
        # 복합 어인정은 2글자 단어가 많아 음절마다 한 문자열로 묶어 둡니다(메모리 절약).
        self._mid_palindromes = {s: "\n".join(sorted(set(ws))) for s, ws in mid_palindromes.items()}
        self.attack = parse_attack_lines(attack_lines)
        self.roots = parse_root_lines(root_lines)
        self.root_moves = parse_root_move_lines(root_move_lines)
        self.dollim, self.has_dollim = self._dollim_by_first(dollim_lines)
        self.mid_attack = parse_attack_lines(mid_attack_lines)
        self.has_mid = bool(self.mid_attack)
        self.mid_dollim, _ = self._dollim_by_first(mid_dollim_lines)

    @staticmethod
    def _dollim_by_first(lines):
        dollim = parse_dollim_lines(lines)
        by_first = defaultdict(list)
        for w, partners in sorted(dollim.items()):
            for partner in partners:
                by_first[w[0]].append((w, partner))
        return dict(by_first), bool(dollim)

    @classmethod
    def from_files(cls, mode, folder=None):
        folder = Path(folder or Path(__file__).parent)
        files = DATA_FILES[mode]

        def lines(name, required):
            if not name:
                return ()
            path = folder / name
            if not path.exists():
                if required:
                    raise FileNotFoundError(f"{name} 파일이 없습니다")
                return ()
            return path.read_text(encoding="utf-8-sig").splitlines()

        words_path = folder / files["words"]
        attack, roots, dollim = lines(files["attack"], True), lines(files["roots"], False), lines(files["dollim"], False)
        extra = {"root_move_lines": lines(files.get("root_moves"), False),
                 "mid_attack_lines": lines(files.get("mid_attack"), False),
                 "mid_dollim_lines": lines(files.get("mid_dollim"), False)}
        with words_path.open(encoding="utf-8-sig") as stream:
            return cls(mode, stream, attack, roots, dollim, words_path=words_path, **extra)

    # ---- 조회 ----
    def cont(self, word):
        """이을 수: 끝 음절(두음 포함)로 시작하는 단어 수."""
        return sum(self.start_count.get(k, 0) for k in syllable_keys(word[-1]))

    def label(self, word):
        return f"{word}({self.cont(word)})"

    def analyze(self, syl):
        attacks = self.attack.get(syl, {})
        hanbang = sorted(w for w, d in attacks.items() if d == 1)
        others = sorted(w for w, d in attacks.items() if d != 1)
        lure = [w for w in others if self.cont(w) <= LURE_MAX]
        attack = [w for w in others if self.cont(w) > LURE_MAX]
        dollim, seen = [], set()
        for key in syllable_keys(syl):
            for w, partner in self.dollim.get(key, ()):
                pair = frozenset((w, partner))
                if pair not in seen:
                    seen.add(pair)
                    dollim.append((w, partner))
        moves = self.root_moves.get(syl)
        if moves:
            # 연구로 확정한 첫 수 전체(짝 단어 포함)를 유리·불리로 나눠 보여 줍니다.
            result, root_win, root_lose = moves[0], list(moves[1]), list(moves[2])
            roots = []
        else:
            result, root_win, root_lose = None, [], []
            roots = list(self.roots.get(syl, ()))
        shown = set(attacks) | {w for pair in seen for w in pair} | set(roots) | set(root_win) | set(root_lose)
        palindromes = [w for w in self.palindromes.get(syl, ()) if w not in shown]
        return {
            "hanbang": hanbang, "attack": attack, "lure": lure, "dollim": dollim,
            "palindromes": palindromes, "roots": roots,
            "root_result": result, "root_win": root_win, "root_lose": root_lose,
        }

    def mid_palindromes(self, syl):
        text = self._mid_palindromes.get(syl)
        return text.split("\n") if text else []

    def analyze_mid(self, syl):
        """중간말잇기: 한방·공격(끄글 목록, 깊이·유도 없음)·돌림·회문."""
        attacks = self.mid_attack.get(syl, {})
        hanbang = sorted(w for w, d in attacks.items() if d == 1)
        attack = sorted(w for w, d in attacks.items() if d != 1)
        dollim, seen = [], set()
        for key in syllable_keys(syl):
            for w, partner in self.mid_dollim.get(key, ()):
                pair = frozenset((w, partner))
                # 받은 음절로 되돌아오는 짝만(두음으로 낸 단어가 다른 음절로 돌아가면 돌림이 아님).
                # 공격 목록에 있는 단어는 공격으로만 보여 줍니다.
                if partner[-2] == syl and w not in attacks and pair not in seen:
                    seen.add(pair)
                    dollim.append((w, partner))
        shown = set(attacks) | {w for w, _ in dollim}
        palindromes = [w for w in self.mid_palindromes(syl) if w not in shown]
        return {"hanbang": hanbang, "attack": attack, "dollim": dollim, "palindromes": palindromes}

    def longest_from(self, syl):
        words = set()
        for key in syllable_keys(syl):
            words.update(self.longest.get(key, ()))
        return sorted(words, key=lambda w: (-len(w), w))[:KEEP_LONGEST]

    def longest_ending(self, syl):
        return list(self.longest_end.get(syl, ()))

    def ending_with(self, syl):
        """syl로 끝나는 단어 전체(짧은 순, 같은 길이는 가나다순). 파일을 다시 읽습니다."""
        if self._words is not None:
            words = [w for w in self._words if w[-1] == syl]
        else:
            words = []
            with open(self.words_path, encoding="utf-8-sig") as stream:
                for raw in stream:
                    raw = raw.rstrip("\r\n")
                    if raw.endswith(syl):
                        w = clean_word(raw)
                        if w:
                            words.append(w)
        return sorted(set(words), key=lambda w: (len(w), w))


def load_dictionaries(folder=None):
    loaded = {}
    for mode in DATA_FILES:
        try:
            d = EoinDictionary.from_files(mode, folder)
        except (OSError, UnicodeError, ValueError) as error:
            print(f"[경고] {mode} 자료 로드 실패: {error}")
            continue
        loaded[mode] = d
        n_attack = len({w for a in d.attack.values() for w in a})
        n_mid = len({w for a in d.mid_attack.values() for w in a})
        print(f"[로드] {mode} {d.word_count:,}단어 · 공격 {len(d.attack):,}음절 {n_attack:,}단어"
              f" · 루트 {len(d.roots)}음절" + (f" (유불리 {len(d.root_moves)}음절)" if d.root_moves else "")
              + (f" · 돌림 짝 {sum(len(v) for v in d.dollim.values()) // 2}개" if d.has_dollim else "")
              + (f" · 중간 공격 {len(d.mid_attack):,}음절 {n_mid:,}단어" if d.has_mid else " · 중간 자료 없음"))
    DICTIONARIES.clear()
    DICTIONARIES.update(loaded)
    return loaded


# ---------------------------------------------------------------------------
# 출력
# ---------------------------------------------------------------------------

def join_cap(items, cap, total=None):
    """쉼표로 잇되 cap 글자를 넘으면 '…외 N개'로 줄입니다."""
    total = len(items) if total is None else total
    out, used = [], 0
    for item in items:
        add = len(item) + (2 if out else 0)
        if used + add > cap - 12:
            break
        out.append(item)
        used += add
    text = ", ".join(out)
    if len(out) < total:
        text += f" …외 {total - len(out)}개"
    return text



def ranked_lines(words, cap=3900):
    """'1. 단어  `N자`' 줄을 cap 글자 안에서(아주 긴 단어가 많아도 디스코드 한도를 넘지 않게)."""
    lines, used = [], 0
    for i, w in enumerate(words):
        line = f"**{i + 1}.** {w}  `{len(w)}자`"
        if used + len(line) + 1 > cap:
            lines.append(f"…외 {len(words) - i}개")
            break
        lines.append(line)
        used += len(line) + 1
    return "\n".join(lines)


def stamp(embed, mode, extra=""):
    embed.set_footer(text=f"{mode} 사전 · 표준두음법칙 적용 · 괄호 안 숫자 = 이을 수 · 유도 = 이을 수 {LURE_MAX} 이하인 공격 단어" + extra)
    return embed


def stamp_mid(embed, mode):
    lo, hi = MID_LENGTH.get(mode, (2, None))
    rule = f"{lo}글자 단어만" if lo == hi else f"{max(lo, 2)}글자 이상"
    embed.set_footer(text=f"{mode} 사전 · 중간말잇기(끝에서 두 번째 음절로 잇기, {rule}) · 표준두음법칙 적용")
    return embed


def dollim_words(pairs):
    """돌림으로 낼 수 있는 단어(중복 없이)."""
    return list(dict.fromkeys(w for w, _ in pairs))


def dollim_items(pairs):
    """[(단어, 짝)] → ['단어1·단어2 ↔ 짝1·짝2', …]. 되돌리는 짝이 같은 단어끼리 묶습니다."""
    partners = {}
    for w, partner in pairs:
        partners.setdefault(w, []).append(partner)
    groups = {}
    for w, ps in partners.items():
        groups.setdefault(tuple(ps), []).append(w)
    return [f"{'·'.join(ws)} ↔ {'·'.join(ps)}" for ps, ws in groups.items()]


def unavailable_embed(mode):
    return discord.Embed(title=f"{mode} 자료를 불러오지 못했습니다",
                         description="운영자가 배포 로그를 확인해야 합니다.", color=COLOR_MUTED)


def embed_analysis(dic, syl):
    r = dic.analyze(syl)
    counts = [f"⚡ 한방 **{len(r['hanbang'])}**", f"🗡️ 공격 **{len(r['attack'])}**", f"🎣 유도 **{len(r['lure'])}**"]
    if dic.has_dollim:
        counts.append(f"🔄 돌림 **{len(dollim_words(r['dollim']))}**")
    counts.append(f"🔁 회문 **{len(r['palindromes'])}**")
    if r["root_result"]:
        counts.append(f"🟢 루트 유리 **{len(r['root_win'])}**")
        counts.append(f"🔴 루트 불리 **{len(r['root_lose'])}**")
    elif r["roots"]:
        counts.append(f"🧭 루트 **{len(r['roots'])}**")
    if not any(r.values()):
        return stamp(discord.Embed(
            title=f"{syl} → 해당 단어가 없습니다",
            description="한방·공격·유도·회문이 모두 없어 양보하시는 편이 좋습니다.", color=COLOR_MUTED), dic.mode)
    color = {"W": COLOR_WIN, "L": COLOR_LOSE}.get(r["root_result"], COLOR)
    e = discord.Embed(title=f"🎯  '{syl}' 분석 · {dic.mode}", description=" · ".join(counts), color=color)
    if r["hanbang"]:
        e.add_field(name=f"⚡ 한방 · {len(r['hanbang'])}개",
                    value=join_cap([dic.label(w) for w in r["hanbang"]], FIELD_CAP), inline=False)
    if r["attack"]:
        e.add_field(name=f"🗡️ 공격 · {len(r['attack'])}개",
                    value=join_cap([dic.label(w) for w in r["attack"]], FIELD_CAP), inline=False)
    if r["lure"]:
        e.add_field(name=f"🎣 유도 · {len(r['lure'])}개",
                    value=join_cap([dic.label(w) for w in r["lure"]], FIELD_CAP), inline=False)
    if r["dollim"]:
        e.add_field(name=f"🔄 돌림 · {len(dollim_words(r['dollim']))}개",
                    value=join_cap(dollim_items(r["dollim"]), FIELD_CAP), inline=False)
    if r["palindromes"]:
        e.add_field(name=f"🔁 회문 · {len(r['palindromes'])}개",
                    value=join_cap([dic.label(w) for w in r["palindromes"]], FIELD_CAP), inline=False)
    if r["root_result"]:
        for key, name in (("root_win", "🟢 루트 유리"), ("root_lose", "🔴 루트 불리")):
            words = r[key]
            e.add_field(name=f"{name} · {len(words)}개",
                        value=join_cap([dic.label(w) for w in words], FIELD_CAP) if words else "없음", inline=False)
        who = "받은 쪽이 이깁니다" if r["root_result"] == "W" else "받은 쪽이 집니다(어느 수를 둬도 짐)"
        e.add_field(name="안내", value=(
            f"'{syl}'은(는) 루트 음절입니다. 아무 단어도 안 쓴 채 받으면 **{who}**(확정).\n"
            "🟢 유리 = 두면 이기는 수 · 🔴 불리 = 두면 지는 수. 이미 쓴 단어가 있으면 달라질 수 있습니다."), inline=False)
    elif r["roots"]:
        e.add_field(name=f"🧭 루트 단어 · {len(r['roots'])}개",
                    value=join_cap([dic.label(w) for w in r["roots"]], FIELD_CAP), inline=False)
        e.add_field(name="안내", value=(f"'{syl}'은(는) 루트 음절입니다. 승패가 바로 정해지지 않는 음절이라 공격 단어가 없습니다. "
                                       "이 사전의 루트 유불리 자료는 아직 없습니다."), inline=False)
    return stamp(e, dic.mode)


def embed_mid(dic, syl):
    """!중간: 한방·공격·돌림·회문. 깊이와 유도는 보여 주지 않습니다."""
    if not dic.has_mid:
        return discord.Embed(title=f"{dic.mode} 중간말잇기 자료를 불러오지 못했습니다",
                             description="운영자가 배포 로그를 확인해야 합니다.", color=COLOR_MUTED)
    r = dic.analyze_mid(syl)
    if not any(r.values()):
        return stamp_mid(discord.Embed(
            title=f"{syl} → 중간말잇기 해당 단어가 없습니다",
            description="한방·공격·돌림·회문이 모두 없어 양보하시는 편이 좋습니다.", color=COLOR_MUTED), dic.mode)
    counts = [f"⚡ 한방 **{len(r['hanbang'])}**", f"🗡️ 공격 **{len(r['attack'])}**",
              f"🔄 돌림 **{len(dollim_words(r['dollim']))}**", f"🔁 회문 **{len(r['palindromes'])}**"]
    e = discord.Embed(title=f"🔗  '{syl}' 중간말잇기 · {dic.mode}", description=" · ".join(counts), color=COLOR_MID)
    if r["hanbang"]:
        e.add_field(name=f"⚡ 한방 · {len(r['hanbang'])}개", value=join_cap(r["hanbang"], FIELD_CAP), inline=False)
    if r["attack"]:
        e.add_field(name=f"🗡️ 공격 · {len(r['attack'])}개", value=join_cap(r["attack"], FIELD_CAP), inline=False)
    if r["dollim"]:
        e.add_field(name=f"🔄 돌림 · {len(dollim_words(r['dollim']))}개",
                    value=join_cap(dollim_items(r["dollim"]), FIELD_CAP), inline=False)
    if r["palindromes"]:
        e.add_field(name=f"🔁 회문 · {len(r['palindromes'])}개",
                    value=join_cap(r["palindromes"], FIELD_CAP), inline=False)
    return stamp_mid(e, dic.mode)



def embed_longest(dic, syl):
    words = dic.longest_from(syl)
    if not words:
        return stamp(discord.Embed(title=f"{syl} → 단어가 없습니다", color=COLOR_MUTED), dic.mode)
    return stamp(discord.Embed(title=f"📏  '{syl}' 로 시작하는 최장 단어 TOP {len(words)} · {dic.mode}",
                               description=ranked_lines(words), color=0x5AC8FA), dic.mode)


def embed_longest_end(dic, syl):
    words = dic.longest_ending(syl)
    if not words:
        return stamp(discord.Embed(title=f"-{syl} 로 끝나는 단어가 없습니다", color=COLOR_MUTED), dic.mode)
    return stamp(discord.Embed(title=f"📏🏁  '-{syl}' 로 끝나는 최장 단어 TOP {len(words)} · {dic.mode}",
                               description=ranked_lines(words), color=0x00C2A8), dic.mode)


def ending_embeds(dic, syl):
    words = dic.ending_with(syl)
    if not words:
        return [stamp(discord.Embed(title=f"-{syl} 로 끝나는 단어가 없습니다", color=COLOR_MUTED), dic.mode)]
    pages, cur, used = [], [], 0
    for w in words:
        if used + len(w) + 2 > 3600 and cur:
            pages.append(cur)
            cur, used = [], 0
        cur.append(w)
        used += len(w) + 2
    if cur:
        pages.append(cur)
    total, shown, embeds = len(words), 0, []
    for i, page in enumerate(pages[:MAX_PAGES]):
        shown += len(page)
        title = f"🏁  '-{syl}' 로 끝나는 단어 · {total}개 · {dic.mode}"
        if len(pages) > 1:
            title += f"  ({i + 1}/{min(len(pages), MAX_PAGES)})"
        embeds.append(stamp(discord.Embed(title=title, description=", ".join(page), color=0x00C2A8), dic.mode))
    if len(pages) > MAX_PAGES:
        embeds.append(stamp(discord.Embed(
            description=f"…그 외 {total - shown}개가 더 있습니다. 너무 많아 {MAX_PAGES}개 메시지까지만 표시합니다.",
            color=COLOR_MUTED), dic.mode))
    return embeds



def parse_command(content):
    """(명령, 글자, 오류)"""
    for command in LOOKUP_COMMANDS:
        if content.startswith(command):
            arg = unicodedata.normalize("NFC", content[len(command):].strip())
            if not arg:
                return command, None, f"사용법은 `{command} <글자>` 입니다. 예를 들어 `{command} 기` 처럼 입력해 주세요."
            if not is_syllable(arg[0]):
                return command, None, f"완성된 한 글자를 입력해 주세요. 예를 들어 `{command} 기` 처럼 입력해 주세요."
            return command, arg[0], None
    return None, None, None


async def handle_message(message):
    """어인정 채널 메시지를 처리합니다. 다섯 명령(!공격 !중간 !장문 !장문종결 !종결) 말고는 응답하지 않습니다."""
    mode = CHANNEL_MODES.get(message.channel.id)
    if mode is None or message.author.bot or message.guild is None:
        return False
    command, syl, error = parse_command(message.content.strip())
    if command is None:
        return False
    if error:
        await message.channel.send(error)
        return True
    dic = DICTIONARIES.get(mode)
    if dic is None:
        await message.channel.send(embed=unavailable_embed(mode))
        return True
    if command == "!공격":
        await message.channel.send(embed=embed_analysis(dic, syl))
    elif command == "!중간":
        await message.channel.send(embed=embed_mid(dic, syl))
    elif command == "!장문":
        await message.channel.send(embed=embed_longest(dic, syl))
    elif command == "!장문종결":
        await message.channel.send(embed=embed_longest_end(dic, syl))
    else:
        # 파일을 다시 읽으므로 다른 메시지 처리를 막지 않게 따로 돌립니다.
        for embed in await asyncio.to_thread(ending_embeds, dic, syl):
            await message.channel.send(embed=embed)
    return True
