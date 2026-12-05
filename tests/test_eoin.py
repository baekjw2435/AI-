"""어인정 조회: 공격 단어 계산 규칙, 자료 파일, 전용 채널 처리."""
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock

import eoin_bot as bot

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "eoinjeong"))
import build_eoin_attack as gen  # noqa: E402

GIVEN_STANDARD_ATTACK = ROOT / "eoinjeong_root" / "shield" / "source" / "공격단어_목록.txt"
RESULTS_TABLE = ROOT / "eoinjeong_root" / "RESULTS_KO.md"
HAVE_DATA = all((ROOT / f).exists() for files in bot.DATA_FILES.values() for f in files.values() if f)
HAVE_STUDY = all((ROOT / p).exists() for p in ("eoinjeong_root/results/first/res", "eoinjeong_root/words_621.txt",
                                               "guopsaem_root/verifier_v3/verify_v3.py"))


def solve(words):
    return gen.AttackModel(list(words)).solve()


class RuleTests(unittest.TestCase):
    def test_hanbang_and_depth(self):
        m = solve(["가마", "마바", "바사"])
        self.assertEqual(m.all_attacks(), {"바": {"바사": 1}, "가": {"가마": 3}})

    def test_palindrome_parity(self):
        # 꾐 회문이 짝수면 서로 지워져 꾐은 지는 음절 → 가꾐은 한방
        self.assertEqual(solve(["가꾐", "꾐꾐", "꾐꾐꾐"]).all_attacks(), {"가": {"가꾐": 1}})
        # 홀수면 꾐을 받은 쪽이 회문으로 이김 → 가꾐은 공격이 아님. 회문뿐인 꾐 자리도 적지 않음
        m = solve(["가꾐", "꾐꾐"])
        self.assertEqual(m.all_attacks(), {})
        self.assertEqual(m.attacks_received("꾐"), {})

    def test_dueum_palindrome_is_used_up(self):
        # 롬을 받으면 놈으로도 시작할 수 있다. 롬에서 놈놈을 내면 놈의 회문이 쓰였으므로
        # 상대는 회문 없는 놈(놈가 → 이기는 가)만 받아 진다.
        m = solve(["롬다", "놈놈", "놈가", "가다"])
        self.assertEqual(m.attacks_received("롬"), {"롬다": 1, "놈놈": 3})
        self.assertEqual(m.attacks_received("놈"), {})
        self.assertEqual(m.attacks_received("가"), {"가다": 1})

    def test_dollim_pair_between_undecided_syllables_cancels(self):
        m = solve(["갑을", "을갑", "가갑"])
        self.assertEqual(m.removed, frozenset({"갑을", "을갑"}))
        self.assertEqual(m.all_attacks(), {"가": {"가갑": 1}})
        self.assertEqual(m.undecided, set())

    def test_mid_rule_two_letter_word_returns_first_syllable(self):
        mid = gen.middle_syllable
        m = gen.AttackModel(["가나다", "다라마"], mid).solve()
        self.assertEqual(m.all_attacks(), {"가": {"가나다": 1}, "다": {"다라마": 1}})
        # 나가는 나로 돌아오는 나의 회문. 라를 받으면 두음으로 나가를 내 이기므로 다라마도 공격이 아님
        m = gen.AttackModel(["가나다", "다라마", "나가"], mid).solve()
        self.assertEqual(m.all_attacks(), {})
        self.assertTrue(m.is_palindrome_type("나가"))

    def test_cycle_pairs_include_cancelled_pairs(self):
        m = gen.AttackModel(["갑을병", "을갑정", "을갑무", "가갑나"], gen.middle_syllable).solve()
        self.assertEqual(m.removed, frozenset({"갑을병", "을갑정"}))
        self.assertEqual(m.all_attacks(), {"가": {"가갑나": 1}, "을": {"을갑무": 1}})
        self.assertEqual(m.cycle_pairs(), [("갑을병", "을갑정"), ("을갑정", "갑을병")])

    def test_attack_file_round_trip(self):
        m = solve(["가마", "마바", "바사", "롬다", "놈놈", "놈가", "가다"])
        with tempfile.TemporaryDirectory() as tmp:
            dic = Path(tmp) / "d.txt"
            dic.write_text("\n".join(m.words), encoding="utf-8")
            out = Path(tmp) / "a.txt"
            gen.write_attack_file(out, m.all_attacks(), "시험", dic, len(m.words), m)
            self.assertEqual(bot.parse_attack_lines(out.read_text(encoding="utf-8").splitlines()), m.all_attacks())


