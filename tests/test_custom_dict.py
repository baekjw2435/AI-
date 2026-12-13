"""맞춤사전 판: parsing, 품사 and ending filtering, file packing, and the Discord panel."""
import io
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch
import zipfile

import discord

import custom_dict_bot as bot
import word_pos
from hunmin_engine import COMPLEX, STANDARD, WORD_FILES
from word_pos import CATEGORIES

ROOT = Path(__file__).resolve().parents[1]
STANDARD_CHANNEL, COMPLEX_CHANNEL = 1581661670592348280, 1581661958485315604
OWNER = 10

# word -> 품사 for the small fixture lists ("기타" = none)
SAMPLE = {"가격값": ("명사",), "값": ("명사",), "값어치": ("명사",), "그릇": ("명사",), "나무": ("명사",),
          "빨리": ("부사",), "셋째": ("수사", "관형사"), "알루미늄": ("명사",), "하다": (), "할": ()}


def file_words(result):
    data = result.payload
    if result.zipped:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            names = archive.namelist()
            assert names == [result.filename[:-4] + ".txt"], names
            data = archive.read(names[0])
    assert data.endswith(b"\n")
    return data.decode().split("\n")[:-1]


def write_sample(folder, sample=SAMPLE, newline=False, pos=True):
    text = "\n".join(sample) + ("\n" if newline else "")
    data = word_pos.normalize_words(text.encode())
    masks = [word_pos.selection_bits(parts) for parts in sample.values()]
    for mode in (STANDARD, COMPLEX):
        (Path(folder) / WORD_FILES[mode]).write_text(text, encoding="utf-8")
        if pos:
            path = Path(folder) / bot.POS_FILES[mode]
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(word_pos.encode(data, masks))


class ParseTests(unittest.TestCase):
    def test_endings(self):
        self.assertEqual(bot.parse_endings(" 값 릇,늄 · 값/하다 "), ("값", "릇", "늄", "하다"))
        self.assertEqual(bot.parse_endings(""), ())
        for text in ("ㄱ", "a", "값!", "가" * 11, " ".join(chr(0xAC00 + i) for i in range(31))):
            with self.subTest(text=text), self.assertRaises(ValueError):
                bot.parse_endings(text)

    def test_commands(self):
        self.assertEqual(bot.parse_command("!맞춤"), ("panel", ()))
        self.assertEqual(bot.parse_command(" !추출 "), ("panel", ()))
        self.assertEqual(bot.parse_command("!맞춤 값 릇"), ("panel", ("값", "릇")))
        self.assertEqual(bot.parse_command("!제거 값"), ("panel", ("값",)))
        self.assertEqual(bot.parse_command("!제거값"), ("panel", ("값",)))
        self.assertEqual(bot.parse_command("!제거"), ("panel", ()))
        self.assertEqual(bot.parse_command("!도움"), ("help", ()))
        self.assertIsNone(bot.parse_command("!공격 기"))
        with self.assertRaises(ValueError):
            bot.parse_command("!제거 a")


