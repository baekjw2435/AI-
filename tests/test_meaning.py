"""Meaning lookup: pattern rules, the bytes scan against a plain per-meaning check, real data and Discord handling."""
import random
import re
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch

import meaning_bot as bot
import meaning_engine as engine
from meaning_engine import EOINJEONG, STANDARD, MeaningDictionary, match_spans, parse_pattern, squash

CHANNEL = 1581635061709541498


def brute_force(dictionary, parts):
    """Rows with a meaning that fits, checked one meaning at a time without the compiled scan."""
    hits = []
    for index in range(dictionary.row_count):
        meaning = dictionary.row(index)[2]
        if any(match_spans(squash(segment), parts) is not None for segment in meaning.split(engine.SEP)):
            hits.append(index)
    return hits


class PatternTests(unittest.TestCase):
    def test_tilde_positions(self):
        self.assertEqual(parse_pattern("기차가"), ("기차가", ""))
        self.assertEqual(parse_pattern("기차가~"), ("기차가", ""))
        self.assertEqual(parse_pattern("~역"), ("", "역"))
        self.assertEqual(parse_pattern("~보라색~"), ("", "보라색", ""))
        self.assertEqual(parse_pattern("기차~역"), ("기차", "역"))
        self.assertEqual(parse_pattern("A~b~C~"), ("a", "b", "c", ""))
        self.assertEqual(parse_pattern("～역"), ("", "역"))
        self.assertEqual(parse_pattern("〜보라색〜"), ("", "보라색", ""))
        for text in ("", " ", "~", "~~", "...", "雨備", "!?~"):
            with self.subTest(text=text):
                self.assertIsNone(parse_pattern(text))

    def test_spaces_punctuation_hanja_and_case_are_ignored(self):
        self.assertEqual(squash("우비(雨備)의 하나."), "우비의하나")
        self.assertEqual(squash("Baekjoon Online_Judge/solved.ac 3"), "baekjoononlinejudgesolvedac3")
        self.assertEqual(parse_pattern("우비의 하나"), parse_pattern("우비(雨備)의하나"))

    def test_match_spans_follow_the_site(self):
        self.assertEqual(match_spans("기차가다니는길", ("기차가", "")), [(0, 3)])
        self.assertIsNone(match_spans("빠른기차가", ("기차가", "")))
        self.assertEqual(match_spans("빠른기차가", ("", "기차가")), [(2, 5)])
        self.assertEqual(match_spans("아주짙은보라색꽃", ("", "보라색", "")), [(4, 7)])
        self.assertEqual(match_spans("기차역", ("기차", "역")), [(0, 2), (2, 3)])
        self.assertIsNone(match_spans("역", ("역", "역")))
        self.assertEqual(match_spans("역역", ("역", "역")), [(0, 1), (1, 2)])

    def test_mark_ranges_point_into_the_original_text(self):
        meaning = "우비(雨備)의 하나. 펴고 접을 수 있다."
        ranges = engine.mark_ranges(meaning, parse_pattern("우비의 하나"))
        self.assertEqual([meaning[a:b] for a, b in ranges], ["우비(雨備)의 하나"])
        self.assertIsNone(engine.mark_ranges(meaning, parse_pattern("~하나")))
        self.assertEqual(engine.describe("기차~보라색~역"), "시작: 기차 · 포함: 보라색 · 끝: 역")


