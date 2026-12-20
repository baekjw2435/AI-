"""English connection rules, actual dictionary regressions and Discord output."""
import re
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch

import english_bot as bot
from english_engine import CLASSIC, KKUTU, EnglishDictionary, normalize_word


class ConnectionTests(unittest.TestCase):
    def test_two_letter_word_never_falls_back_to_one_letter(self):
        index = EnglishDictionary(["ab", "aba", "abacus", "banana", "bacon"])
        self.assertEqual(index.replies("ab"), ("ab", "aba", "abacus"))
        self.assertEqual(index.reply_count("ab"), 3)

    def test_three_letter_word_has_two_alternatives_including_short_replies(self):
        index = EnglishDictionary(["cab", "cabin", "ab", "abacus", "banana"])
        self.assertEqual(index.replies("cab"), ("ab", "abacus", "cab", "cabin"))
        self.assertEqual(index.reply_count("cab"), 4)

    def test_overlap_is_deduplicated(self):
        index = EnglishDictionary(["aa", "aaa", "aaaa", "aab", "cab"])
        self.assertEqual(index.reply_count("aaa"), 4)
        self.assertEqual(index.replies("aaa"), ("aa", "aaa", "aaaa", "aab"))

    def test_classic_uses_only_last_letter(self):
        index = EnglishDictionary(["apple", "elephant", "eel", "lemon"])
        self.assertEqual(index.replies("apple", CLASSIC), ("eel", "elephant"))

    def test_lures_zero_one_five_six_and_independent_loop(self):
        index = EnglishDictionary(["abzz", "abcd", "abef", "abgh", "abjab", "cdx",
                                   "efa", "efb", "efc", "efd", "efe",
                                   "gha", "ghb", "ghc", "ghd", "ghe", "ghf"])
        result = index.attacks("ab")
        self.assertEqual(result.kills, ("abzz",))
        self.assertIn("abcd", result.lures)
        self.assertIn("abef", result.lures)
        self.assertNotIn("abef", result.attacks)
        self.assertNotIn("abgh", result.lures)
        self.assertNotIn("abgh", result.attacks)
        self.assertEqual(index.reply_count("abef"), 5)
        self.assertEqual(index.reply_count("abgh"), 6)
        self.assertIn("abjab", result.lures)
        self.assertEqual(result.loops, ("abjab",))

    def test_queries_are_exact_prefixes_and_loops_return_that_prefix(self):
        index = EnglishDictionary(["abcabc", "abcab", "abjab", "bcabc"])
        self.assertEqual(index.starting("ABC"), ("abcab", "abcabc"))
        self.assertEqual(index.loops("abc"), ("abcabc",))
        self.assertEqual(index.loops("ab"), ("abcab", "abjab"))

    def test_strategy_restores_good_attacks_without_classifying_all_large_lists(self):
        words = ["abqxyz", "abqmno", "abqstu", "stuzzz", "defqzz"]
        words += [f"xyz{letter}def" for letter in "abcdef"]
        words += [f"mno{letter}qzz" for letter in "abcdef"]
        index = EnglishDictionary(words)
        result = index.attacks("ab")
        self.assertEqual(index.reply_count("abqxyz"), 6)
        self.assertEqual(index.reply_count("abqmno"), 6)
        self.assertEqual(index.strategy_tier("abqxyz"), "GOOD")
        self.assertEqual(index.strategy_tier("abqmno"), "BAD")
        self.assertEqual(result.attacks, ("abqxyz",))
        self.assertEqual(result.lures, ("abqstu",))
        self.assertFalse(set(result.attacks) & set(result.lures))

    def test_original_loop_parity_counts_distinct_words_with_the_same_destination(self):
        odd = EnglishDictionary(["abc", "abcqdef", "defqzz"])
        even = EnglishDictionary(["abc", "abczabc", "abcqdef", "defqzz"])
        self.assertEqual(odd.strategy_tier("abc"), "BAD")
        self.assertEqual(even.strategy_tier("abc"), "GOOD")
        # Even though the HTML calls this GOOD, the 1~5 rule takes priority.
        self.assertIn("abc", even.attacks("ab").lures)
        self.assertNotIn("abc", even.attacks("ab").attacks)
        # 이을 단어가 그 단어 자신뿐이면(이미 냈으니) 상대가 바로 막힌다 → 즉사.
        self.assertEqual(EnglishDictionary(["xyz"]).strategy_tier("xyz"), "KILL")
        self.assertEqual(EnglishDictionary(["xyz"]).follow_count("xyz"), 0)

    def test_normalization_keeps_whole_words(self):
        self.assertEqual(normalize_word("ATTACHÉ"), "attache")
        self.assertEqual(normalize_word("smørrebrød"), "smorrebrod")
        self.assertEqual(normalize_word("whosev.er"), "whosever")
        self.assertEqual(normalize_word("a"), "")
        self.assertEqual(normalize_word("word definition"), "")
        self.assertEqual(normalize_word("<script>"), "")
        self.assertEqual(EnglishDictionary(["attaché", "attache"]).words, ("attache",))


class DatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = EnglishDictionary.from_file()

    def test_snapshot_contains_short_words_without_dictionary_fragments(self):
        self.assertEqual(len(self.index.words), 99152)
        self.assertEqual(sum(len(w) == 2 for w in self.index.words), 152)
        self.assertIn("ft", self.index.words)
        self.assertIn("smorrebrod", self.index.words)
        self.assertNotIn("rrebr", self.index.words)

    def test_crawl_and_short_word_regressions(self):
        self.assertEqual(self.index.replies("crawl"), ("awl",))
        self.assertEqual(self.index.replies("awl"), ("awl",))
        self.assertEqual(self.index.replies("gift"), ("ft",))
        self.assertEqual(self.index.reply_count("jazz"), 0)
        self.assertEqual(self.index.reply_count("quiz"), 4)

    def test_counts_agree_with_direct_prefix_matching(self):
        for word in ("aa", "ab", "aaa", "cab", "crawl", "jazz", "gift", "quiz", "blue", "yacht"):
            expected = {w for w in self.index.words
                        if w.startswith(word[-2:]) or (len(word) >= 3 and w.startswith(word[-3:]))}
            self.assertEqual(set(self.index.replies(word)), expected, word)
            self.assertEqual(self.index.reply_count(word), len(expected), word)

    def test_classic_loop_examples_and_longest_sort(self):
        loops = self.index.loops("n")
        for word in ("nation", "naturalization", "narration"):
            self.assertIn(word, loops)
        self.assertTrue(all(w.startswith("n") and w.endswith("n") for w in loops))
        result = bot.build_result(self.index, KKUTU, "!장문", "ad", 50)
        words = re.findall(r"`([a-z]+)`", "\n".join(result.body))
        expected = sorted(self.index.starting("ad"), key=lambda w: (-len(w), w))[:50]
        self.assertEqual(words, expected)
        self.assertIn("TOP 50", result.title)

    def test_suffix_results_and_all_pages_fit_discord(self):
        requests = [(KKUTU, "!공격", "ab", 1), (KKUTU, "!공격", "aa", 1),
                    (KKUTU, "!공격", "co", 1), (KKUTU, "!종결", "ght", 1),
                    (KKUTU, "!장문종결", "ght", 100), (CLASSIC, "!종결", "n", 1),
                    (CLASSIC, "!돌림", "n", 1), (CLASSIC, "!장문", "n", 100)]
        for mode, command, query, number in requests:
            result = bot.build_result(self.index, mode, command, query, number)
            for page in range(result.page_count):
                embed = result.embed(page)
                self.assertLessEqual(len(embed), 6000)
                self.assertLessEqual(len(embed.description), 4096)
                self.assertTrue(all(len(field.value) <= 1024 for field in embed.fields))
            if command == "!종결":
                actual = re.findall(r"`([a-z]+)`", "\n".join(result.body))
                expected = sorted((w for w in self.index.words if w.endswith(query)), key=lambda w: (len(w), w))
                self.assertEqual(actual, expected)

    def test_attack_groups_paginate_without_missing_or_duplicate_entries(self):
        actual = self.index.attacks("ab")
        result = bot.build_result(self.index, KKUTU, "!공격", "ab", 1)
        for name, words in (("한방", actual.kills), ("공격", actual.attacks),
                            ("유도", actual.lures), ("돌림", actual.loops)):
            shown = []
            for label, pages in result.groups:
                if name in label:
                    shown.extend(re.findall(r"`([a-z]+)`", "\n".join(pages)))
            self.assertEqual(shown, list(words))

    def test_original_good_candidates_and_new_lure_labels_are_both_visible(self):
        result = bot.build_result(self.index, KKUTU, "!공격", "ab", 1)
        fields = {name: pages for name, pages in result.groups}
        self.assertTrue(any(name.startswith("🗡️ 공격") for name in fields))
        self.assertTrue(any(name.startswith("🎣 유도") for name in fields))
        groups = self.index.attacks("ab")
        self.assertTrue(groups.attacks)
        self.assertIn("absurd", groups.lures)
        self.assertNotIn("absurd", groups.attacks)
        for word in groups.attacks:
            self.assertEqual(self.index.strategy_tier(word), "GOOD")
            self.assertGreater(self.index.follow_count(word), 5)
        for word in groups.lures:
            self.assertTrue(1 <= self.index.follow_count(word) <= 5)
        # 그 단어 자신을 빼고 세므로 adz 는 ·N 5 → 유도 (자신 포함 6)
        self.assertIn("adz", self.index.attacks("ad").lures)
        self.assertEqual((self.index.follow_count("adz"), self.index.reply_count("adz")), (5, 6))
        hanbang = bot.build_result(self.index, KKUTU, "!한방", "ab", 1)
        self.assertTrue(all(name.startswith("⚡ 한방") for name, _ in hanbang.groups))

    def test_queries_and_options_are_validated(self):
        self.assertEqual(bot.parse_request("!장문 AbC 50", KKUTU), ("!장문", "abc", 50, None))
        self.assertEqual(bot.parse_request("!종결 ght 2", KKUTU), ("!종결", "ght", 2, None))
        self.assertEqual(bot.parse_request("!공격 SA12", KKUTU), ("!공격", "sa", 1, 12))
        self.assertEqual(bot.parse_request("!공격 sa12 3", KKUTU), ("!공격", "sa", 3, 12))
        self.assertEqual(bot.parse_request("!한방 abc0", KKUTU), ("!한방", "abc", 1, 0))
        self.assertEqual(bot.parse_request("!공격 sa012", KKUTU), ("!공격", "sa", 1, 12))
        with self.assertRaisesRegex(ValueError, "!공격 sa0"):
            bot.parse_request("!공격 sa 0", KKUTU)
        for content, mode in (("!공격", KKUTU), ("!공격 a", KKUTU), ("!장문 abc", CLASSIC),
                              ("!공격 ab", CLASSIC), ("!장문 n 0", CLASSIC),
                              ("!장문 n 101", CLASSIC), ("!종결 x -1", KKUTU),
                              ("!돌림 n extra", CLASSIC), ("!종결 @everyone", CLASSIC),
                              ("!공격 sa13", KKUTU), ("!공격 sa123", KKUTU), ("!공격 s12", KKUTU),
                              ("!장문 sa12", KKUTU), ("!돌림 sa12", KKUTU), ("!공격 sa1x", KKUTU)):
            with self.subTest(content=content), self.assertRaises(ValueError):
                bot.parse_request(content, mode)