class BuildTests(unittest.TestCase):
    def test_parts_and_endings(self):
        with tempfile.TemporaryDirectory() as folder:
            write_sample(folder)
            every = bot.build_extract(STANDARD, CATEGORIES, (), folder)
            self.assertEqual((every.total, every.picked, every.removed), (10, 10, 0))
            self.assertEqual(file_words(every), list(SAMPLE))
            self.assertEqual(every.filename, "표준_전체.txt")

            result = bot.build_extract(STANDARD, CATEGORIES, ("값", "릇"), folder)
            self.assertEqual((result.picked, result.removed, result.kept), (10, 3, 7))
            self.assertEqual(result.counts, (("값", 2), ("릇", 1)))
            self.assertEqual(result.examples, ("가격값", "값", "그릇"))
            self.assertEqual(result.filename, "표준_값릇제거.txt")

            nouns = bot.build_extract(STANDARD, ("명사", "수사"), ("값",), folder)
            self.assertEqual(file_words(nouns), ["값어치", "그릇", "나무", "셋째", "알루미늄"])
            self.assertEqual((nouns.picked, nouns.removed), (7, 2))
            self.assertEqual(nouns.filename, "표준_명사수사_값제거.txt")

            other = bot.build_extract(STANDARD, ("기타", "관형사"), (), folder)
            self.assertEqual(file_words(other), ["셋째", "하다", "할"])

            most = bot.build_extract(COMPLEX, [c for c in CATEGORIES if c not in ("구", "기타")], ("다",), folder)
            self.assertEqual(most.filename, "복합_구기타빼고_다제거.txt")
            self.assertEqual(file_words(most), [w for w, parts in SAMPLE.items() if parts])

            longest = bot.build_extract(STANDARD, CATEGORIES, ("값", "격값"), folder)
            self.assertEqual((longest.counts, longest.removed), ((("값", 2), ("격값", 1)), 2))

    def test_zip_and_long_names(self):
        with tempfile.TemporaryDirectory() as folder:
            write_sample(folder, newline=True)
            with patch.object(bot, "TEXT_LIMIT", 3):
                result = bot.build_extract(COMPLEX, CATEGORIES, tuple("값가나다라마바"), folder)
            self.assertTrue(result.zipped)
            self.assertEqual(result.filename, "복합_값가나다라외2제거.zip")
            self.assertEqual(file_words(result), ["값어치", "그릇", "나무", "빨리", "셋째", "알루미늄", "할"])

    def test_missing_or_stale_pos_file(self):
        with tempfile.TemporaryDirectory() as folder:
            write_sample(folder, pos=False)
            self.assertEqual(len(file_words(bot.build_extract(STANDARD, CATEGORIES, ("값",), folder))), 8)
            with self.assertRaises(LookupError):
                bot.build_extract(STANDARD, ("명사",), (), folder)
            summary = bot.summarize(STANDARD, folder)
            self.assertFalse(summary.has_pos)
            self.assertEqual((summary.total, summary.count(CATEGORIES), summary.category_count("명사")), (10, 10, None))
        with tempfile.TemporaryDirectory() as folder:
            write_sample(folder)
            (Path(folder) / WORD_FILES[STANDARD]).write_text("가\n나\n", encoding="utf-8")
            self.assertFalse(bot.summarize(STANDARD, folder).has_pos)
            self.assertTrue(bot.summarize(COMPLEX, folder).has_pos)

    def test_summary_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            write_sample(folder)
            summary = bot.summarize(STANDARD, folder)
            self.assertEqual(summary.total, 10)
            self.assertEqual({c: summary.category_count(c) for c in ("명사", "수사", "관형사", "기타", "구")},
                             {"명사": 6, "수사": 1, "관형사": 1, "기타": 2, "구": 0})
            self.assertEqual(summary.count(("수사", "관형사")), 1)
            self.assertEqual(summary.count(()), 0)

    def test_real_lists(self):
        expected = {(STANDARD, ("값",)): 158, (STANDARD, ("값", "릇", "늄")): 363, (COMPLEX, ("값",)): 733}
        for (mode, endings), removed in expected.items():
            with self.subTest(mode=mode, endings=endings):
                result = bot.build_extract(mode, CATEGORIES, endings)
                words = (ROOT / WORD_FILES[mode]).read_text(encoding="utf-8").splitlines()
                self.assertEqual(result.removed, removed)
                self.assertEqual(file_words(result), [w for w in words if not w.endswith(endings)])
                self.assertEqual(result.zipped, mode == COMPLEX)
                self.assertLess(len(result.payload), 10 * 1024 * 1024)
        for mode in (STANDARD, COMPLEX):
            summary = bot.summarize(mode)
            self.assertTrue(summary.has_pos)
            for selected in (("명사", "부사"), ("수사",), ("기타", "어근"), ("약어", "어미", "접사", "조사", "품사없음"), tuple(c for c in CATEGORIES if c != "구")):
                with self.subTest(mode=mode, selected=selected):
                    result = bot.build_extract(mode, selected, ("기",))
                    self.assertEqual(result.picked, summary.count(selected))
                    self.assertFalse(any(word.endswith("기") for word in file_words(result)))

    def test_embed(self):
        result = bot.build_extract(STANDARD, ("명사", "부사"), ("값", "릇", "늄"))
        embed = bot.result_embed(result)
        self.assertIn("품사: **명사·부사** · 뺀 끝 글자: **값 · 릇 · 늄**", embed.description)
        self.assertIn("전체 **291,652**개 → 품사 고르기 **223,280**개 → 끝 글자 제거 **", embed.description)
        self.assertIn("`표준_명사부사_값릇늄제거.txt`", embed.description)
        self.assertLessEqual(len(embed.description), 4096)
        every = bot.result_embed(bot.build_extract(STANDARD, CATEGORIES, ("값",)))
        self.assertIn("전체 **291,652**개 → 끝 글자 제거 **158**개 → 남은 단어 **291,494**개", every.description)
        self.assertNotIn("품사 고르기", every.description)


