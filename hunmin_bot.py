"""Hunmin lookup in two fixed dictionary channels; no game state required.

`!ㅎㅅ` searches the channel's dictionary, `!어인정 ㅎㅅ` adds every 어인정 낱말집, and
`!낱말집 ㅎㅅ` opens a panel where the person picks the 낱말집 to add.
"""
from dataclasses import dataclass
from pathlib import Path
import re

import discord

import eoin_books
from book_picker import BookPicker
from hunmin_engine import COMPLEX, STANDARD, WORD_FILES, HunminBooks, HunminDictionary, merge_words, normalize_pair


CHANNEL_MODES = {1553954061294772335: STANDARD, 1553954129712254976: COMPLEX}
HELP_COMMANDS = {"!훈민", "!도움", "!도움말", "!help", "!명령어", "!모드"}
EOIN_COMMAND = "!어인정"
BOOK_COMMAND = "!낱말집"
DICTIONARIES = {}
BOOKS = {}  # "index" -> HunminBooks, when the 낱말집 file loaded
PAGE_SIZE = 30
BOOK_TIMEOUT = 600
COLOR = 0xC2F74A
PAGE_RULE = re.compile(r"[1-9][0-9]{0,4}")
_last_books = {}  # (channel, user) -> the 낱말집 chosen last time, so a new search starts from them
_open_views = {}


def load_dictionaries():
    loaded = {}
    for mode, filename in WORD_FILES.items():
        try:
            dictionary = HunminDictionary.from_file(Path(__file__).parent / filename)
        except (OSError, UnicodeError) as error:
            print(f"[경고] 훈민 {mode} 사전 로드 실패: {error}")
            continue
        loaded[mode] = dictionary
        print(f"[로드] 훈민 {mode} {dictionary.word_count:,}단어 · 원본 {dictionary.source_rows:,}행")
    DICTIONARIES.clear()
    DICTIONARIES.update(loaded)
    BOOKS.clear()
    try:
        books = HunminBooks.from_file(eoin_books.book_path())
    except (OSError, ValueError, UnicodeError, EOFError) as error:
        print(f"[경고] 훈민 낱말집 자료 로드 실패: {error}")
        return
    BOOKS["index"] = books
    print(f"[로드] 훈민 낱말집 {len(books.catalog)}권 · {books.catalog.words:,}단어 중 훈민 {books.word_count:,}단어")


def parse_page(text, example):
    if not PAGE_RULE.fullmatch(text):
        raise ValueError(f"페이지는 1 이상의 정수로 입력해 주세요. 예: `{example}`")
    return int(text)


def parse_request(content):
    parts = content.strip().split()
    if len(parts) not in (1, 2) or not parts[0].startswith("!"):
        raise ValueError("초성 두 글자를 붙여 입력해 주세요. 예: `!ㅎㅅ` · 다음 페이지: `!ㅎㅅ 2`")
    pair = normalize_pair(parts[0][1:])
    page = parse_page(parts[1], "!ㅎㅅ 2") if len(parts) == 2 else 1
    return pair, page


def parse_command(content):
    """('base', pair, page), ('eoin', pair, page) or ('books', pair, 낱말집 search words)."""
    content = content.strip()
    if content.startswith(EOIN_COMMAND):
        parts = content[len(EOIN_COMMAND):].split()
        if len(parts) not in (1, 2):
            raise ValueError("`!어인정 ㅎㅅ`처럼 초성 두 글자를 함께 입력해 주세요. 다음 페이지: `!어인정 ㅎㅅ 2`")
        pair = normalize_pair(parts[0])
        page = parse_page(parts[1], f"!어인정 {pair} 2") if len(parts) == 2 else 1
        return "eoin", pair, page
    if content.startswith(BOOK_COMMAND):
        parts = content[len(BOOK_COMMAND):].split()
        if not parts:
            raise ValueError("`!낱말집 ㅎㅅ`처럼 초성 두 글자를 함께 입력해 주세요. "
                             "낱말집 이름을 뒤에 적으면 바로 찾습니다: `!낱말집 ㅎㅅ 포켓몬`")
        return "books", normalize_pair(parts[0]), " ".join(parts[1:])
    pair, page = parse_request(content)
    return "base", pair, page


