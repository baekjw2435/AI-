"""English dictionary lookup; no match history or remote dictionary requests."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
import re
import unicodedata


CLASSIC = "영어 끝말잇기"
KKUTU = "영어 끄투"
DEFAULT_PATH = Path(__file__).with_name("english_words.txt")
_LATIN = str.maketrans({"ø": "o", "ł": "l", "ß": "ss", "œ": "oe",
                       "æ": "ae", "ð": "d", "þ": "th"})


def normalize_word(value):
    """Fold a whole headword, never split accented words into fake entries."""
    text = value.strip().lstrip("\ufeff").lower().translate(_LATIN)
    text = "".join(c for c in unicodedata.normalize("NFKD", text)
                   if not unicodedata.combining(c))
    text = text.replace(".", "").replace("-", "").replace("·", "")
    return text if re.fullmatch(r"[a-z]{2,64}", text) else ""


def short_first(word):
    return len(word), word


def long_first(word):
    return -len(word), word


SHIELD_MAX = 12


@dataclass(frozen=True)
class ShieldMove:
    word: str
    legal: bool
    n: int          # ·N (그 단어 자신 제외)
    k: int          # 다음 사람이 보호막을 지키며 낼 수 있는 단어 수
    m: int          # 다음 사람이 이을 수 있는 단어 수
    tier: str       # KILL / GOOD / DRAW / BAD / BELOW


@dataclass(frozen=True)
class AttackGroups:
    kills: tuple
    attacks: tuple
    lures: tuple
    loops: tuple


class EnglishDictionary:
    def __init__(self, words):
        self.words = tuple(sorted({w for raw in words if (w := normalize_word(raw))}))
        heads, tails = defaultdict(list), defaultdict(list)
        for word in self.words:
            for length in range(1, min(3, len(word)) + 1):
                heads[word[:length]].append(word)
                tails[word[-length:]].append(word)
        self.heads = {k: tuple(v) for k, v in heads.items()}
        self.tails = {k: tuple(v) for k, v in tails.items()}
        self._build_tables()

    # ------------------------------------------------------------------
    # 영어 끄투 승패 분석 (보호막전 검색기 HTML과 같은 계산)
    #   위치 = 단어의 끝 3글자(2글자 단어는 그 단어). 3글자 이상 위치 뒤에는 끝 3글자 또는 끝 2글자로,
    #   2글자 위치 뒤에는 그 2글자로 시작하는 단어를 잇는다.
    #   ·N(w) = w 뒤에 이을 수 있는 단어 수에서 w 자신을 뺀 값 (w 는 이미 냈으니까).
    #   보호막 H 에서는 ·N ≥ H 인 단어만 낼 수 있고, 한 수마다 보호막이 1씩 줄어 0에서 멈춘다.
    # ------------------------------------------------------------------
    def _position_replies(self, pos):
        if len(pos) == 2:
            return self.heads.get(pos, ())
        two = self.heads.get(pos[1:], ())
        if pos[0] == pos[1] == pos[2]:        # aaa… 단어는 aa… 안에 이미 들어 있다
            return two
        return self.heads.get(pos, ()) + two

    def _build_tables(self):
        words = self.words
        self._pos_index, self._positions = {}, []
        for word in words:                   # 사전 순서대로 처음 나온 끝 글자 순서 (HTML과 같은 순서)
            tail = word[-3:]
            if tail not in self._pos_index:
                self._pos_index[tail] = len(self._positions)
                self._positions.append(tail)
        P = len(self._positions)
        self._word_index = {w: i for i, w in enumerate(words)}
        self._tail = [self._pos_index[w[-3:]] for w in words]
        self._replies_by_pos = [tuple(self._word_index[x] for x in self._position_replies(p))
                                for p in self._positions]
        self._deg = [len(r) for r in self._replies_by_pos]
        self._loop = []
        for word in words:                   # 그 단어 자신이 그 단어 뒤에 이을 수 있는 단어인가 (2글자 단어는 항상)
            t = word[-3:]
            self._loop.append(word.startswith(t) if len(t) == 2
                              else (word.startswith(t) or word.startswith(t[1:])))
        self._suffix2 = defaultdict(list)    # 2글자 → 그 2글자로 끝나는 3글자 위치들
        for p, pos in enumerate(self._positions):
            if len(pos) == 3:
                self._suffix2[pos[1:]].append(p)
        # 분석용 수: 2글자 위치에는 그 단어를 내야만 오므로 그 단어 자신은 이미 사용된 것으로 뺀다.
        moves = []
        for p, pos in enumerate(self._positions):
            r = self._replies_by_pos[p]
            if len(pos) == 2:
                own = self._word_index[pos]
                r = tuple(i for i in r if i != own)
            moves.append(r)
        # 유일한 다음 단어가 방금 낸 단어 자신이면(예: awl) 상대는 바로 막힌다 → 가상 '막힘' 위치.
        vdead = P
        dest = [vdead if self._deg[self._tail[i]] == 1 and self._loop[i] else self._tail[i]
                for i in range(len(words))]

        # ① 보호막 0: 원래 HTML의 역방향 승패 계산 + 돌림 홀짝 보정 (위 두 보정을 적용한 그래프에서)
        st = [0] * (P + 1)
        remaining = [len(m) for m in moves] + [0]
        loops = [0] * (P + 1)
        rev = [[] for _ in range(P + 1)]
        queue = []
        for p in range(P):
            for i in moves[p]:
                d = dest[i]
                rev[d].append(p)              # 같은 목적지로 가는 단어 수만큼 (돌림 홀짝에 쓰임)
                if d == p:
                    loops[p] += 1
            if not moves[p]:
                st[p] = -1
                queue.append(p)
        st[vdead] = -1
        queue.append(vdead)
        while queue:
            d = queue.pop()
            if st[d] == -1:
                for t in rev[d]:
                    if not st[t]:
                        st[t] = 1
                        queue.append(t)
            else:
                for t in rev[d]:
                    if st[t]:
                        continue
                    remaining[t] -= 1
                    if remaining[t] == 0:
                        st[t] = -1
                        queue.append(t)
        self.loop_fixes = 0
        changed = True
        while changed:
            changed = False
            for t in range(P):
                if st[t]:
                    continue
                dests = [dest[i] for i in moves[t]]
                if any(st[d] == -1 for d in dests):
                    st[t] = 1
                    changed = True
                elif dests and all(st[d] == 1 for d in dests):
                    st[t] = -1
                    changed = True
                elif loops[t]:
                    exits = [d for d in dests if d != t]
                    if exits and all(st[d] == 1 for d in exits):
                        st[t] = 1 if loops[t] % 2 else -1
                        self.loop_fixes += 1
                        changed = True

        # ② 보호막 1~12: 보호막 h 에서는 ·N ≥ h 인 단어만, 낸 뒤 상대는 보호막 h-1.
        best = []                            # 위치별 {목적지: 그 목적지로 가는 단어 중 가장 큰 ·N}
        for p in range(P):
            b = {}
            for i in moves[p]:
                d, n = dest[i], self._deg[self._tail[i]] - self._loop[i]
                if n > b.get(d, -1):
                    b[d] = n
            best.append(b)
        into = [[] for _ in range(P + 1)]    # 목적지 → [(위치, 가장 큰 ·N)]
        for p, b in enumerate(best):
            for d, n in b.items():
                into[d].append((p, n))
        layers = [st]
        for h in range(1, SHIELD_MAX + 1):
            prev = layers[-1]
            lose_n, draw_n = [-1] * P, [-1] * P
            for d in range(P + 1):
                s = prev[d]
                if s == 1:
                    continue
                target = lose_n if s == -1 else draw_n
                for p, n in into[d]:
                    if n > target[p]:
                        target[p] = n
            cur = [1 if lose_n[p] >= h else (0 if draw_n[p] >= h else -1) for p in range(P)]
            cur.append(-1)
            layers.append(cur)
        self._layers = layers
        self.dead_positions = sum(1 for p in range(P) if not moves[p])

    def follow_count(self, word):
        """·N: 그 단어 뒤에 이을 수 있는 단어 수 (영어 끄투, 그 단어 자신은 뺌)."""
        word = word.lower()
        i = self._word_index.get(word)
        if i is None:                         # 사전에 없는 글자: 그냥 이을 수 있는 단어 수
            return self.reply_count(word)
        return self._deg[self._tail[i]] - self._loop[i]

    def position_status(self, tail, shield=0):
        """그 끝 글자 자리에서 보호막 shield 로 둘 사람 기준 승패: 'WIN' / 'LOSS' / 'DRAW'."""
        p = self._pos_index.get(tail)
        if p is None:
            return "DRAW"
        return {1: "WIN", -1: "LOSS"}.get(self._layers[shield][p], "DRAW")

    def _holders(self, word):
        """word 가 '이을 수 있는 단어'로 들어가는 위치들."""
        out, h2 = [], word[:2]
        if h2 in self._pos_index:
            out.append(self._pos_index[h2])
        if len(word) >= 3 and word[:3] in self._pos_index:
            out.append(self._pos_index[word[:3]])
        for p in self._suffix2.get(h2, ()):
            if p not in out:
                out.append(p)
        return out

    def shield_moves(self, prefix, shield):
        """prefix 로 시작하는 단어를 보호막 shield 에서 낼 때 (사전 기준, 사용 이력 없음).

        단어마다 ShieldMove: legal(·N ≥ 보호막), n(·N), k(다음 사람이 보호막 shield-1 을
        지키며 낼 수 있는 단어 수), m(다음 사람이 이을 수 있는 단어 수), tier.
        tier: KILL(k=0, 바로 승리) / GOOD(다음 사람 패 자리) / DRAW / BAD(다음 사람 승 자리) / BELOW(미달).
        """
        if not 0 <= shield <= SHIELD_MAX:
            raise ValueError(f"보호막은 0~{SHIELD_MAX} 사이로 입력해 주세요.")
        nxt = max(0, shield - 1)
        cache = {}
        result = []
        for word in self.starting(prefix):
            i = self._word_index[word]
            t = self._tail[i]
            n = self._deg[t] - self._loop[i]
            if n < shield:
                result.append(ShieldMove(word, False, n, 0, n, "BELOW"))
                continue
            if nxt == 0:
                k = n
            else:
                if t not in cache:
                    at_least, exact = 0, Counter()
                    for x in self._replies_by_pos[t]:
                        nx = self._deg[self._tail[x]] - self._loop[x]
                        if nx >= nxt:
                            at_least += 1
                        if nx == nxt:
                            exact[self._tail[x]] += 1
                    cache[t] = (at_least, exact)
                at_least, exact = cache[t]
                k = at_least
                own = self._loop[i] and n >= nxt
                if own:                               # word 자신은 이미 냈으니 다음 사람 후보에서 빠진다
                    k -= 1
                # word 를 이을 수 있던 단어들은 ·N이 1 줄어든다: 딱 nxt 이던 단어는 보호막 미달이 된다
                k -= sum(exact.get(p, 0) for p in self._holders(word))
                if own and n == nxt:                  # word 자신을 위에서 두 번 뺀 경우 되돌림
                    k += 1
            if k == 0:
                tier = "KILL"
            else:
                tier = {-1: "GOOD", 1: "BAD"}.get(self._layers[nxt][t], "DRAW")
            result.append(ShieldMove(word, True, n, k, n, tier))
        return result

    @classmethod
    def from_file(cls, path=DEFAULT_PATH):
        with Path(path).open(encoding="utf-8-sig") as stream:
            result = cls(stream)
        if not result.words:
            raise ValueError("영어 단어 목록이 비어 있습니다.")
        return result

    def starting(self, prefix):
        prefix = prefix.lower()
        if len(prefix) <= 3:
            return self.heads.get(prefix, ())
        return tuple(w for w in self.heads.get(prefix[:3], ()) if w.startswith(prefix))

    def ending(self, suffix):
        suffix = suffix.lower()
        if len(suffix) <= 3:
            return self.tails.get(suffix, ())
        return tuple(w for w in self.tails.get(suffix[-3:], ()) if w.endswith(suffix))

    @staticmethod
    def continuation_keys(word, mode=KKUTU):
        word = word.lower()
        if len(word) < 2:
            raise ValueError("영어 단어는 2글자 이상이어야 합니다.")
        if mode == CLASSIC:
            return (word[-1],)
        if mode != KKUTU:
            raise ValueError("알 수 없는 영어 연결 규칙입니다.")
        return (word[-2:],) if len(word) == 2 else (word[-3:], word[-2:])

    def replies(self, word, mode=KKUTU):
        # Searcher semantics: all dictionary replies, including the word itself.
        # Repeated words and earlier moves are not tracked by this lookup bot.
        keys = self.continuation_keys(word, mode)
        found = set()
        for key in keys:
            found.update(self.heads.get(key, ()))
        return tuple(sorted(found))

    def reply_count(self, word, mode=KKUTU):
        keys = self.continuation_keys(word, mode)
        if len(keys) == 1:
            return len(self.heads.get(keys[0], ()))
        three, two = keys
        n2 = len(self.heads.get(two, ()))
        # If both prefixes overlap (e.g. aaa / aa), the longer prefix's set
        # is already included in the shorter prefix's set.
        return n2 if three.startswith(two) else n2 + len(self.heads.get(three, ()))

    def loops(self, prefix):
        """Return the searched connection itself: ab...ab / abc...abc."""
        return tuple(sorted((w for w in self.starting(prefix) if w.endswith(prefix.lower())),
                            key=short_first))

    def strategy_tier(self, word):
        """기본(보호막 없는) 등급: KILL(·N 0) / GOOD(다음 사람 패 자리) / DRAW / BAD(다음 사람 승 자리)."""
        word = word.lower()
        if self.follow_count(word) == 0:
            return "KILL"
        return {"LOSS": "GOOD", "WIN": "BAD"}.get(self.position_status(word[-3:]), "DRAW")

    def attacks(self, prefix):
        kills, attacks, lures = [], [], []
        for word in self.starting(prefix):
            count = self.follow_count(word)
            if count == 0:
                kills.append(word)
            elif count <= 5:
                lures.append(word)
            elif self.strategy_tier(word) == "GOOD":
                attacks.append(word)
        return AttackGroups(
            kills=tuple(sorted(kills, key=short_first)),
            attacks=tuple(sorted(attacks, key=short_first)),
            lures=tuple(sorted(lures, key=lambda w: (self.follow_count(w), len(w), w))),
            loops=self.loops(prefix),
        )