class SyntheticTests(unittest.TestCase):
    LINES = [
        "가방\t물건을 넣어 들거나 메고 다닐 수 있게 만든 용구. / 짐을 싸는 데 쓰는 보자기.",
        "기차역\t기차가 도착하거나 떠나는 역.",
        "기찻길\t기차가 다니는 길.",
        "보라\t파랑과 빨강의 중간색. / 보라색(--色)의 준말.",
        "역\t기차가 서는 곳. / 역(驛)",
        "우산\t우비(雨備)의 하나. / 접고 펴는 물건",
        "\x01이상\x02\t뜻에 \x02제어\x01 문자가 섞임",
    ]

    def setUp(self):
        self.dictionary = MeaningDictionary.from_lines(self.LINES)

    def test_rows_and_counts(self):
        self.assertEqual(self.dictionary.row_count, 7)
        self.assertEqual(self.dictionary.word_count, 7)
        self.assertEqual(self.dictionary.row(1), ("기차역", (), "기차가 도착하거나 떠나는 역."))
        self.assertEqual(self.dictionary.row(6), ("이상", (), "뜻에 제어 문자가 섞임"))
        with self.assertRaises(IndexError):
            self.dictionary.row(7)

    def test_search_matches_each_meaning_on_its_own(self):
        cases = {
            "기차가": [1, 2, 4], "~역": [1, 4], "~보라색~": [3], "보라색": [3], "기차~역": [1],
            "~하나": [5], "짐을 싸는~": [0], "~물건": [5], "~용구~": [0], "역": [4], "물건을~용구": [0],
            "~중간색~준말": [], "제어문자": [], "~제어~": [6],
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                parts = parse_pattern(text)
                self.assertEqual(list(self.dictionary.search(parts)), expected)
                self.assertEqual(brute_force(self.dictionary, parts), expected)

    def test_books_and_repeated_words(self):
        lines = ["기차\t0,1\t탈것 / 기차가 다닌다", "기차\t2\t기차가 서는 곳", "역\t1\t기차가 서는 곳"]
        dictionary = MeaningDictionary.from_lines(lines, ["A", "B", "C"])
        hits = dictionary.search(parse_pattern("기차가"))
        self.assertEqual(list(hits), [0, 1, 2])
        self.assertEqual(dictionary.count_words(hits), 2)
        self.assertEqual(dictionary.word_count, 2)
        self.assertEqual(dictionary.row(0), ("기차", ("A", "B"), "탈것 / 기차가 다닌다"))

    def test_empty_dictionary(self):
        dictionary = MeaningDictionary.from_lines([])
        self.assertEqual((dictionary.row_count, dictionary.word_count), (0, 0))
        self.assertEqual(list(dictionary.search(parse_pattern("기차"))), [])


class RealDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dictionaries = {mode: engine.load(mode) for mode in (STANDARD, EOINJEONG)}

    def test_sizes(self):
        self.assertEqual(self.dictionaries[STANDARD].row_count, 284_342)
        self.assertEqual(self.dictionaries[STANDARD].word_count, 284_342)
        self.assertEqual(self.dictionaries[EOINJEONG].row_count, 215_010)
        self.assertEqual(self.dictionaries[EOINJEONG].word_count, 206_288)
        self.assertEqual(len(self.dictionaries[EOINJEONG].books), 180)
        self.assertIn("포켓몬스터", self.dictionaries[EOINJEONG].books)

    def test_word_counts_agree_with_the_quiz_site(self):
        expected = {
            STANDARD: {"나는": 8, "~수도이다": 157, "기차가~": 7, "여러해살이": 1},
            EOINJEONG: {"나는": 12, "나는~": 12, "~나는~": 556, "보라색": 4, "~보라색~": 228, "기차가~": 2,
                        "~역": 3673, "도야마현~정차역": 86, "포켓몬스터 시리즈의 아이템, 오랜~": 13, "나는 바보다": 0},
        }
        for mode, cases in expected.items():
            dictionary = self.dictionaries[mode]
            for text, words in cases.items():
                with self.subTest(mode=mode, text=text):
                    self.assertEqual(dictionary.count_words(dictionary.search(parse_pattern(text))), words)

    def test_squashed_blob_matches_per_meaning_squash(self):
        for mode, dictionary in self.dictionaries.items():
            rows = dictionary.norm.split(b"\n")
            self.assertEqual(len(rows), dictionary.row_count)
            for index in range(dictionary.row_count):
                meaning = dictionary.row(index)[2]
                expected = "\x01" + "\x02\x01".join(squash(s) for s in meaning.split(engine.SEP)) + "\x02"
                if rows[index] != expected.encode():
                    self.fail(f"{mode} row {index}: {dictionary.row(index)}")

    def test_scan_agrees_with_plain_check_on_random_patterns(self):
        rng = random.Random(20261213)
        for mode, dictionary in self.dictionaries.items():
            patterns = ["기차가", "~역", "~보라색~", "~가~다", "가~", "~이다", "포켓몬~화석~듯하다."]
            for _ in range(6):
                meaning = dictionary.row(rng.randrange(dictionary.row_count))[2]
                text = squash(rng.choice(meaning.split(engine.SEP))) or "가"
                a = rng.randrange(len(text))
                b = min(len(text), a + rng.randint(1, 4))
                patterns += [text[:b], "~" + text[a:b] + "~", "~" + text[a:], text[:a + 1] + "~" + text[b:]]
            plain = {}
            for index in range(dictionary.row_count):
                plain[index] = [squash(s) for s in dictionary.row(index)[2].split(engine.SEP)]
            for text in patterns:
                parts = parse_pattern(text)
                if parts is None:
                    continue
                expected = [i for i, segs in plain.items() if any(match_spans(s, parts) is not None for s in segs)]
                with self.subTest(mode=mode, text=text):
                    self.assertEqual(list(dictionary.search(parts)), expected)

    def test_result_pages_fit_discord(self):
        for mode, text in ((EOINJEONG, "~다"), (STANDARD, "~다"), (STANDARD, "~보라색~"), (EOINJEONG, "~역")):
            parts = parse_pattern(text)
            result = bot.build_result(self.dictionaries[mode], mode, text, parts)
            pages = {0, result.page_count - 1, *random.Random(text).sample(range(result.page_count), min(20, result.page_count))}
            for page in pages:
                with self.subTest(mode=mode, text=text, page=page):
                    embed = result.embed(page)
                    self.assertLessEqual(len(embed.description), 4096)
                    self.assertLessEqual(len(embed.title), 256)
                    lines = embed.description.split("\n\n", 1)[1].split("\n")
                    self.assertTrue(1 <= len(lines) <= bot.PAGE_SIZE)
                    self.assertTrue(all(line.startswith("**") for line in lines))
                    if mode == EOINJEONG:
                        self.assertTrue(all(re.search(r"<[^<>]+>( <[^<>]+>)?( 외 \d+권)?$", line) for line in lines))

    def test_eoinjeong_lines_end_with_book(self):
        text = "포켓몬스터 시리즈의 아이템, 오랜~"
        result = bot.build_result(self.dictionaries[EOINJEONG], EOINJEONG, text, parse_pattern(text))
        lines = result.lines(0)
        self.assertEqual(len(lines), 13)
        self.assertTrue(all(line.endswith(" <포켓몬스터>") for line in lines))
        self.assertTrue(lines[0].startswith("**껍질화석** __포켓몬스터 시리즈의 아이템, 오랜__ 옛날"))
        standard = bot.build_result(self.dictionaries[STANDARD], STANDARD, "기차가", parse_pattern("기차가"))
        self.assertIn("**기차역** __기차가__ 도착하거나 떠나는 역.", standard.lines(0))
        self.assertTrue(all("<" not in line for line in standard.lines(0)))


class FormatTests(unittest.TestCase):
    def test_snippet_escapes_and_cuts_around_the_match(self):
        self.assertEqual(bot.snippet("a*b 기차가", [(4, 7)]), "a\\*b __기차가__")
        long = "가" * 200 + "보라색" + "나" * 200
        cut = bot.snippet(long, [(200, 203)])
        self.assertTrue(cut.startswith("…") and cut.endswith("…"))
        self.assertIn("__보라색__", cut)
        self.assertLessEqual(len(cut), bot.SNIPPET + 6)

    def test_result_line_counts_other_fitting_meanings_and_books(self):
        line = bot.result_line("기차", ("포켓몬스터", "B", "C"), "기차가 간다 / 탈것 / 기차가 선다", ("기차가", ""))
        self.assertEqual(line, "**기차** __기차가__ 간다 (+1) <포켓몬스터> <B> 외 1권")
        self.assertEqual(bot.result_line("역", (), "서는 곳", ("기차", "")), "**역** 서는 곳")

    def test_parse_request(self):
        self.assertEqual(bot.parse_request("!일반 기차가"), (STANDARD, "기차가", ("기차가", "")))
        self.assertEqual(bot.parse_request("  !표준   ~보라색~ "), (STANDARD, "~보라색~", ("", "보라색", "")))
        self.assertEqual(bot.parse_request("!어인정 기차가   다닙니다"), (EOINJEONG, "기차가 다닙니다", ("기차가다닙니다", "")))
        self.assertEqual(bot.parse_request("!어인정기차가"), (EOINJEONG, "기차가", ("기차가", "")))
        self.assertIsNone(bot.parse_request("!공격 기"))
        self.assertIsNone(bot.parse_request("일반 기차가"))
        for content in ("!일반", "!어인정 ", "!일반 ~", "!어인정 ...", "!일반 " + "가" * 101):
            with self.subTest(content=content), self.assertRaises(ValueError):
                bot.parse_request(content)


class DiscordTests(unittest.IsolatedAsyncioTestCase):
    def message(self, content, channel=CHANNEL, *, bot_author=False, guild=True, author=10):
        return SimpleNamespace(content=content, author=SimpleNamespace(id=author, bot=bot_author),
                               guild=SimpleNamespace(id=1) if guild else None,
                               channel=SimpleNamespace(id=channel, send=AsyncMock()))

    def dictionaries(self):
        standard = MeaningDictionary.from_lines([f"기차{i:02d}\t기차가 {i}번 선다." for i in range(40)])
        eoinjeong = MeaningDictionary.from_lines(["복선철도\t0\t기차가 다닙니다."], ["TheoTown: 도시 시뮬레이션"])
        return {STANDARD: standard, EOINJEONG: eoinjeong}

    async def test_commands_answer_only_in_the_channel(self):
        with patch.dict(bot.DICTIONARIES, self.dictionaries(), clear=True):
            message = self.message("!어인정 기차가")
            self.assertTrue(await bot.handle_message(message))
            embed = message.channel.send.await_args.kwargs["embed"]
            self.assertIn("어인정", embed.title)
            self.assertIn("**복선철도** __기차가__ 다닙니다. <TheoTown: 도시 시뮬레이션>", embed.description)
            self.assertNotIn("view", message.channel.send.await_args.kwargs)
            message = self.message("!일반 기차가")
            self.assertTrue(await bot.handle_message(message))
            self.assertIn("표준사전", message.channel.send.await_args.kwargs["embed"].title)
            for message in (self.message("!일반 기차가", 1553954061294772335), self.message("!일반 기차가", guild=False),
                            self.message("!일반 기차가", bot_author=True), self.message("기차가")):
                self.assertFalse(await bot.handle_message(message))
                message.channel.send.assert_not_awaited()

    async def test_help_usage_unknown_and_missing_data(self):
        with patch.dict(bot.DICTIONARIES, {}, clear=True):
            message = self.message("!뜻")
            await bot.handle_message(message)
            self.assertIn("!어인정 기차가", message.channel.send.await_args.kwargs["embed"].description)
            message = self.message("!일반")
            await bot.handle_message(message)
            self.assertIn("예: `!일반 기차가`", message.channel.send.await_args.args[0])
            message = self.message("!공격 기")
            self.assertTrue(await bot.handle_message(message))
            self.assertIn("`!일반 <뜻>`", message.channel.send.await_args.args[0])
            message = self.message("!어인정 기차가")
            await bot.handle_message(message)
            self.assertIn("불러오지 못했습니다", message.channel.send.await_args.args[0])

    async def test_no_results(self):
        with patch.dict(bot.DICTIONARIES, self.dictionaries(), clear=True):
            message = self.message("!일반 나는 바보다")
            await bot.handle_message(message)
            embed = message.channel.send.await_args.kwargs["embed"]
            self.assertIn("**0단어**", embed.description)
            self.assertIn("1/1페이지", embed.footer.text)

    async def test_pagination_owner_channel_bounds_and_timeout(self):
        with patch.dict(bot.DICTIONARIES, self.dictionaries(), clear=True):
            message = self.message("!일반 기차가")
            message.channel.send = AsyncMock(return_value=SimpleNamespace(edit=AsyncMock()))
            await bot.handle_message(message)
        kwargs = message.channel.send.await_args.kwargs
        view = kwargs["view"]
        self.assertEqual(view.result.page_count, 3)
        self.assertIn("**40단어**", kwargs["embed"].description)
        self.assertIn("**기차00**", kwargs["embed"].description)
        self.assertTrue(view.previous.disabled)
        stranger = SimpleNamespace(channel_id=CHANNEL, user=SimpleNamespace(id=11),
                                   response=SimpleNamespace(send_message=AsyncMock(), edit_message=AsyncMock()))
        self.assertFalse(await view.interaction_check(stranger))
        owner = SimpleNamespace(channel_id=CHANNEL, user=SimpleNamespace(id=10),
                                response=SimpleNamespace(send_message=AsyncMock(), edit_message=AsyncMock()))
        self.assertTrue(await view.interaction_check(owner))
        for _ in range(4):
            await view.move(owner, 1)
        self.assertEqual(view.page, 2)
        self.assertTrue(view.next_page.disabled)
        self.assertIn("**기차39**", owner.response.edit_message.await_args.kwargs["embed"].description)
        await view.on_timeout()
        self.assertTrue(all(button.disabled for button in view.children))
        view.message.edit.assert_awaited()


if __name__ == "__main__":
    unittest.main()