def help_embed(mode):
    embed = discord.Embed(
        title=f"🔡 훈민정음 · {mode}사전",
        description=(
            "`!ㅎㅅ`처럼 초성 두 글자를 입력해 주세요.\n"
            "앞 초성이 한 번 이상 이어진 뒤, 뒤 초성이 한 번 이상 이어지는 단어를 찾습니다.\n"
            "예: `ㅎㅎㅎㅅ` · `ㅎㅎㅅㅅ` · `ㅎㅅㅅㅅ`\n\n"
            "`!ㅇㅇ` · `!ㅈㅈ`처럼 같은 초성도 가능합니다.\n"
            "두 글자 이상 단어를 **긴 순서**, 같은 길이는 **가나다순**으로 표시합니다.\n"
            "단어 뒤 숫자는 글자 수입니다. 예: `현수선상수5`\n\n"
            f"`!어인정 ㅎㅅ` — {mode}사전에 **어인정 낱말집 전부**를 더해서 찾습니다.\n"
            f"`!낱말집 ㅎㅅ` — {mode}사전에 **고른 낱말집**만 더해서 찾습니다. 판에서 목록을 넘기거나 "
            "🔍 낱말집 찾기로 이름을 찾아 켜 주세요. `!낱말집 ㅎㅅ 포켓몬`처럼 이름을 뒤에 적으면 바로 찾고, "
            "하나만 맞으면 켜 둡니다. 고른 낱말집은 다음 `!낱말집`에도 이어집니다.\n\n"
            "한 페이지에 최대 30개씩 표시합니다. 이전·다음 버튼 또는 `!ㅎㅅ 2`로 넘겨 주세요."
        ),
        color=COLOR,
    )
    embed.set_footer(text=f"이 채널은 {mode}사전 훈민정음 전용입니다.")
    return embed


@dataclass(frozen=True)
class SearchResult:
    mode: str
    pair: str
    total: int
    pages: tuple
    source: str = ""
    header: str = ""
    command: str = None  # how to ask for a page, shown in the footer; None when only buttons turn pages
    added: int = 0

    @property
    def page_count(self):
        return max(1, len(self.pages))

    def embed(self, page=0):
        if not 0 <= page < self.page_count:
            raise ValueError(f"페이지는 1~{self.page_count:,} 사이로 입력해 주세요.")
        description = (self.header + "\n") if self.header else ""
        description += f"검색 결과 **{self.total:,}개** · 긴 순서 · 같은 길이는 가나다순"
        description += "\n\n" + (self.pages[page] if self.pages else "해당하는 단어가 없습니다.")
        embed = discord.Embed(
            title=f"🔡 {self.pair} · {self.source or self.mode + '사전'} 훈민정음",
            description=description,
            color=COLOR,
        )
        hint = f"{self.command} <페이지>" if self.command else "이전·다음 버튼으로 넘겨 주세요"
        embed.set_footer(text=f"숫자는 글자 수 · {page + 1}/{self.page_count}페이지 · {hint}")
        return embed


def build_result(dictionary, mode, pair, extra=None, source="", header="", command=None):
    """Result pages for `pair`; `extra` are 낱말집 words to add (already in result order)."""
    pair = normalize_pair(pair)
    words, added = dictionary.search(pair), 0
    if extra is not None:
        words, added = merge_words(words, extra)
    pages, lines, length = [], [], 0
    for word in words:
        line = f"{word}{len(word)}"
        if lines and (len(lines) >= PAGE_SIZE or length + len(line) + 1 > 3500):
            pages.append("\n".join(lines))
            lines, length = [], 0
        lines.append(line)
        length += len(line) + 1
    if lines:
        pages.append("\n".join(lines))
    return SearchResult(mode, pair, len(words), tuple(pages), source, header,
                        f"!{pair}" if command is None else command or None, added)