def interaction(user=OWNER, channel=STANDARD_CHANNEL):
    return SimpleNamespace(
        user=SimpleNamespace(id=user), channel_id=channel,
        response=SimpleNamespace(edit_message=AsyncMock(), send_message=AsyncMock(),
                                 send_modal=AsyncMock(), defer=AsyncMock()),
        followup=SimpleNamespace(send=AsyncMock()))


class DiscordTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        bot._open_panels.clear()

    def message(self, content, channel=STANDARD_CHANNEL, *, bot_author=False, guild=True, author=OWNER):
        sent = SimpleNamespace(edit=AsyncMock())
        return SimpleNamespace(content=content, author=SimpleNamespace(id=author, bot=bot_author),
                               guild=SimpleNamespace(id=1) if guild else None,
                               channel=SimpleNamespace(id=channel, send=AsyncMock(return_value=sent)))

    async def open(self, content="!맞춤", channel=STANDARD_CHANNEL):
        message = self.message(content, channel)
        self.assertTrue(await bot.handle_message(message))
        kwargs = message.channel.send.await_args.kwargs
        self.assertIsInstance(kwargs["view"], bot.PanelView)
        return message, kwargs["view"]

    async def test_panel_opens_in_each_channel(self):
        for channel, mode in ((STANDARD_CHANNEL, STANDARD), (COMPLEX_CHANNEL, COMPLEX)):
            message, view = await self.open("!제거 값 릇", channel)
            embed = message.channel.send.await_args.kwargs["embed"]
            self.assertIn(f"{mode}사전 맞춤사전", embed.title)
            self.assertIn("뺄 끝 글자: **값 · 릇**", embed.description)
            self.assertEqual(view.endings, ("값", "릇"))
            self.assertEqual(len(view.children), len(CATEGORIES) + 4)
            rows = [child.row for child in view.children]
            self.assertTrue(all(rows.count(row) <= 5 for row in set(rows)), rows)
            self.assertEqual(rows[-4:], [bot.CONTROL_ROW] * 4)
            self.assertLess(bot.CONTROL_ROW, 5)
            self.assertTrue(all(b.style == discord.ButtonStyle.success for b in view.toggles.values()))
            self.assertIn("명사 ", view.toggles["명사"].label)
            view.stop()

    async def test_toggle_endings_and_extract(self):
        message, view = await self.open()
        await view.toggles["구"].callback(interaction())
        self.assertEqual(view.toggles["구"].style, discord.ButtonStyle.secondary)
        await view.all_off(interaction())
        for category in ("명사", "부사"):
            await view.toggles[category].callback(interaction())
        hit = interaction()
        await view.toggles["수사"].callback(hit)
        embed = hit.response.edit_message.await_args.kwargs["embed"]
        self.assertIn("품사: **명사·수사·부사**", embed.description)

        hit = interaction()
        await view.edit_endings(hit)
        modal = hit.response.send_modal.await_args.args[0]
        modal.text._value = "값, 릇"
        await modal.on_submit(hit)
        self.assertEqual(view.endings, ("값", "릇"))
        modal.text._value = "abc"
        bad = interaction()
        await modal.on_submit(bad)
        self.assertEqual(view.endings, ("값", "릇"))
        self.assertTrue(bad.response.send_message.await_args.kwargs["ephemeral"])

        hit = interaction()
        await view.extract(hit)
        hit.response.defer.assert_awaited_once_with(thinking=True)
        kwargs = hit.followup.send.await_args.kwargs
        self.assertEqual(kwargs["file"].filename, "표준_명사수사부사_값릇제거.txt")
        self.assertIn("남은 단어", kwargs["embed"].description)
        view.stop()

    async def test_extract_guards(self):
        _, view = await self.open()
        await view.all_off(interaction())
        hit = interaction()
        await view.extract(hit)
        self.assertIn("하나 이상", hit.response.send_message.await_args.args[0])
        view.selected = {"구"}
        with patch.object(bot, "build_extract", return_value=SimpleNamespace(kept=0)):
            hit = interaction()
            await view.extract(hit)
        self.assertIn("하나도 없어", hit.followup.send.await_args.args[0])
        view.busy = True
        hit = interaction()
        await view.extract(hit)
        self.assertIn("만드는 중", hit.response.send_message.await_args.args[0])
        view.stop()

    async def test_only_owner_and_reopen_closes_old_panel(self):
        message, view = await self.open()
        stranger = interaction(user=99)
        self.assertFalse(await view.interaction_check(stranger))
        self.assertTrue(stranger.response.send_message.await_args.kwargs["ephemeral"])
        self.assertTrue(await view.interaction_check(interaction()))
        _, newer = await self.open()
        self.assertTrue(view.closed and view.is_finished())
        self.assertTrue(all(item.disabled for item in view.children))
        view.message.edit.assert_awaited()
        self.assertIs(bot._open_panels[(STANDARD_CHANNEL, OWNER)], newer)
        await newer.on_timeout()
        self.assertNotIn((STANDARD_CHANNEL, OWNER), bot._open_panels)

    async def test_upload_failure(self):
        _, view = await self.open()
        hit = interaction()
        response = SimpleNamespace(status=413, reason="Payload Too Large")
        hit.followup.send = AsyncMock(side_effect=[discord.HTTPException(response, "too large"), None])
        await view.extract(hit)
        self.assertIn("파일을 보내지 못했습니다", hit.followup.send.await_args.args[0])
        self.assertFalse(view.busy)
        view.stop()

    async def test_help_unknown_errors_and_guards(self):
        message = self.message("!도움", COMPLEX_CHANNEL)
        await bot.handle_message(message)
        self.assertIn("복합사전 맞춤사전", message.channel.send.await_args.kwargs["embed"].title)
        message = self.message("!공격 기")
        self.assertTrue(await bot.handle_message(message))
        self.assertIn("`!맞춤`", message.channel.send.await_args.args[0])
        message = self.message("!제거 abc")
        await bot.handle_message(message)
        self.assertIn("쓸 수 없습니다", message.channel.send.await_args.args[0])
        for message in (self.message("!맞춤", 1581635061709541498), self.message("!맞춤", guild=False),
                        self.message("!맞춤", bot_author=True), self.message("맞춤")):
            self.assertFalse(await bot.handle_message(message))
            message.channel.send.assert_not_awaited()

    async def test_without_pos_file(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(bot, "DATA_DIR", Path(folder)), \
                patch.dict(bot._summaries, clear=True):
            write_sample(folder, pos=False)
            message, view = await self.open()
            self.assertIn("품사 정보를 불러오지 못해", message.channel.send.await_args.kwargs["embed"].description)
            self.assertTrue(all(button.disabled for button in view.toggles.values()))
            hit = interaction()
            await view.extract(hit)
            self.assertEqual(hit.followup.send.await_args.kwargs["file"].filename, "표준_전체.txt")
            view.stop()

    async def test_missing_word_file(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(bot, "DATA_DIR", Path(folder)), \
                patch.dict(bot._summaries, clear=True):
            message = self.message("!맞춤")
            await bot.handle_message(message)
            self.assertIn("단어 파일을 읽지 못했습니다", message.channel.send.await_args.args[0])


if __name__ == "__main__":
    unittest.main()