def _main_dueum():
    """main.py의 dueum 함수만 읽어 옵니다(디스코드 연결 없이)."""
    import ast
    tree = ast.parse((ROOT / "main.py").read_text(encoding="utf-8"))
    ns = {}
    nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("dec", "dueum")]
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "main.py", "exec"), ns)
    return ns["dueum"]


class DueumTests(unittest.TestCase):
    def test_same_rule_in_main_bot_and_generator(self):
        main_dueum = _main_dueum()
        for o in range(11172):
            ch = chr(0xAC00 + o)
            self.assertEqual(bot.dueum(ch), main_dueum(ch), ch)
            self.assertEqual(gen.conv(ch), main_dueum(ch), ch)


@unittest.skipUnless(HAVE_DATA, "어인정 자료 파일이 없습니다")
class DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.models, cls.words, cls.mid_models = {}, {}, {}
        for mode, files in bot.DATA_FILES.items():
            words, bad = gen.read_words(ROOT / files["words"])
            cls.words[mode] = (words, bad)
            cls.models[mode] = gen.AttackModel(words).solve()
            lo, hi = bot.MID_LENGTH[mode]
            mid_words = [w for w in words if len(w) >= lo and (hi is None or len(w) <= hi)]
            cls.mid_models[mode] = gen.AttackModel(mid_words, gen.middle_syllable).solve()

    def test_word_files_are_clean(self):
        for mode, files in bot.DATA_FILES.items():
            raw = [w.strip() for w in (ROOT / files["words"]).read_text(encoding="utf-8-sig").splitlines() if w.strip()]
            words, bad = self.words[mode]
            self.assertEqual(bad, 0, mode)
            self.assertEqual(len(raw), len(words), f"{mode}: 중복 단어")

    @unittest.skipUnless(GIVEN_STANDARD_ATTACK.exists(), "받은 표준 어인정 공격 목록이 없습니다")
    def test_standard_matches_given_attack_list_exactly(self):
        m = self.models[bot.STANDARD]
        given = gen.read_attack_list(GIVEN_STANDARD_ATTACK)
        self.assertLessEqual(set(given), set(m.nodes))
        for x in m.nodes:
            self.assertEqual(m.attacks_received(x), given.get(x, {}), x)
        self.assertEqual(sum(map(len, given.values())), 10579)

    def test_committed_attack_files_are_generator_output(self):
        for mode, files in bot.DATA_FILES.items():
            committed = bot.parse_attack_lines((ROOT / files["attack"]).read_text(encoding="utf-8").splitlines())
            self.assertEqual(committed, self.models[mode].all_attacks(), mode)

    def test_root_syllables_are_undecided(self):
        for mode, files in bot.DATA_FILES.items():
            roots = bot.parse_root_lines((ROOT / files["roots"]).read_text(encoding="utf-8-sig").splitlines())
            self.assertTrue(roots)
            self.assertLessEqual(set(roots), self.models[mode].undecided, mode)
        self.assertEqual(len(self.models[bot.STANDARD].undecided), 173)

    def test_complex_root_words_match_calculation(self):
        """받은 복합 어인정 루트 단어 = 정해지지 않은 음절로 가는 단어(돌림 짝 단어 제외)."""
        m = self.models[bot.COMPLEX]
        files = bot.DATA_FILES[bot.COMPLEX]
        roots = bot.parse_root_lines((ROOT / files["roots"]).read_text(encoding="utf-8-sig").splitlines())
        dollim = bot.parse_dollim_lines((ROOT / files["dollim"]).read_text(encoding="utf-8-sig").splitlines())
        for x, listed in roots.items():
            calc = {w for w in m.moves(x) if w[-1] in m.undecided and w not in dollim}
            self.assertEqual(set(listed), calc, x)

    def test_standard_mid_matches_given_list_exactly(self):
        """받은 표준 중간 목록 = 3글자 단어만 쓴 중간말잇기 계산(받을 수 있는 음절 전부, 깊이까지)."""
        m = self.mid_models[bot.STANDARD]
        given = gen.read_attack_list(ROOT / bot.DATA_FILES[bot.STANDARD]["mid_attack"])
        self.assertLessEqual(set(given), set(m.nodes))
        for x in m.nodes:
            self.assertEqual(m.attacks_received(x), given.get(x, {}), x)
        self.assertEqual(len(given), 641)

    def test_mid_dollim_files_are_generator_output(self):
        for mode, files in bot.DATA_FILES.items():
            committed = [tuple(t.strip() for t in line.split(","))
                         for line in (ROOT / files["mid_dollim"]).read_text(encoding="utf-8").splitlines()
                         if line and not line.startswith("#")]
            self.assertEqual(committed, self.mid_models[mode].cycle_pairs(), mode)

    def test_mid_dollim_pairs_are_two_cycles_and_not_attack_words(self):
        for mode, files in bot.DATA_FILES.items():
            given = gen.read_attack_list(ROOT / files["mid_attack"])
            dollim = bot.parse_dollim_lines((ROOT / files["mid_dollim"]).read_text(encoding="utf-8").splitlines())
            self.assertTrue(dollim, mode)
            for a, partners in dollim.items():
                for b in partners:
                    self.assertNotEqual(a[-2], b[-2], (a, b))
                    self.assertIn(b[0], gen.firsts(a[-2]), (a, b))
                    self.assertIn(a[0], gen.firsts(b[-2]), (a, b))
            words = {w for a in given.values() for w in a}
            # 표준은 계산이 끄글 목록과 같아 겹치지 않음. 복합은 끄글과 다른 음절(싯 등) 때문에 느싯과 하나가 겹치며,
            # 봇은 공격 목록에 있는 단어를 돌림에 넣지 않습니다.
            self.assertEqual(words & set(dollim), set() if mode == bot.STANDARD else {"느싯과"}, mode)

    def test_dollim_pairs_are_two_cycles(self):
        files = bot.DATA_FILES[bot.COMPLEX]
        dollim = bot.parse_dollim_lines((ROOT / files["dollim"]).read_text(encoding="utf-8-sig").splitlines())
        words = set(self.words[bot.COMPLEX][0])
        self.assertEqual(sum(map(len, dollim.values())) // 2, 21)
        for a, partners in dollim.items():
            self.assertIn(a, words)
            for b in partners:
                self.assertIn(b[0], gen.firsts(a[-1]), (a, b))
                self.assertIn(a[0], gen.firsts(b[-1]), (a, b))


def research_table():
    """RESULTS_KO.md 2절 표: {음절: (받은 쪽, 이기는 수, 지는 수)}"""
    rows = {}
    for line in RESULTS_TABLE.read_text(encoding="utf-8").splitlines():
        if line.startswith("## 3."):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0] not in ("음절", "---"):
            rows[cells[0]] = tuple(cells[1:])
    return rows


