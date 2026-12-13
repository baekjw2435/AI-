"""Meaning lookup (십자말풀이) in one fixed channel: `!일반 <뜻>` for 표준사전, `!어인정 <뜻>` for 어인정 낱말집."""
import asyncio
import ctypes
from dataclasses import dataclass

import discord

import meaning_engine as engine
from meaning_engine import EOINJEONG, STANDARD


CHANNEL_ID = 1581635061709541498
COMMANDS = (("!일반", STANDARD), ("!표준", STANDARD), ("!어인정", EOINJEONG))
HELP_COMMANDS = {"!뜻", "!도움", "!도움말", "!help", "!명령어"}
TITLES = {STANDARD: "표준사전", EOINJEONG: "어인정"}
DICTIONARIES = {}
PAGE_SIZE = 15
SNIPPET = 110
MAX_QUERY = 100
MAX_BOOKS = 2
COLOR = 0x5AA9E6
USAGE = ("뜻을 함께 입력해 주세요. 예: `!일반 기차가` · `!어인정 기차가`\n"
         "`~역`은 역으로 끝나는 뜻, `~보라색~`은 보라색이 들어간 뜻, `기차~역`은 기차로 시작해 역으로 끝나는 뜻입니다.")


def load_dictionaries():
    loaded = {}
    for mode in (STANDARD, EOINJEONG):
        try:
            dictionary = engine.load(mode)
        except (OSError, ValueError, UnicodeError, EOFError) as error:
            print(f"[경고] 뜻 검색 {TITLES[mode]} 자료 로드 실패: {error}")
            continue
        loaded[mode] = dictionary
        print(f"[로드] 뜻 검색 {TITLES[mode]} {dictionary.word_count:,}단어 · {dictionary.row_count:,}행")
    DICTIONARIES.clear()
    DICTIONARIES.update(loaded)
    try:  # Loading frees a lot of short-lived memory; hand it back to the system on Linux.
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):
        pass


def parse_request(content):
    """(mode, query, pieces) for a lookup command, None for any other text.

    Raises ValueError with a usage message when the command has no searchable pattern.
    """
    content = content.strip()
    for command, mode in COMMANDS:
        if content.startswith(command):
            query = " ".join(content[len(command):].split())
            if len(query) > MAX_QUERY:
                raise ValueError(f"뜻은 {MAX_QUERY}자 이내로 입력해 주세요.")
            pieces = engine.parse_pattern(query)
            if pieces is None:
                raise ValueError(USAGE)
            return mode, query, pieces
    return None


def help_embed():
    embed = discord.Embed(
        title="📖 뜻으로 단어 찾기",
        description=(
            "`!일반 기차가` — **표준국어대사전** 뜻이 `기차가`로 시작하는 단어\n"
            "`!어인정 기차가` — **어인정** 뜻이 `기차가`로 시작하는 단어, 끝에 `<낱말집>` 표시\n\n"
            "`~` 로 위치를 정할 수 있습니다.\n"
            "`나는` · `나는~` — 나는으로 시작\n"
            "`~역` — 역으로 끝\n"
            "`~보라색~` — 보라색이 어디든 들어감\n"
            "`기차~역` — 기차로 시작하고 역으로 끝 (가운데 `~A~` 는 순서대로 포함)\n\n"
            "띄어쓰기·문장부호·한자·대소문자는 무시합니다. 예: `우비의 하나` = `우비(雨備)의 하나`\n"
            "뜻이 여러 개인 단어는 뜻 하나하나를 따로 봅니다. 결과는 가나다순이고, "
            "맞은 부분에 밑줄을 긋습니다."
        ),
        color=COLOR,
    )
    embed.set_footer(text="이 채널은 뜻 검색 전용입니다. 한 페이지 15개 · 이전·다음 버튼으로 넘겨 주세요.")
    return embed


def snippet(meaning, ranges):
    """The meaning with matched pieces underlined; a long one is cut down around the first match."""
    begin, end = 0, len(meaning)
    if len(meaning) > SNIPPET:
        begin = max(0, (ranges[0][0] if ranges else 0) - 30)
        end = min(len(meaning), begin + SNIPPET)
    out = ["…"] if begin else []
    pos = begin
    for a, b in ranges:
        x, y = max(a, pos), min(b, end)
        if y <= x:
            continue
        out.append(discord.utils.escape_markdown(meaning[pos:x]))
        out.append("__" + discord.utils.escape_markdown(meaning[x:y]) + "__")
        pos = y
    out.append(discord.utils.escape_markdown(meaning[pos:end]))
    if end < len(meaning):
        out.append("…")
    return "".join(out)


