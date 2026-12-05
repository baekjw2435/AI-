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
HAVE_DATA = all((ROOT / f).exists() for files in bot.DATA_FILES.values() for f in files.values() if f)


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
        cls.models, cls.words = {}, {}
        for mode, files in bot.DATA_FILES.items():
            words, bad = gen.read_words(ROOT / files["words"])
            cls.words[mode] = (words, bad)
            cls.models[mode] = gen.AttackModel(words).solve()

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
            syllables = set(d.attack) | set(d.roots) | set(d.start_count) | set(d.longest_end)
            for syl in sorted(syllables):
                for e in (bot.embed_analysis(d, syl), bot.embed_longest(d, syl), bot.embed_longest_end(d, syl)):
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

    async def test_four_commands(self):
        cases = {"!공격 가": "분석", "!장문 가": "최장 단어", "!장문종결 가": "끝나는 최장", "!종결 가": "끝나는 단어",
                 "!공격가": "분석", "  !종결가  ": "끝나는 단어"}
        for content, expected in cases.items():
            with self.subTest(content=content):
                msg = self.message(content, self.COMPLEX_CH)
                self.assertTrue(await bot.handle_message(msg))
                embed = msg.channel.send.await_args.kwargs["embed"]
                self.assertIn(expected, embed.title)
                self.assertIn(bot.COMPLEX, embed.title)

    async def test_usage_errors(self):
        for content in ("!공격", "!장문 ", "!종결 a", "!장문종결 ㄱ"):
            with self.subTest(content=content):
                msg = self.message(content, self.COMPLEX_CH)
                self.assertTrue(await bot.handle_message(msg))
                self.assertIn("입력해 주세요", msg.channel.send.await_args.args[0])

    async def test_other_messages_are_ignored(self):
        for content in ("!한방 가", "!중간 가", "!루트 벽6", "!도움", "!경기", "안녕", "공격 가"):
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