@unittest.skipUnless(HAVE_DATA and RESULTS_TABLE.exists(), "표준 어인정 루트 연구 자료가 없습니다")
class RootMoveTests(unittest.TestCase):
    def setUp(self):
        files = bot.DATA_FILES[bot.STANDARD]
        self.text = (ROOT / files["root_moves"]).read_text(encoding="utf-8")
        self.moves = bot.parse_root_move_lines(self.text.splitlines())
        self.roots = bot.parse_root_lines((ROOT / files["roots"]).read_text(encoding="utf-8-sig").splitlines())

    def test_same_as_research_table(self):
        table = research_table()
        self.assertEqual(len(table), 173)
        for syl, (tag, win, lose) in table.items():
            result, wins, loses = self.moves[syl]
            self.assertEqual(("승" if result == "W" else "패", ", ".join(wins) or "없음", ", ".join(loses) or "없음"),
                             (tag, win, lose), syl)
        self.assertEqual(sum(r[0] == "W" for r in self.moves.values()), 97)
        self.assertEqual(sum(len(r[1]) + len(r[2]) for r in self.moves.values()), 621)

    def test_covers_every_root_syllable_and_word(self):
        self.assertEqual(set(self.moves), set(self.roots))
        for syl, words in self.roots.items():
            _, wins, loses = self.moves[syl]
            self.assertLessEqual(set(words), set(wins) | set(loses), syl)
            self.assertFalse(set(wins) & set(loses), syl)
        self.assertEqual(self.moves["즈"], ("W", ("즈보우몬", "즈브스킨"), ()))

    @unittest.skipUnless(HAVE_STUDY, "연구 결과 원본이 없습니다")
    def test_committed_file_is_builder_output(self):
        import build_eoin_root_moves as roots_builder
        rows = roots_builder.build()
        body = [line for line in self.text.splitlines() if not line.startswith("#")]
        self.assertEqual(body, [f"{s} | {t} | {', '.join(w) or '없음'} | {', '.join(l) or '없음'}" for s, t, w, l in rows])


