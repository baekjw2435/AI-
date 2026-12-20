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
import eoin_books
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


# 낱말집 fixture: book 0 = 포켓몬스터, book 1 = 속담. 고와값 is in both and on two rows.
BOOKS = ("포켓몬스터", "속담")
BOOK_ROWS = ("가가\t1\t맨 앞", "고와값\t0,1\t뜻 하나", "고와값\t1\t뜻 둘", "나무\t0\t사전에도 있음",
             "피카츄\t0\t전기 쥐", "힣힣\t1\t맨 뒤")


def write_books(folder, names=BOOKS, rows=BOOK_ROWS):
    path = eoin_books.book_path(folder)
    path.parent.mkdir(parents=True, exist_ok=True)
    import gzip, json
    path.write_bytes(gzip.compress((json.dumps(list(names), ensure_ascii=False) + "\n" + "\n".join(rows) + "\n").encode()))
    return path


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
        self.assertEqual(bot.parse_command("!밴 값 릇"), ("panel", ("값", "릇")))
        self.assertEqual(bot.parse_command("!음절밴 늄"), ("panel", ("늄",)))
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

    def test_books_are_added_and_banned_too(self):
        with tempfile.TemporaryDirectory() as folder:
            write_sample(folder)
            write_books(folder)
            # 부사 (빨리) + 포켓몬스터 (고와값 나무 피카츄); 나무 is a 명사 so it comes from the book; 값 is banned.
            result = bot.build_extract(STANDARD, ("부사",), ("값",), folder, books=(0,))
            self.assertEqual(file_words(result), ["나무", "빨리", "피카츄"])
            self.assertEqual((result.picked, result.added, result.removed, result.kept, result.book_words), (1, 3, 1, 3, 3))
            self.assertEqual(result.books, ("포켓몬스터",))
            self.assertEqual(result.filename, "표준_부사_포켓몬스터더함_값제거.txt")
            self.assertEqual(result.examples, ("고와값",))

            # Every 품사 + both books: book words before the first and after the last dictionary word,
            # and words already in the dictionary are not doubled.
            both = bot.build_extract(COMPLEX, CATEGORIES, (), folder, books=(1, 0, 1))
            self.assertEqual(file_words(both), sorted(set(SAMPLE) | {"가가", "고와값", "피카츄", "힣힣"}))
            self.assertEqual((both.picked, both.added, both.kept, both.book_words), (10, 4, 14, 5))
            self.assertEqual(both.books, BOOKS)
            self.assertEqual(both.filename, "복합_낱말집2권더함.txt")

            only = bot.build_extract(STANDARD, (), ("힣",), folder, books=(1,))
            self.assertEqual(file_words(only), ["가가", "고와값"])
            self.assertEqual((only.picked, only.added, only.removed), (0, 3, 1))
            self.assertEqual(only.filename, "표준_낱말집만_속담_힣제거.txt")
            embed = bot.result_embed(only).description
            self.assertIn("품사: **없음** · 음절 밴: **힣**", embed)
            self.assertIn("낱말집: **속담** (1권 · 단어 3개", embed)
            self.assertIn("낱말집 더함 **+3**개 → 음절 밴 제거 **1**개 → 남은 단어 **2**개", embed)

            # No 품사 file is needed when no 품사 is on.
            (Path(folder) / bot.POS_FILES[STANDARD]).unlink()
            self.assertEqual(file_words(bot.build_extract(STANDARD, (), (), folder, books=(0,))), ["고와값", "나무", "피카츄"])

    def test_book_file_helpers(self):
        with tempfile.TemporaryDirectory() as folder:
            path = write_books(folder)
            catalog = eoin_books.load_catalog(path)
            self.assertEqual((catalog.names, catalog.counts, catalog.words), (BOOKS, (3, 3), 5))
            self.assertEqual(eoin_books.words_of({0}, path), (BOOKS, ["고와값".encode(), "나무".encode(), "피카츄".encode()]))
            write_books(folder, rows=("가\t2\t번호가 목록 밖",))
            with self.assertRaises(ValueError):
                eoin_books.load_catalog(path)
        names = ("한국 대중음악", "대중음악 가수", "포켓몬스터", "포켓몬 기술", "음악")
        self.assertEqual(eoin_books.find_books(names, "대중 음악"), [1, 0])  # 대중음악으로 시작하는 이름이 먼저
        self.assertEqual(eoin_books.find_books(names, "포켓몬"), [2, 3])
        self.assertEqual(eoin_books.find_books(names, "음악"), [4, 0, 1])
        self.assertEqual(eoin_books.find_books(names, "  "), [])
        self.assertEqual(eoin_books.books_label(names, {4, 0, 2, 3}), "한국 대중음악 · 포켓몬스터 · 포켓몬 기술 외 1권")

    def test_real_books(self):
        catalog = eoin_books.load_catalog(eoin_books.book_path())
        self.assertEqual((len(catalog), catalog.words), (180, 206288))
        pokemon = catalog.names.index("포켓몬스터")
        result = bot.build_extract(STANDARD, ("명사",), ("값",), books=(pokemon,))
        words = file_words(result)
        self.assertEqual(result.book_words, catalog.counts[pokemon])
        self.assertEqual(len(words), result.kept)
        self.assertEqual(words, sorted(set(words)))
        self.assertIn("피카츄", words)
        self.assertFalse(any(word.endswith("값") for word in words))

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
        self.assertIn("품사: **명사·부사** · 음절 밴: **값 · 릇 · 늄**", embed.description)
        self.assertIn("전체 **291,652**개 → 품사 고르기 **223,280**개 → 음절 밴 제거 **", embed.description)
        self.assertIn("`표준_명사부사_값릇늄제거.txt`", embed.description)
        self.assertLessEqual(len(embed.description), 4096)
        every = bot.result_embed(bot.build_extract(STANDARD, CATEGORIES, ("값",)))
        self.assertIn("전체 **291,652**개 → 음절 밴 제거 **158**개 → 남은 단어 **291,494**개", every.description)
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
        bot._last_books.clear()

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
            self.assertIn("음절 밴: **값 · 릇**", embed.description)
            self.assertIn("낱말집: **없음**", embed.description)
            self.assertEqual(view.endings, ("값", "릇"))
            self.assertEqual(len(view.children), len(CATEGORIES) + 5)
            rows = [child.row for child in view.children]
            self.assertTrue(all(rows.count(row) <= 5 for row in set(rows)), rows)
            self.assertEqual(rows[-5:], [bot.CONTROL_ROW] * 5)
            self.assertEqual([child.label for child in view.children[-5:]],
                             ["전체 켜기", "전체 끄기", "✏️ 음절 밴", "📚 낱말집", "📥 추출"])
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

    async def test_book_mode_pick_search_and_extract(self):
        message, view = await self.open()
        await view.show_books(interaction())
        self.assertTrue(view.book_mode)
        kinds = [type(child).__name__ for child in view.children]
        self.assertEqual(kinds, ["Select"] + ["Button"] * 7)
        rows = [child.row for child in view.children]
        self.assertTrue(all(rows.count(row) <= 5 for row in set(rows)) and max(rows) < 5, rows)
        picker = view.picker
        self.assertEqual(len(picker.select.options), 25)
        self.assertTrue(picker.previous_button.disabled)

        hit = interaction()
        await picker.next(hit)
        self.assertEqual(picker.page, 1)
        self.assertIn("2/8쪽", picker.select.placeholder)

        hit = interaction()
        await picker.find(hit)
        modal = hit.response.send_modal.await_args.args[0]
        modal.text._value = "포켓몬"
        await modal.on_submit(hit)
        pokemon = picker.catalog.names.index("포켓몬스터")
        self.assertEqual([option.value for option in picker.select.options], [str(pokemon)])
        picker.select._values = [str(pokemon)]
        hit = interaction()
        await picker.picked(hit)
        self.assertEqual(view.books, {pokemon})
        embed = hit.response.edit_message.await_args.kwargs["embed"]
        self.assertIn("낱말집: **포켓몬스터 (1권 · ", embed.description)
        self.assertTrue(picker.select.options[0].default)

        modal.text._value = "없는낱말집이름"
        hit = interaction()
        await modal.on_submit(hit)
        self.assertIsNone(picker.matches)
        self.assertIn("맞는 낱말집이 없습니다", hit.response.edit_message.await_args.kwargs["embed"].description)

        await view.all_off(interaction())
        hit = interaction()
        await view.extract(hit)
        kwargs = hit.followup.send.await_args.kwargs
        self.assertEqual(kwargs["file"].filename, "표준_낱말집만_포켓몬스터.txt")
        self.assertIn("낱말집 더함", kwargs["embed"].description)

        await view.show_parts(interaction())
        self.assertFalse(view.book_mode)
        self.assertEqual(len(view.children), len(CATEGORIES) + 5)
        # The choice carries over to the next panel of the same person.
        _, newer = await self.open()
        self.assertEqual(newer.books, {pokemon})
        hit = interaction()
        await newer.picker.clear(hit)
        self.assertEqual(newer.books, set())
        newer.stop()

    async def test_extract_guards(self):
        _, view = await self.open()
        await view.all_off(interaction())
        hit = interaction()
        await view.extract(hit)
        self.assertIn("낱말집을 골라", hit.response.send_message.await_args.args[0])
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

    async def test_without_pos_or_book_file(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(bot, "DATA_DIR", Path(folder)), \
                patch.dict(bot._summaries, clear=True), patch.dict(bot._catalogs, clear=True):
            write_sample(folder, pos=False)
            message, view = await self.open()
            self.assertIn("품사 정보를 불러오지 못해", message.channel.send.await_args.kwargs["embed"].description)
            self.assertTrue(all(button.disabled for button in view.toggles.values()))
            self.assertIsNone(view.picker)
            self.assertIn("낱말집: 자료를 불러오지 못해", message.channel.send.await_args.kwargs["embed"].description)
            self.assertTrue(next(c for c in view.children if c.label == "📚 낱말집").disabled)
            hit = interaction()
            await view.extract(hit)
            self.assertEqual(hit.followup.send.await_args.kwargs["file"].filename, "표준_전체.txt")
            view.stop()

    async def test_missing_word_file(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(bot, "DATA_DIR", Path(folder)), \
                patch.dict(bot._summaries, clear=True), patch.dict(bot._catalogs, clear=True):
            message = self.message("!맞춤")
            await bot.handle_message(message)
            self.assertIn("단어 파일을 읽지 못했습니다", message.channel.send.await_args.args[0])


if __name__ == "__main__":
    unittest.main()
