"""맞춤사전: parsing, filtering against a plain endswith check, file packing and Discord handling."""
import io
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch
import zipfile

import discord

import custom_dict_bot as bot
from hunmin_engine import COMPLEX, STANDARD, WORD_FILES

ROOT = Path(__file__).resolve().parents[1]
STANDARD_CHANNEL, COMPLEX_CHANNEL = 1581661670592348280, 1581661958485315604


def file_words(result):
    data = result.payload
    if result.zipped:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            names = archive.namelist()
            assert names == [result.filename[:-4] + ".txt"], names
            data = archive.read(names[0])
    assert data.endswith(b"\n")
    return data.decode().split("\n")[:-1]


class ParseTests(unittest.TestCase):
    def test_endings(self):
        self.assertEqual(bot.parse_request("!제거 값"), ("값",))
        self.assertEqual(bot.parse_request("  !제거   값 릇,늄 · 값 "), ("값", "릇", "늄"))
        self.assertEqual(bot.parse_request("!제거값"), ("값",))
        self.assertEqual(bot.parse_request("!제거 하다"), ("하다",))
        self.assertIsNone(bot.parse_request("!공격 기"))
        self.assertIsNone(bot.parse_request("제거 값"))
        for content in ("!제거", "!제거   ", "!제거 ㄱ", "!제거 a", "!제거 값!", "!제거 " + "가" * 11,
                        "!제거 " + " ".join(chr(0xAC00 + i) for i in range(31))):
            with self.subTest(content=content), self.assertRaises(ValueError):
                bot.parse_request(content)


class BuildTests(unittest.TestCase):
    def write(self, folder, words, newline=True):
        text = "\n".join(words) + ("\n" if newline else "")
        for name in WORD_FILES.values():
            (Path(folder) / name).write_text(text, encoding="utf-8")

    def test_small_list(self):
        with tempfile.TemporaryDirectory() as folder:
            self.write(folder, ["가격값", "값", "값어치", "그릇", "나무", "알루미늄", "하다", "할"], newline=False)
            result = bot.build_removal(STANDARD, ("값", "릇"), folder)
            self.assertEqual((result.total, result.removed, result.kept), (8, 3, 5))
            self.assertEqual(result.counts, (("값", 2), ("릇", 1)))
            self.assertEqual(result.examples, ("가격값", "값", "그릇"))
            self.assertEqual(file_words(result), ["값어치", "나무", "알루미늄", "하다", "할"])
            self.assertEqual(result.filename, "표준_값릇_제거.txt")
            self.assertFalse(result.zipped)
            longest = bot.build_removal(STANDARD, ("값", "격값"), folder)
            self.assertEqual(longest.counts, (("값", 2), ("격값", 1)))
            self.assertEqual(longest.removed, 2)
            none = bot.build_removal(STANDARD, ("늄늄",), folder)
            self.assertEqual(none.removed, 0)
            self.assertEqual(file_words(none), ["가격값", "값", "값어치", "그릇", "나무", "알루미늄", "하다", "할"])

    def test_zip_over_the_text_limit_and_long_names(self):
        with tempfile.TemporaryDirectory() as folder:
            self.write(folder, ["가격값", "나무"])
            with patch.object(bot, "TEXT_LIMIT", 3):
                result = bot.build_removal(COMPLEX, tuple("값가나다라마바"), folder)
            self.assertTrue(result.zipped)
            self.assertEqual(result.filename, "복합_값가나다라외2_제거.zip")
            self.assertEqual(file_words(result), ["나무"])

    def test_real_lists_match_plain_endswith(self):
        cases = {STANDARD: [("값",), ("값", "릇", "늄"), ("기",), ("하다",)], COMPLEX: [("값",), ("다", "튬")]}
        expected_removed = {(STANDARD, ("값",)): 158, (STANDARD, ("값", "릇", "늄")): 363, (COMPLEX, ("값",)): 733}
        for mode, endings_list in cases.items():
            words = (ROOT / WORD_FILES[mode]).read_text(encoding="utf-8").split("\n")
            words = [word for word in words if word]
            for endings in endings_list:
                with self.subTest(mode=mode, endings=endings):
                    result = bot.build_removal(mode, endings)
                    kept = [word for word in words if not word.endswith(endings)]
                    self.assertEqual(result.total, len(words))
                    self.assertEqual(result.removed, len(words) - len(kept))
                    self.assertEqual(file_words(result), kept)
                    self.assertEqual(result.zipped, mode == COMPLEX)
                    self.assertLess(len(result.payload), 10 * 1024 * 1024)
                    if (mode, endings) in expected_removed:
                        self.assertEqual(result.removed, expected_removed[mode, endings])

    def test_embed(self):
        result = bot.build_removal(STANDARD, ("값", "릇", "늄"))
        embed = bot.result_embed(result)
        self.assertIn("값·릇·늄", embed.title)
        self.assertIn("전체 **291,652**개 → **363**개 제거 → 남은 단어 **291,289**개", embed.description)
        self.assertIn("값 158 · 릇 82 · 늄 123", embed.description)
        self.assertIn("제거된 예: 가늠값, 가돌리늄, 가재무릇", embed.description)
        self.assertIn("`표준_값릇늄_제거.txt` · 3.4MB · txt", embed.description)
        self.assertLessEqual(len(embed.description), 4096)