SMALL_WORDS = ["가마", "마바", "바사", "롬다", "놈놈", "놈가", "가다", "가가", "가나다가", "낭랑", "랑척", "척랑",
               "가나다라마바사아자차", "마가"]
SMALL_ATTACK = ["[가]", "깊이 1 : 가다", "깊이 3 : 가마", "[롬]", "깊이 1 : 롬다", "깊이 3 : 놈놈", "[바]", "깊이 1 : 바사"]


def small_dictionary(path=None):
    return bot.EoinDictionary(bot.COMPLEX, SMALL_WORDS, SMALL_ATTACK,
                              ["척 : 척랑, 랑척"], ["랑척, 척랑", "척랑, 랑척"], words_path=path)


class DictionaryTests(unittest.TestCase):
    def test_analysis_fields(self):
        d = small_dictionary()
        r = d.analyze("가")
        self.assertEqual(r["hanbang"], ["가다"])
        self.assertEqual(r["attack"], [])
        self.assertEqual(r["lure"], ["가마"])   # 마로 이을 단어 2개 → 유도
        self.assertEqual(r["palindromes"], ["가가", "가나다가"])
        r = d.analyze("롬")
        self.assertEqual(r["lure"], ["놈놈"])
        # 랑을 받으면 낭으로도 시작: 회문 낭랑, 돌림 짝은 한 번만
        r = d.analyze("랑")
        self.assertEqual(r["dollim"], [("랑척", "척랑")])
        self.assertEqual(r["palindromes"], ["낭랑"])
        self.assertEqual(d.analyze("척")["roots"], ["척랑", "랑척"])

    def test_lure_is_attack_with_seven_or_fewer_continuations(self):
        words = ["가다", "가라"] + [f"다{c}" for c in "가나다라마바사아"] + [f"라{c}" for c in "가나다라마바사"]
        d = bot.EoinDictionary(bot.STANDARD, words, ["[가]", "깊이 3 : 가다, 가라", "깊이 1 : 가가"])
        self.assertEqual((d.cont("가다"), d.cont("가라")), (8, 7))
        r = d.analyze("가")
        self.assertEqual((r["attack"], r["lure"], r["hanbang"]), (["가다"], ["가라"], ["가가"]))
        e = bot.embed_analysis(d, "가")
        self.assertEqual([f.name for f in e.fields][:3], ["⚡ 한방 · 1개", "🗡️ 공격 · 1개", "🎣 유도 · 1개"])
        text = " ".join([e.title, e.description, e.footer.text] + [f.name + f.value for f in e.fields])
        self.assertNotIn("깊이", text)

    def test_root_moves_split_into_good_and_bad(self):
        moves = ["# 주석", "즈 | 승 | 즈보우몬, 즈브스킨 | 없음", "쇄 | 패 | 없음 | 쇄쇄, 쇄립"]
        d = bot.EoinDictionary(bot.STANDARD, ["즈보우몬", "즈브스킨", "쇄쇄", "쇄립", "몬드"], ["[가]", "깊이 1 : 가다"],
                               ["즈 : 즈보우몬"], root_move_lines=moves)
        r = d.analyze("즈")
        self.assertEqual((r["root_result"], r["root_win"], r["root_lose"], r["roots"]),
                         ("W", ["즈보우몬", "즈브스킨"], [], []))
        e = bot.embed_analysis(d, "즈")
        names = [f.name for f in e.fields]
        self.assertEqual(names, ["🟢 루트 유리 · 2개", "🔴 루트 불리 · 0개", "안내"])
        self.assertEqual(e.fields[0].value, "즈보우몬(1), 즈브스킨(0)")
        self.assertEqual(e.fields[1].value, "없음")
        self.assertIn("받은 쪽이 이깁니다", e.fields[2].value)
        self.assertEqual(e.color.value, bot.COLOR_WIN)
        r = d.analyze("쇄")
        self.assertEqual((r["root_result"], r["root_win"], r["root_lose"], r["palindromes"]), ("L", [], ["쇄쇄", "쇄립"], []))
        e = bot.embed_analysis(d, "쇄")
        self.assertEqual(e.color.value, bot.COLOR_LOSE)
        self.assertIn("받은 쪽이 집니다", e.fields[-1].value)
        # 유불리 자료가 없는 사전(복합)은 루트 단어만
        e = bot.embed_analysis(small_dictionary(), "척")
        self.assertEqual([f.name for f in e.fields][-2:], ["🧭 루트 단어 · 2개", "안내"])
        self.assertIn("유불리 자료는 아직 없습니다", e.fields[-1].value)

    def test_mid_analysis(self):
        words = ["가나다", "가가라", "가가", "나가나", "가나", "나라가", "라나다", "가다라마", "가가가가"]
        mid_attack = ["[가]", "깊이 1 : 가나다", "깊이 5 : 가다라마"]
        mid_dollim = ["# 주석", "가나다, 나가나", "나라가, 라나다", "라나다, 나라가"]
        std = bot.EoinDictionary(bot.STANDARD, words, ["[가]", "깊이 1 : 가다"],
                                 mid_attack_lines=mid_attack, mid_dollim_lines=mid_dollim)
        cpx = bot.EoinDictionary(bot.COMPLEX, words, ["[가]", "깊이 1 : 가다"],
                                 mid_attack_lines=mid_attack, mid_dollim_lines=mid_dollim)
        # 표준 중간은 3글자 단어만: 가가라(→가)만 회문. 복합은 2글자(가가·가나)와 긴 단어도 회문
        self.assertEqual(std.analyze_mid("가"), {"hanbang": ["가나다"], "attack": ["가다라마"], "dollim": [],
                                                 "palindromes": ["가가라"]})
        self.assertEqual(cpx.analyze_mid("가")["palindromes"], ["가가", "가가가가", "가가라", "가나"])
        # 라를 받아 라나다(→나)를 내면 상대가 나라가로 라를 돌려줍니다. 라에서 두음으로 낸 나라가는 라로 돌아오는 회문
        self.assertEqual(std.analyze_mid("라"), {"hanbang": [], "attack": [], "dollim": [("라나다", "나라가")],
                                                 "palindromes": ["나라가"]})
        self.assertEqual(std.analyze_mid("나")["dollim"], [("나가나", "가나다"), ("나라가", "라나다")])
        # 공격 목록에 있는 단어(가나다)는 돌림에 넣지 않습니다
        self.assertEqual(std.analyze_mid("가")["dollim"], [])
        e = bot.embed_mid(std, "가")
        self.assertIn("중간말잇기", e.title)
        self.assertEqual([f.name for f in e.fields], ["⚡ 한방 · 1개", "🗡️ 공격 · 1개", "🔁 회문 · 1개"])
        text = " ".join([e.title, e.description, e.footer.text] + [f.name + f.value for f in e.fields])
        for banned in ("깊이", "유도", "(1)"):
            self.assertNotIn(banned, text)
        self.assertIn("3글자 단어만", e.footer.text)
        self.assertIn("2글자 이상", bot.embed_mid(cpx, "가").footer.text)
        e = bot.embed_mid(std, "나")
        self.assertEqual(e.fields[0].name, "🔄 돌림 · 2개")
        self.assertEqual(e.fields[0].value, "나가나 ↔ 가나다, 나라가 ↔ 라나다")
        self.assertIn("해당 단어가 없습니다", bot.embed_mid(std, "힣").title)
        self.assertIn("불러오지 못했습니다", bot.embed_mid(small_dictionary(), "가").title)

    def test_dollim_items_group_shared_partners(self):
        pairs = [("혼합기", "합혼목"), ("혼합눈", "합혼목"), ("혼약자", "약혼기"), ("혼약자", "약혼녀")]
        self.assertEqual(bot.dollim_items(pairs), ["혼합기·혼합눈 ↔ 합혼목", "혼약자 ↔ 약혼기·약혼녀"])
        self.assertEqual(bot.dollim_words(pairs), ["혼합기", "혼합눈", "혼약자"])

    def test_continuation_counts_include_dueum(self):
        d = small_dictionary()
        self.assertEqual(d.cont("가나다라"), d.start_count.get("라", 0) + d.start_count.get("나", 0))
        self.assertEqual(d.label("바사"), "바사(0)")

    def test_longest_and_ending(self):
        d = small_dictionary()
        self.assertEqual(d.longest_from("가")[0], "가나다라마바사아자차")
        self.assertEqual(d.longest_ending("가"), ["가나다가", "가가", "놈가", "마가"])
        self.assertEqual(d.ending_with("가"), ["가가", "놈가", "마가", "가나다가"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "w.txt"
            path.write_text("\n".join(SMALL_WORDS) + "\n", encoding="utf-8")
            with path.open(encoding="utf-8") as stream:
                f = bot.EoinDictionary(bot.COMPLEX, stream, SMALL_ATTACK, words_path=path)
            self.assertEqual(f.ending_with("가"), d.ending_with("가"))
            self.assertEqual(f.word_count, len(SMALL_WORDS))

    def test_empty_results(self):
        d = small_dictionary()
        self.assertIn("해당 단어가 없습니다", bot.embed_analysis(d, "힣").title)
        self.assertIn("단어가 없습니다", bot.embed_longest(d, "힣").title)
        self.assertIn("없습니다", bot.embed_longest_end(d, "힣").title)
        self.assertEqual(len(bot.ending_embeds(d, "힣")), 1)

    def test_large_lists_fit_discord_limits(self):
        words = [f"가{'나' * k}다" for k in range(1, 400)] + [f"가{'바' * k}가" for k in range(1, 400)]
        attack = ["[가]", "깊이 1 : " + ", ".join(words[:200]), "깊이 3 : " + ", ".join(words[200:300]),
                  "깊이 5 : " + ", ".join(words[300:399])]
        d = bot.EoinDictionary(bot.STANDARD, words, attack)
        for e in (bot.embed_analysis(d, "가"), bot.embed_longest(d, "가"), bot.embed_longest_end(d, "다")):
            self.assert_fits(e)
        pages = bot.ending_embeds(d, "다")
        self.assertGreater(len(pages), 1)
        for e in pages:
            self.assert_fits(e)

    def assert_fits(self, e):
        self.assertLessEqual(len(e), 6000)
        self.assertLessEqual(len(e.title or ""), 256)
        self.assertLessEqual(len(e.description or ""), 4096)
        self.assertLessEqual(len(e.fields), 25)
        for f in e.fields:
            self.assertLessEqual(len(f.name), 256)
            self.assertLessEqual(len(f.value), 1024)


@unittest.skipUnless(HAVE_DATA, "어인정 자료 파일이 없습니다")
class RealDictionaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dics = bot.load_dictionaries(ROOT)

    def test_both_load(self):
        self.assertEqual(set(self.dics), {bot.STANDARD, bot.COMPLEX})
        self.assertEqual(self.dics[bot.STANDARD].word_count, 482556)
        self.assertEqual(self.dics[bot.COMPLEX].word_count, 1056561)

    def test_every_lookup_fits_discord_limits(self):
        fits = DictionaryTests.assert_fits
        for d in self.dics.values():
            syllables = set(d.attack) | set(d.roots) | set(d.start_count) | set(d.longest_end) | set(d.mid_attack)
            for syl in sorted(syllables):
                for e in (bot.embed_analysis(d, syl), bot.embed_longest(d, syl), bot.embed_longest_end(d, syl),
                          bot.embed_mid(d, syl)):
                    fits(self, e)

    def test_examples(self):
        c = self.dics[bot.COMPLEX]
        r = c.analyze("쇄")
        self.assertEqual(r["roots"], ["쇄석의붉은뿔", "쇄쇄", "쇄신적계획"])
        self.assertEqual(r["dollim"], [("쇄립", "립체인쇄")])
        self.assertEqual(c.analyze("랑")["dollim"],
                         [("랑딸랑", "랑랑"), ("랑척", "척수신경고랑"), ("랑클립", "립스틱그리고남자의사랑")])
        s = self.dics[bot.STANDARD]
        self.assertIn("놈놈놈", s.analyze("롬")["attack"])   # 놈으로 이을 단어 8개 → 공격
        self.assertEqual(s.analyze("롬")["dollim"], [])
        r = s.analyze("즈")
        self.assertEqual((r["root_result"], r["root_win"], r["root_lose"]), ("W", ["즈보우몬", "즈브스킨"], []))
        r = s.analyze("균")
        self.assertEqual((r["root_result"], r["root_win"], len(r["root_lose"])), ("W", ["균핵균"], 20))
        self.assertEqual(s.analyze("쇄")["root_result"], "L")
        self.assertEqual(len(s.root_moves), 173)
        self.assertEqual(c.root_moves, {})
        m = s.analyze_mid("가")
        self.assertEqual(m["hanbang"][:3], ["가뜩에", "가뜩이", "가뜩히"])
        self.assertIn("가헤트", m["attack"])
        self.assertEqual(m["palindromes"], ["가가가", "가가례", "가가린", "가가방", "가가와", "가가쿠"])
        self.assertIn(("혼약자", "약혼녀"), s.analyze_mid("혼")["dollim"])
        self.assertIn("가가", c.analyze_mid("가")["palindromes"])
        self.assertIn("가는베낳겠다", c.analyze_mid("가")["hanbang"])
        pages = bot.ending_embeds(c, "기")
        self.assertEqual(len(pages), bot.MAX_PAGES + 1)
        for e in pages:
            DictionaryTests.assert_fits(self, e)


class HandlerTests(unittest.IsolatedAsyncioTestCase):
    STANDARD_CH, COMPLEX_CH = 1578693344479936622, 1578693445495824384

    def setUp(self):
        self.saved = dict(bot.DICTIONARIES)
        bot.DICTIONARIES.clear()
        bot.DICTIONARIES[bot.COMPLEX] = small_dictionary()

    def tearDown(self):
        bot.DICTIONARIES.clear()
        bot.DICTIONARIES.update(self.saved)

    def message(self, content, channel, guild=1, is_bot=False):
        return SimpleNamespace(content=content, author=SimpleNamespace(id=7, bot=is_bot),
                               guild=SimpleNamespace(id=guild) if guild is not None else None,
                               channel=SimpleNamespace(id=channel, send=AsyncMock()))

    async def test_five_commands(self):
        bot.DICTIONARIES[bot.COMPLEX] = bot.EoinDictionary(
            bot.COMPLEX, SMALL_WORDS, SMALL_ATTACK, mid_attack_lines=["[가]", "깊이 1 : 가나다가"])
        cases = {"!공격 가": "분석", "!장문 가": "최장 단어", "!장문종결 가": "끝나는 최장", "!종결 가": "끝나는 단어",
                 "!중간 가": "중간말잇기", "!공격가": "분석", "  !종결가  ": "끝나는 단어", "!중간가": "중간말잇기"}
        for content, expected in cases.items():
            with self.subTest(content=content):
                msg = self.message(content, self.COMPLEX_CH)
                self.assertTrue(await bot.handle_message(msg))
                embed = msg.channel.send.await_args.kwargs["embed"]
                self.assertIn(expected, embed.title)
                self.assertIn(bot.COMPLEX, embed.title)

    async def test_usage_errors(self):
        for content in ("!공격", "!장문 ", "!종결 a", "!장문종결 ㄱ", "!중간", "!중간 x"):
            with self.subTest(content=content):
                msg = self.message(content, self.COMPLEX_CH)
                self.assertTrue(await bot.handle_message(msg))
                self.assertIn("입력해 주세요", msg.channel.send.await_args.args[0])

    async def test_other_messages_are_ignored(self):
        for content in ("!한방 가", "!루트 벽6", "!탐색 가", "!도움", "!경기", "안녕", "공격 가", "중간 가"):
            with self.subTest(content=content):
                msg = self.message(content, self.COMPLEX_CH)
                self.assertFalse(await bot.handle_message(msg))
                msg.channel.send.assert_not_awaited()

    async def test_guards_and_other_channels(self):
        for msg in (self.message("!공격 가", self.COMPLEX_CH, guild=None),
                    self.message("!공격 가", self.COMPLEX_CH, is_bot=True),
                    self.message("!공격 가", 1234)):
            self.assertFalse(await bot.handle_message(msg))
            msg.channel.send.assert_not_awaited()

    async def test_missing_dictionary(self):
        msg = self.message("!공격 가", self.STANDARD_CH)
        self.assertTrue(await bot.handle_message(msg))
        self.assertIn("불러오지 못했습니다", msg.channel.send.await_args.kwargs["embed"].title)


if __name__ == "__main__":
    unittest.main()