def build_eoin_result(dictionary, books, mode, pair):
    pair = normalize_pair(pair)
    result = build_result(dictionary, mode, pair, books.search(pair), f"{mode}사전 + 어인정",
                          command=f"!어인정 {pair}")
    header = (f"사전 **{result.total - result.added:,}**개 + 어인정 **{result.added:,}**개 "
              f"(사전에 없는 낱말집 단어 · 낱말집 {len(books.catalog)}권 전부)")
    return SearchResult(result.mode, pair, result.total, result.pages, result.source, header, result.command, result.added)


class SearchView(discord.ui.View):
    def __init__(self, result, owner_id, channel_id, page=0):
        super().__init__(timeout=180)
        self.result, self.owner_id, self.channel_id = result, owner_id, channel_id
        self.page, self.message = page, None
        self.update_buttons()

    def update_buttons(self):
        self.previous.disabled = self.page == 0
        self.next_page.disabled = self.page >= self.result.page_count - 1

    async def interaction_check(self, interaction):
        if interaction.channel_id != self.channel_id or interaction.user.id != self.owner_id:
            await interaction.response.send_message("검색한 사람만 페이지를 넘길 수 있습니다. 직접 검색해 주세요.", ephemeral=True)
            return False
        return True

    async def move(self, interaction, delta):
        self.page = max(0, min(self.page + delta, self.result.page_count - 1))
        self.update_buttons()
        await interaction.response.edit_message(embed=self.result.embed(self.page), view=self)

    @discord.ui.button(label="이전", style=discord.ButtonStyle.secondary)
    async def previous(self, interaction, button):
        await self.move(interaction, -1)

    @discord.ui.button(label="다음", style=discord.ButtonStyle.secondary)
    async def next_page(self, interaction, button):
        await self.move(interaction, 1)

    async def on_timeout(self):
        for button in self.children:
            button.disabled = True
        if self.message:
            try:
                await self.message.edit(view=self)
            except discord.HTTPException:
                pass