def book_tag(books):
    shown = [f"<{discord.utils.escape_markdown(title)}>" for title in books[:MAX_BOOKS]]
    if len(books) > MAX_BOOKS:
        shown.append(f"외 {len(books) - MAX_BOOKS}권")
    return " ".join(shown)


def result_line(word, books, meaning, pieces):
    """`**단어** 맞은 뜻 <낱말집>`: the first meaning that fits, then how many more fit."""
    segments = meaning.split(engine.SEP)
    marked = [(segment, engine.mark_ranges(segment, pieces)) for segment in segments]
    fitting = [(segment, ranges) for segment, ranges in marked if ranges is not None]
    segment, ranges = fitting[0] if fitting else (segments[0], [])
    line = f"**{discord.utils.escape_markdown(word)}** {snippet(segment, ranges)}"
    if len(fitting) > 1:
        line += f" (+{len(fitting) - 1})"
    if books:
        line += " " + book_tag(books)
    return line


@dataclass(frozen=True)
class SearchResult:
    mode: str
    query: str
    pieces: tuple
    hits: tuple
    words: int
    dictionary: object

    @property
    def page_count(self):
        return max(1, -(-len(self.hits) // PAGE_SIZE))

    def lines(self, page):
        rows = self.hits[page * PAGE_SIZE:(page + 1) * PAGE_SIZE]
        return [result_line(*self.dictionary.row(index), self.pieces) for index in rows]

    def embed(self, page=0):
        if not 0 <= page < self.page_count:
            raise ValueError(f"페이지는 1~{self.page_count:,} 사이로 입력해 주세요.")
        head = f"{discord.utils.escape_markdown(engine.describe(self.query))}\n"
        if self.hits:
            head += f"**{self.words:,}단어**"
            if len(self.hits) != self.words:
                head += f" · 뜻 {len(self.hits):,}개"
            head += " · 가나다순"
            body = "\n".join(self.lines(page))
        else:
            head += "**0단어**"
            body = "해당하는 뜻이 없습니다. 띄어쓰기는 상관없고, `~보라색~`처럼 앞뒤에 `~`를 붙이면 어디든 찾습니다."
        description = head + "\n\n" + body
        if len(description) > 4000:
            description = description[:3999] + "…"
        embed = discord.Embed(
            title=f"📖 {discord.utils.escape_markdown(self.query)} · {TITLES[self.mode]} 뜻 검색",
            description=description,
            color=COLOR,
        )
        footer = f"{page + 1}/{self.page_count}페이지"
        if self.mode == EOINJEONG:
            footer += " · < > 안은 낱말집"
        footer += " · (+n)은 더 맞는 뜻의 수"
        embed.set_footer(text=footer)
        return embed


def build_result(dictionary, mode, query, pieces):
    hits = dictionary.search(pieces)
    return SearchResult(mode, query, pieces, tuple(hits), dictionary.count_words(hits), dictionary)


class SearchView(discord.ui.View):
    def __init__(self, result, owner_id, channel_id, page=0):
        super().__init__(timeout=300)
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


async def handle_message(message):
    if message.channel.id != CHANNEL_ID or message.author.bot or message.guild is None:
        return False
    content = message.content.strip()
    if not content.startswith("!"):
        return False
    if content in HELP_COMMANDS:
        await message.channel.send(embed=help_embed())
        return True
    try:
        request = parse_request(content)
    except ValueError as error:
        await message.channel.send(str(error))
        return True
    if request is None:
        await message.channel.send("이 채널에서는 `!일반 <뜻>` · `!어인정 <뜻>` 을 사용할 수 있습니다. 자세한 사용법은 `!뜻`")
        return True
    mode, query, pieces = request
    dictionary = DICTIONARIES.get(mode)
    if dictionary is None:
        await message.channel.send(f"{TITLES[mode]} 뜻 자료를 불러오지 못했습니다. 운영자가 배포 로그를 확인해야 합니다.")
        return True
    result = await asyncio.to_thread(build_result, dictionary, mode, query, pieces)
    embed = result.embed(0)
    if result.page_count > 1:
        view = SearchView(result, message.author.id, message.channel.id)
        view.message = await message.channel.send(embed=embed, view=view)
    else:
        await message.channel.send(embed=embed)
    return True