def brute_shield(index, prefix, shield):
    """보호막전 정의를 그대로 따라 센 값 (엔진과 독립)."""
    cache = {}

    def follows(word):                     # 이을 수 있는 단어는 끝 글자(2글자 단어는 그 단어)로만 정해진다
        key = word if len(word) == 2 else word[-3:]
        if key not in cache:
            cache[key] = frozenset(index.replies(word))
        return cache[key]

    def n_after(word, used):
        found = follows(word)
        return len(found) - sum(1 for u in used | {word} if u in found)

    nxt = max(0, shield - 1)
    out = {}
    for word in index.starting(prefix):
        n = n_after(word, set())
        if n < shield:
            out[word] = (False, n, 0, "BELOW")
            continue
        k = sum(1 for x in follows(word) - {word} if n_after(x, {word}) >= nxt)
        status = index.position_status(word[-3:], nxt)
        tier = "KILL" if k == 0 else {"LOSS": "GOOD", "WIN": "BAD"}.get(status, "DRAW")
        out[word] = (True, n, k, tier)
    return out


class ShieldTests(unittest.TestCase):
    def test_small_dictionary_threshold_and_corrections(self):
        # ab… 뒤 bc…/abq… 목적지와 ·N 경계를 손으로 만든 사전
        words = ["abcd", "cdab", "cdx", "cdy", "abqq", "qqa", "qqb", "aba", "ba", "bab"]
        index = EnglishDictionary(words)
        for shield in range(0, 4):
            got = {m.word: (m.legal, m.n, m.k, m.tier) for m in index.shield_moves("ab", shield)}
            self.assertEqual(got, brute_shield(index, "ab", shield), shield)
        self.assertEqual(index.follow_count("abcd"), 3)     # cd… : cdab, cdx, cdy
        self.assertEqual(index.follow_count("aba"), 2)      # aba…·ba… : aba, ba, bab 중 aba 자신 제외
        with self.assertRaises(ValueError):
            index.shield_moves("ab", 13)


class ShieldDatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = EnglishDictionary.from_file()

    def test_known_values_from_the_research(self):
        moves = self.index.shield_moves("sa", 12)
        self.assertEqual(len(moves), 1010)
        self.assertEqual(sum(m.legal for m in moves), 962)
        self.assertTrue(all(m.tier == "GOOD" for m in moves if m.legal))
        kills = sorted(m.word for m in self.index.shield_moves("sa", 0) if m.tier == "KILL")
        self.assertEqual(kills, ["safelight", "salesgirl", "salpinx", "saltchuck"])
        self.assertEqual(self.index.dead_positions, 169)
        self.assertEqual(self.index.loop_fixes, 65)
        for shield in (7, 9, 11):
            self.assertTrue(all(self.index.position_status(p, shield) == "LOSS" for p in ("lly", "ing", "ven", "en")))
        self.assertEqual(self.index.position_status("lly", 2), "WIN")
        self.assertEqual(self.index.strategy_tier("hawaii"), "BAD")   # aii 뒤 ii 는 자기만 이어지는 단어
        self.assertEqual(self.index.strategy_tier("ft"), "KILL")
        self.assertEqual(self.index.follow_count("seven"), 822)

    def test_engine_matches_brute_force_definition(self):
        for prefix, shield in (("sa", 12), ("sa", 2), ("ft", 0), ("ft", 1), ("aa", 3),
                               ("ly", 2), ("zy", 5), ("in", 1), ("xi", 6)):
            got = {m.word: (m.legal, m.n, m.k, m.tier) for m in self.index.shield_moves(prefix, shield)}
            self.assertEqual(got, brute_shield(self.index, prefix, shield), (prefix, shield))

    def test_shield_pages_fit_discord_and_list_every_word_once(self):
        for command, query, shield in (("!공격", "sa", 12), ("!공격", "co", 12), ("!공격", "sa", 0),
                                       ("!공격", "ing", 6), ("!공격", "zz", 3), ("!한방", "sa", 0),
                                       ("!한방", "sa", 2), ("!공격", "qqq", 5)):
            result = bot.build_result(self.index, KKUTU, command, query, 1, shield)
            seen = []
            for page in range(result.page_count):
                embed = result.embed(page)
                self.assertLessEqual(len(embed), 6000)
                self.assertLessEqual(len(embed.description), 4096)
                self.assertTrue(all(len(field.value) <= 1024 for field in embed.fields))
            for _, pages in result.groups:
                seen.extend(re.findall(r"`([a-z]+)`", "\n".join(pages)))
            moves = self.index.shield_moves(query, shield)
            expected = [m.word for m in moves if m.tier == "KILL"] if command == "!한방" else [m.word for m in moves]
            self.assertEqual(sorted(seen), sorted(expected), (command, query, shield))
            self.assertEqual(len(seen), len(set(seen)))
        empty = bot.build_result(self.index, KKUTU, "!한방", "sa", 1, 12)
        self.assertEqual(empty.groups, ())
        self.assertNotIn("k/m", empty.summary)
        self.assertNotIn("ℹ️", empty.summary)
        self.assertNotRegex(bot.build_result(self.index, KKUTU, "!공격", "sa", 1, 3).summary, r"보호막 \d+을")
        result = bot.build_result(self.index, KKUTU, "!공격", "sa", 1, 12)
        self.assertIn("보호막 12", result.title)
        self.assertIn("962", result.summary)
        good = [name for name, _ in result.groups if name.startswith("👍")][0]
        self.assertIn("962", good)


class DiscordTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.index = EnglishDictionary(["nation", "naturalization", "narration", "adage",
                                        "adjudication", "abb", "ab", "abuzz", "abjab", "cab"])
        self.patch = patch.object(bot, "DICTIONARY", self.index)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def message(self, content, channel=1553662388752883792):
        return SimpleNamespace(content=content, author=SimpleNamespace(bot=False, id=10),
                               guild=SimpleNamespace(id=1),
                               channel=SimpleNamespace(id=channel, send=AsyncMock()))

    async def test_commands_emit_embeds_only_in_english_channels(self):
        for content in ("!장문 ad", "!공격 ab", "!종결 on", "!장문종결 on", "!도움", "!공격 ab3", "!한방 ab0"):
            msg = self.message(content)
            self.assertTrue(await bot.handle_message(msg))
            self.assertIn("embed", msg.channel.send.await_args.kwargs)
        for channel in (1553662302371319891,):
            for content in ("!장문 n", "!돌림 n", "!종결 n", "!장문종결 n"):
                msg = self.message(content, channel)
                await bot.handle_message(msg)
                self.assertIn("embed", msg.channel.send.await_args.kwargs)
        msg = self.message("!공격 ab", 1544553748565729381)
        self.assertFalse(await bot.handle_message(msg))
        msg.channel.send.assert_not_awaited()

    async def test_invalid_page_or_input_sends_actionable_message(self):
        for content in ("!종결 on 999", "!공격 x", "!장문", "!장문 ad 101"):
            msg = self.message(content)
            await bot.handle_message(msg)
            self.assertTrue(msg.channel.send.await_args.args)
            self.assertNotIn("embed", msg.channel.send.await_args.kwargs)

    async def test_page_overflow_suggests_shield_syntax(self):
        msg = self.message("!공격 ab 12")
        await bot.handle_message(msg)
        text = msg.channel.send.await_args.args[0]
        self.assertIn("!공격 ab12", text)

    async def test_bots_dms_and_plain_chat_are_ignored(self):
        for kind in ("bot", "dm", "chat"):
            msg = self.message("!장문 ad")
            if kind == "bot": msg.author.bot = True
            if kind == "dm": msg.guild = None
            if kind == "chat": msg.content = "apple"
            self.assertFalse(await bot.handle_message(msg))
            msg.channel.send.assert_not_awaited()

    async def test_buttons_enforce_owner_and_channel_then_move(self):
        result = bot.SearchResult(KKUTU, "test", "summary", body=("one", "two"))
        view = bot.SearchView(result, 10, 1553662388752883792)
        self.addCleanup(view.stop)
        for uid, channel, allowed in ((10, view.channel_id, True), (11, view.channel_id, False), (10, 1, False)):
            interaction = SimpleNamespace(channel_id=channel, user=SimpleNamespace(id=uid),
                                          response=SimpleNamespace(send_message=AsyncMock(), edit_message=AsyncMock()))
            self.assertEqual(await view.interaction_check(interaction), allowed)
        self.assertTrue(view.previous.disabled)
        await view.move(interaction, 1)
        self.assertEqual(view.page, 1)
        self.assertTrue(view.next_page.disabled)
        self.assertIn("two", interaction.response.edit_message.await_args.kwargs["embed"].description)
        view.message = SimpleNamespace(edit=AsyncMock())
        await view.on_timeout()
        self.assertTrue(all(button.disabled for button in view.children))
        view.message.edit.assert_awaited_once()


if __name__ == "__main__":
    unittest.main()