class BookView(discord.ui.View):
    """`!낱말집 ㅎㅅ`: the channel's dictionary plus the 낱말집 the person turns on, with result pages."""

    def __init__(self, dictionary, books, mode, pair, owner_id, channel_id, selected=(), query=""):
        super().__init__(timeout=BOOK_TIMEOUT)
        self.dictionary, self.books, self.mode, self.pair = dictionary, books, mode, normalize_pair(pair)
        self.owner_id, self.channel_id = owner_id, channel_id
        self.page, self.message, self.closed = 0, None, False
        self.picker = BookPicker(books.catalog, selected, self.changed)
        if query:
            found = self.picker.search(query)
            if len(found) == 1:
                self.picker.selected.add(found[0])
        for item in self.picker.items(row=0):
            self.add_item(item)
        self.previous = discord.ui.Button(label="이전", style=discord.ButtonStyle.secondary, row=2)
        self.previous.callback = self.previous_page
        self.next_page = discord.ui.Button(label="다음", style=discord.ButtonStyle.secondary, row=2)
        self.next_page.callback = self.following_page
        self.add_item(self.previous)
        self.add_item(self.next_page)
        self.rebuild()

    def rebuild(self):
        selected = self.picker.selected
        _last_books[(self.channel_id, self.owner_id)] = set(selected)
        extra = self.books.search(self.pair, selected) if selected else None
        result = build_result(self.dictionary, self.mode, self.pair, extra, f"{self.mode}사전 + 낱말집", command="")
        if selected:
            lines = [f"낱말집: **{self.picker.summary()}**",
                     f"사전 **{result.total - result.added:,}**개 + 낱말집 **{result.added:,}**개 (사전에 없는 단어)"]
        else:
            lines = ["고른 낱말집이 없어 사전 단어만 보여 드립니다. 아래 목록이나 🔍 낱말집 찾기로 골라 주세요."]
        if self.picker.notice:
            lines.append(self.picker.notice)
        self.result = SearchResult(result.mode, result.pair, result.total, result.pages, result.source,
                                   "\n".join(lines), None, result.added)
        self.page = min(self.page, self.result.page_count - 1)
        self.picker.paint()
        self.update_buttons()

    def update_buttons(self):
        self.previous.disabled = self.page == 0
        self.next_page.disabled = self.page >= self.result.page_count - 1

    def embed(self):
        embed = self.result.embed(self.page)
        if self.closed:
            embed.set_footer(text=f"닫힌 판입니다. 다시 찾으려면 !낱말집 {self.pair}")
        return embed

    async def interaction_check(self, interaction):
        if interaction.channel_id != self.channel_id or interaction.user.id != self.owner_id:
            await interaction.response.send_message("검색한 사람만 누를 수 있습니다. `!낱말집 ㅎㅅ`으로 직접 찾아 주세요.",
                                                    ephemeral=True)
            return False
        return True

    async def changed(self, interaction):
        self.page = 0
        self.rebuild()
        await interaction.response.edit_message(embed=self.embed(), view=self)

    async def turn(self, interaction, delta):
        self.page = max(0, min(self.page + delta, self.result.page_count - 1))
        self.update_buttons()
        await interaction.response.edit_message(embed=self.embed(), view=self)

    async def previous_page(self, interaction):
        await self.turn(interaction, -1)

    async def following_page(self, interaction):
        await self.turn(interaction, 1)

    async def close(self):
        if self.closed:
            return
        self.closed = True
        self.stop()
        if _open_views.get((self.channel_id, self.owner_id)) is self:
            del _open_views[(self.channel_id, self.owner_id)]
        for item in self.children:
            item.disabled = True
        if self.message:
            try:
                await self.message.edit(embed=self.embed(), view=self)
            except discord.HTTPException:
                pass

    async def on_timeout(self):
        await self.close()


async def open_book_view(message, dictionary, books, mode, pair, query):
    key = (message.channel.id, message.author.id)
    previous = _open_views.pop(key, None)
    if previous is not None:
        await previous.close()
    view = BookView(dictionary, books, mode, pair, message.author.id, message.channel.id,
                    _last_books.get(key, ()), query)
    view.message = await message.channel.send(embed=view.embed(), view=view)
    _open_views[key] = view


async def handle_message(message):
    mode = CHANNEL_MODES.get(message.channel.id)
    if mode is None or message.author.bot or message.guild is None:
        return False
    content = message.content.strip()
    if not content.startswith("!"):
        return False
    if content in HELP_COMMANDS:
        await message.channel.send(embed=help_embed(mode))
        return True
    try:
        kind, pair, extra = parse_command(content)
        dictionary = DICTIONARIES.get(mode)
        if dictionary is None:
            await message.channel.send(f"훈민정음 {mode} 단어 자료를 불러오지 못했습니다. 운영자가 배포 로그를 확인해야 합니다.")
            return True
        books = BOOKS.get("index")
        if kind != "base" and books is None:
            await message.channel.send("낱말집 자료를 불러오지 못했습니다. 운영자가 배포 로그를 확인해야 합니다.")
            return True
        if kind == "books":
            await open_book_view(message, dictionary, books, mode, pair, extra)
            return True
        result = build_result(dictionary, mode, pair) if kind == "base" else build_eoin_result(dictionary, books, mode, pair)
        page = extra
        embed = result.embed(page - 1)
        if result.page_count > 1:
            view = SearchView(result, message.author.id, message.channel.id, page - 1)
            view.message = await message.channel.send(embed=embed, view=view)
        else:
            await message.channel.send(embed=embed)
    except ValueError as error:
        await message.channel.send(str(error))
    return True