class DiscordTests(unittest.IsolatedAsyncioTestCase):
    def message(self, content, channel=STANDARD_CHANNEL, *, bot_author=False, guild=True):
        return SimpleNamespace(content=content, author=SimpleNamespace(id=10, bot=bot_author),
                               guild=SimpleNamespace(id=1) if guild else None,
                               channel=SimpleNamespace(id=channel, send=AsyncMock()))

    async def test_sends_file_in_each_channel(self):
        for channel, mode, suffix in ((STANDARD_CHANNEL, STANDARD, ".txt"), (COMPLEX_CHANNEL, COMPLEX, ".zip")):
            message = self.message("!제거 값", channel)
            self.assertTrue(await bot.handle_message(message))
            kwargs = message.channel.send.await_args.kwargs
            self.assertIn(f"{mode}사전", kwargs["embed"].title)
            self.assertIsInstance(kwargs["file"], discord.File)
            self.assertEqual(kwargs["file"].filename, f"{mode}_값_제거{suffix}")

    async def test_help_usage_unknown_and_nothing_removed(self):
        message = self.message("!맞춤", COMPLEX_CHANNEL)
        await bot.handle_message(message)
        self.assertIn("복합사전 맞춤사전", message.channel.send.await_args.kwargs["embed"].title)
        message = self.message("!제거")
        await bot.handle_message(message)
        self.assertIn("예: `!제거 값`", message.channel.send.await_args.args[0])
        message = self.message("!공격 기")
        self.assertTrue(await bot.handle_message(message))
        self.assertIn("`!제거 <끝 글자>`", message.channel.send.await_args.args[0])
        message = self.message("!제거 값릇늄")
        await bot.handle_message(message)
        self.assertNotIn("file", message.channel.send.await_args.kwargs)
        self.assertIn("띄어 써 주세요", message.channel.send.await_args.args[0])

    async def test_guards(self):
        for message in (self.message("!제거 값", 1581635061709541498), self.message("!제거 값", guild=False),
                        self.message("!제거 값", bot_author=True), self.message("제거 값")):
            self.assertFalse(await bot.handle_message(message))
            message.channel.send.assert_not_awaited()

    async def test_missing_file_and_upload_failure(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(bot, "DATA_DIR", Path(folder)):
            message = self.message("!제거 값")
            await bot.handle_message(message)
            self.assertIn("단어 파일을 읽지 못했습니다", message.channel.send.await_args.args[0])
        response = SimpleNamespace(status=413, reason="Payload Too Large")
        message = self.message("!제거 값")
        message.channel.send = AsyncMock(side_effect=[discord.HTTPException(response, "too large"), None])
        await bot.handle_message(message)
        self.assertIn("파일을 보내지 못했습니다", message.channel.send.await_args.args[0])


if __name__ == "__main__":
    unittest.main()
