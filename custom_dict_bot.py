"""맞춤사전 판: pick 품사, 낱말집 to add and syllables to ban, then get the word list as a file.

`!맞춤` opens a panel for the person who typed it: one on/off button per 품사 (word_pos), ✏️ 음절 밴
(a box for the endings to drop), 📚 낱말집 (the panel turns into a 낱말집 list to pick from) and
📥 추출. The file holds the dictionary words of the chosen 품사 plus every word of the chosen
낱말집, minus the words that end in a banned syllable. The word list, the 품사 file and the 낱말집
file are read from disk for each 추출, so nothing big stays in memory between requests. Lists over
TEXT_LIMIT go out as a zip because Discord takes 10MB per file on servers without boosts.
"""
import asyncio
import ctypes
from dataclasses import dataclass
import io
import itertools
from pathlib import Path
import re
import unicodedata
import zipfile

import discord

from book_picker import BookPicker
import eoin_books
from hunmin_engine import COMPLEX, STANDARD, WORD_FILES
import word_pos
from word_pos import CATEGORIES, OTHER


CHANNEL_MODES = {1581661670592348280: STANDARD, 1581661958485315604: COMPLEX}
POS_FILES = {STANDARD: "pos_data/standard_pos.bin", COMPLEX: "pos_data/complex_pos.bin"}
PANEL_COMMANDS = {"!맞춤", "!맞춤사전", "!추출", "!판", "!밴", "!음절밴"}
REMOVE_COMMAND = "!제거"
HELP_COMMANDS = {"!도움", "!도움말", "!help", "!명령어"}
DATA_DIR = Path(__file__).parent
MAX_ENDINGS = 30
MAX_ENDING_LENGTH = 10
TEXT_LIMIT = 9_500_000
EXAMPLES = 12
PANEL_TIMEOUT = 900
CONTROL_ROW = (len(CATEGORIES) - 1) // 5 + 1  # 품사 buttons fill rows of five; the controls go under them
COLOR = 0xE6A23C
ENDING_EXAMPLE = "예: 값 릇 늄 · 두 글자 이상 끝도 됩니다 (하다)"
FILE_NAME_CHARS = re.compile(r"[^0-9A-Za-z가-힣]+")

_lock = None
_summaries = {}
_catalogs = {}
_open_panels = {}
_last_books = {}  # (channel, user) -> the 낱말집 chosen last time, so a new panel starts from them


def generation_lock():
    """One list at a time, so a burst of requests never holds several copies of 복합 at once."""
    global _lock
    if _lock is None:
        _lock = asyncio.Lock()
    return _lock


def release_memory():
    try:  # A request handles ~30MB of short-lived bytes; give it back to the system on Linux.
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):
        pass


def parse_endings(text):
    """Endings from free text (spaces, commas, ·, / between). Raises ValueError with the reason."""
    tokens = [token for token in re.split(r"[\s,·/]+", unicodedata.normalize("NFC", text)) if token]
    endings = []
    for token in tokens:
        if not re.fullmatch(f"[가-힣]{{1,{MAX_ENDING_LENGTH}}}", token):
            raise ValueError(f"`{discord.utils.escape_markdown(token)}`은(는) 쓸 수 없습니다. "
                             f"완성된 한글 {MAX_ENDING_LENGTH}글자 이내로 적어 주세요. {ENDING_EXAMPLE}")
        if token not in endings:
            endings.append(token)
    if len(endings) > MAX_ENDINGS:
        raise ValueError(f"음절 밴은 한 번에 {MAX_ENDINGS}개까지 적을 수 있습니다.")
    return tuple(endings)


def parse_command(content):
    """('panel', endings) for a command that opens the panel, ('help', ()) or None.

    Text after the command is the syllables to ban (`!맞춤 값 릇`, `!밴 값`, `!제거 값`, `!제거값`).
    """
    content = unicodedata.normalize("NFC", content.strip())
    if content in HELP_COMMANDS:
        return "help", ()
    head, _, rest = content.partition(" ")
    if head in PANEL_COMMANDS:
        return "panel", parse_endings(rest)
    if content.startswith(REMOVE_COMMAND):
        return "panel", parse_endings(content[len(REMOVE_COMMAND):])
    return None


# ---------------------------------------------------------------- data

@dataclass(frozen=True)
class Summary:
    """Word counts for the panel. `masks` is None when the 품사 file is missing or out of date."""
    total: int
    masks: tuple = None
    id_counts: tuple = ()

    @property
    def has_pos(self):
        return self.masks is not None

    def count(self, selected):
        if not self.has_pos:
            return self.total if set(selected) >= set(CATEGORIES) else 0
        bits, other = word_pos.selection_bits(selected), OTHER in selected
        return sum(count for mask, count in zip(self.masks, self.id_counts) if word_pos.allows(mask, bits, other))

    def category_count(self, category):
        return self.count((category,)) if self.has_pos else None


def read_words(mode, folder):
    return word_pos.normalize_words((folder / WORD_FILES[mode]).read_bytes())


def read_pos(mode, folder, data):
    """The 품사 file for `data`, or None (with a log line) when it is missing or does not match."""
    path = folder / POS_FILES[mode]
    try:
        pos = word_pos.load(path)
    except (OSError, ValueError) as error:
        print(f"[경고] 맞춤사전 {mode} 품사 파일을 읽지 못함: {error}")
        return None
    if not pos.matches(data):
        print(f"[경고] 맞춤사전 {mode} 품사 파일이 단어 목록과 맞지 않음 ({path}); scripts/build_word_pos.py로 다시 만들어야 함")
        return None
    return pos


def summarize(mode, data_dir=None):
    folder = Path(data_dir or DATA_DIR)
    data = read_words(mode, folder)
    pos = read_pos(mode, folder, data)
    if pos is None:
        return Summary(data.count(b"\n"))
    return Summary(pos.words, pos.masks, pos.id_counts())


async def panel_summary(mode):
    """Counts are computed once per process; the 품사 file and word list only change on deploy."""
    if mode not in _summaries:
        async with generation_lock():
            if mode not in _summaries:
                _summaries[mode] = await asyncio.to_thread(summarize, mode)
                release_memory()
    return _summaries[mode]


async def book_catalog():
    """낱말집 names and sizes, read once per process; None (logged) when the file cannot be read."""
    if "books" not in _catalogs:
        async with generation_lock():
            if "books" not in _catalogs:
                try:
                    _catalogs["books"] = await asyncio.to_thread(eoin_books.load_catalog, eoin_books.book_path(DATA_DIR))
                except (OSError, ValueError, UnicodeError, EOFError) as error:
                    print(f"[경고] 맞춤사전 낱말집 자료를 읽지 못함: {error}")
                    _catalogs["books"] = None
                release_memory()
    return _catalogs["books"]


@dataclass(frozen=True)
class Extract:
    mode: str
    selected: tuple
    endings: tuple
    total: int
    picked: int
    removed: int
    counts: tuple
    examples: tuple
    filename: str
    payload: bytes
    zipped: bool
    books: tuple = ()  # names of the chosen 낱말집
    book_words: int = 0  # different words in those 낱말집
    added: int = 0  # 낱말집 words that were not already among the picked dictionary words

    @property
    def kept(self):
        return self.picked + self.added - self.removed

    @property
    def every_part(self):
        return set(self.selected) >= set(CATEGORIES)


def selection_text(selected):
    selected = [category for category in CATEGORIES if category in selected]
    left = [category for category in CATEGORIES if category not in selected]
    if not selected:
        return "없음"
    if not left:
        return "전체"
    if len(selected) <= len(left):
        return "·".join(selected)
    return "·".join(left) + " 빼고"


def book_names_text(names, limit=3):
    more = f" 외 {len(names) - limit}권" if len(names) > limit else ""
    return " · ".join(names[:limit]) + more


def file_stem(mode, selected, endings, books=()):
    parts = [mode]
    if not selected:
        parts.append("낱말집만")
    elif set(selected) < set(CATEGORIES):
        parts.append(selection_text(selected).replace("·", "").replace(" ", ""))
    if books:
        name = FILE_NAME_CHARS.sub("", books[0])[:20] if len(books) == 1 else ""
        name = name or f"낱말집{len(books)}권"
        parts.append(name if not selected else name + "더함")
    if endings:
        shown = endings if len(endings) <= 5 else endings[:5] + (f"외{len(endings) - 5}",)
        parts.append("".join(shown) + "제거")
    if len(parts) == 1:
        parts.append("전체")
    return "_".join(parts)


def build_extract(mode, selected, endings, data_dir=None, books=()):
    """Dictionary words of the selected 품사 plus the words of the chosen 낱말집 (book numbers),
    without the words that end in any of `endings`; 가나다순, one per line."""
    folder = Path(data_dir or DATA_DIR)
    selected = tuple(category for category in CATEGORIES if category in selected)
    books = tuple(sorted(set(books)))
    data = read_words(mode, folder)
    total = data.count(b"\n")
    every = set(selected) >= set(CATEGORIES)
    if every:
        flags = itertools.repeat(1)
    elif not selected:
        flags = itertools.repeat(0)
    else:
        pos = read_pos(mode, folder, data)
        if pos is None:
            raise LookupError("품사 정보 없음")
        flags = pos.flags(selected)
    names, extra = (), []
    if books:
        all_names, words = eoin_books.words_of(books, eoin_books.book_path(folder))
        names = tuple(all_names[number] for number in books if 0 <= number < len(all_names))
        extra = [word + b"\n" for word in words]  # sorted like the word file (UTF-8 bytes)
        del words
    book_words = len(extra)
    ends = tuple(ending.encode() + b"\n" for ending in endings)
    counts = dict.fromkeys(endings, 0)
    examples = []
    picked = removed = added = 0
    if every and not ends and not extra:
        kept, picked = data, total
    else:
        out = io.BytesIO()

        def put(line):
            nonlocal removed
            if ends and line.endswith(ends):
                removed += 1
                word = line[:-1].decode()
                for ending in endings:
                    if word.endswith(ending):
                        counts[ending] += 1
                if len(examples) < EXAMPLES:
                    examples.append(word)
                return
            out.write(line)

        position, size = 0, len(extra)
        for line, keep in zip(io.BytesIO(data), flags):
            while position < size and extra[position] < line:  # 낱말집 words the dictionary lacks
                added += 1
                put(extra[position])
                position += 1
            in_book = position < size and extra[position] == line
            if in_book:
                position += 1
            if keep:
                picked += 1
            elif in_book:
                added += 1
            else:
                continue
            put(line)
        for line in extra[position:]:
            added += 1
            put(line)
        kept = out.getvalue()
        del out
    del data, extra
    stem = file_stem(mode, selected, endings, names)
    zipped = len(kept) > TEXT_LIMIT
    if zipped:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            archive.writestr(stem + ".txt", kept)
        payload, filename = buffer.getvalue(), stem + ".zip"
    else:
        payload, filename = kept, stem + ".txt"
    return Extract(mode, selected, tuple(endings), total, picked, removed, tuple(counts.items()),
                   tuple(examples), filename, payload, zipped, names, book_words, added)


# ---------------------------------------------------------------- messages

def size_text(size):
    return f"{size / 1_000_000:.1f}MB" if size >= 100_000 else f"{max(1, round(size / 1000))}KB"


def endings_text(endings):
    return " · ".join(discord.utils.escape_markdown(ending) for ending in endings) if endings else "없음"


def result_embed(result):
    esc = discord.utils.escape_markdown
    steps = [f"전체 **{result.total:,}**개"]
    if not result.every_part:
        steps.append(f"품사 고르기 **{result.picked:,}**개")
    if result.books:
        steps.append(f"낱말집 더함 **+{result.added:,}**개")
    if result.endings:
        steps.append(f"음절 밴 제거 **{result.removed:,}**개")
    lines = [f"품사: **{selection_text(result.selected)}** · 음절 밴: **{endings_text(result.endings)}**"]
    if result.books:
        lines.append(f"낱말집: **{esc(book_names_text(result.books))}** ({len(result.books)}권 · "
                     f"단어 {result.book_words:,}개, 고른 사전 단어와 겹치지 않는 {result.added:,}개를 더함)")
    lines.append(" → ".join(steps) + f" → 남은 단어 **{result.kept:,}**개")
    if len(result.endings) > 1:
        lines.append(" · ".join(f"{esc(ending)} {count:,}" for ending, count in result.counts))
    if result.examples:
        more = " …" if result.removed > len(result.examples) else ""
        lines.append("제거된 예: " + ", ".join(esc(word) for word in result.examples) + more)
    elif result.endings:
        lines.append(f"고른 단어에는 {'·'.join(result.endings)}(으)로 끝나는 단어가 없었습니다.")
    form = "zip 압축 (디스코드 10MB 제한)" if result.zipped else "txt"
    lines.append(f"📎 `{result.filename}` · {size_text(len(result.payload))} · {form}")
    embed = discord.Embed(title=f"🗂️ {result.mode}사전 맞춤사전 추출", description="\n".join(lines), color=COLOR)
    embed.set_footer(text="한 줄에 한 단어 · 가나다순")
    return embed


def help_embed(mode):
    embed = discord.Embed(
        title=f"🗂️ {mode}사전 맞춤사전",
        description=(
            "`!맞춤` — 맞춤사전 판을 엽니다. 판은 연 사람만 누를 수 있습니다.\n"
            "• **품사 버튼**: 초록은 켜짐, 회색은 꺼짐. 켜진 품사의 단어만 파일에 들어갑니다.\n"
            "• **✏️ 음절 밴**: 뺄 음절을 적습니다. 그 음절로 끝나는 단어가 빠집니다. 예: `값 릇 늄`, `하다`\n"
            "• **📚 낱말집**: 판이 낱말집 목록으로 바뀝니다. 고른 낱말집의 단어를 사전 단어에 더합니다. "
            "◀ ▶로 목록을 넘기거나 🔍 낱말집 찾기로 이름을 찾아 고르고, ✅ 품사 판으로 돌아옵니다.\n"
            "• **📥 추출**: 고른 대로 단어 목록 파일을 보냅니다.\n"
            "`!밴 값 릇` (`!제거 값 릇`도 같음) — 음절 밴을 미리 적은 판을 엽니다.\n\n"
            "품사는 사전 단어에만 적용합니다. 고른 낱말집의 단어는 품사와 상관없이 다 들어가고, "
            "음절 밴은 사전 단어와 낱말집 단어 모두에 적용합니다. 고른 낱말집은 다음에 판을 열 때도 이어집니다.\n"
            "품사가 여러 개인 단어는 켜진 품사가 하나라도 있으면 들어갑니다. "
            "**기타**는 품사 자료에 없는 단어(끄투가 따로 넣은 단어 등)입니다.\n"
            "파일은 한 줄에 한 단어, 가나다순입니다. 10MB가 넘으면 zip으로 압축해 보냅니다."
        ),
        color=COLOR,
    )
    embed.set_footer(text=f"이 채널은 {mode}사전 맞춤사전 전용입니다.")
    return embed


# ---------------------------------------------------------------- panel

class EndingsModal(discord.ui.Modal):
    def __init__(self, panel):
        super().__init__(title="음절 밴")
        self.panel = panel
        self.text = discord.ui.TextInput(
            label="밴할 음절 (띄어서 여러 개, 비우면 없음)", placeholder="예: 값 릇 늄",
            default=" ".join(panel.endings), required=False, max_length=400)
        self.add_item(self.text)

    async def on_submit(self, interaction):
        try:
            endings = parse_endings(self.text.value)
        except ValueError as error:
            await interaction.response.send_message(str(error), ephemeral=True)
            return
        self.panel.endings = endings
        await self.panel.redraw(interaction)


class PanelView(discord.ui.View):
    def __init__(self, mode, summary, owner_id, channel_id, endings=(), catalog=None, books=()):
        super().__init__(timeout=PANEL_TIMEOUT)
        self.mode, self.summary = mode, summary
        self.owner_id, self.channel_id = owner_id, channel_id
        self.endings = tuple(endings)
        self.selected = set(CATEGORIES)
        self.busy, self.closed, self.message = False, False, None
        self.book_mode = False
        self.picker = BookPicker(catalog, books, self.redraw) if catalog is not None else None
        self.toggles = {}
        self.pos_items, self.book_items = [], []
        for position, category in enumerate(CATEGORIES):
            count = summary.category_count(category)
            label = category if count is None else f"{category} {count:,}"
            button = discord.ui.Button(label=label, row=position // 5, disabled=not summary.has_pos)
            button.callback = self.toggle_callback(category)
            self.toggles[category] = button
            self.pos_items.append(button)
        for label, style, callback in (
            ("전체 켜기", discord.ButtonStyle.secondary, self.all_on),
            ("전체 끄기", discord.ButtonStyle.secondary, self.all_off),
            ("✏️ 음절 밴", discord.ButtonStyle.primary, self.edit_endings),
            ("📚 낱말집", discord.ButtonStyle.primary, self.show_books),
            ("📥 추출", discord.ButtonStyle.danger, self.extract),
        ):
            button = discord.ui.Button(label=label, style=style, row=CONTROL_ROW,
                                       disabled=(not summary.has_pos and label.startswith("전체"))
                                       or (self.picker is None and label == "📚 낱말집"))
            button.callback = callback
            self.pos_items.append(button)
        if self.picker is not None:
            self.book_items.extend(self.picker.items(row=0))
            for label, style, callback in (
                ("✅ 품사 판으로", discord.ButtonStyle.success, self.show_parts),
                ("✏️ 음절 밴", discord.ButtonStyle.primary, self.edit_endings),
                ("📥 추출", discord.ButtonStyle.danger, self.extract),
            ):
                button = discord.ui.Button(label=label, style=style, row=2)
                button.callback = callback
                self.book_items.append(button)
        self.layout()
        self.paint()

    @property
    def books(self):
        return set(self.picker.selected) if self.picker is not None else set()

    def layout(self):
        self.clear_items()
        for item in self.book_items if self.book_mode else self.pos_items:
            self.add_item(item)

    def paint(self):
        for category, button in self.toggles.items():
            on = category in self.selected
            button.style = discord.ButtonStyle.success if on else discord.ButtonStyle.secondary
        if self.picker is not None:
            self.picker.paint()
            _last_books[(self.channel_id, self.owner_id)] = self.books

    def embed(self):
        lines = []
        if self.summary.has_pos:
            lines.append(f"품사: **{selection_text(self.selected)}** · "
                         f"사전 단어 **{self.summary.count(self.selected):,}**개 / 전체 {self.summary.total:,}개")
        else:
            lines.append(f"품사 정보를 불러오지 못해 품사 버튼을 쓸 수 없습니다. 전체 {self.summary.total:,}개에서 고릅니다.")
        if self.picker is not None:
            lines.append(f"낱말집: **{self.picker.summary()}**")
        else:
            lines.append("낱말집: 자료를 불러오지 못해 고를 수 없습니다.")
        lines.append(f"음절 밴: **{endings_text(self.endings)}**")
        lines.append("")
        if self.book_mode:
            lines.append("아래 목록에서 더할 낱말집을 고르세요. 여러 권 골라도 됩니다. "
                         "◀ ▶로 목록을 넘기고, 🔍 낱말집 찾기로 이름을 찾습니다. 다 고르면 ✅ 품사 판으로.")
            lines.append("낱말집 단어는 품사와 상관없이 다 들어가고, 음절 밴은 함께 적용됩니다. "
                         "단어 수는 낱말집마다 센 것을 더한 값입니다(겹치는 단어 포함).")
            if self.picker.notice:
                lines.append(self.picker.notice)
        else:
            lines.append("품사 버튼: 초록 = 켜짐, 회색 = 꺼짐. 품사가 여러 개인 단어는 켜진 품사가 하나라도 있으면 들어갑니다. "
                         "기타 = 품사 자료에 없는 단어 (끄투에 새로 들어온 단어 등).")
            lines.append("✏️ 음절 밴: 그 음절로 끝나는 단어를 뺍니다 · 📚 낱말집: 낱말집 단어를 더합니다 · "
                         "📥 추출: 고른 대로 파일을 보내 드립니다.")
        embed = discord.Embed(title=f"🗂️ {self.mode}사전 맞춤사전", description="\n".join(lines), color=COLOR)
        if self.closed:
            embed.set_footer(text="닫힌 판입니다. 새로 열려면 !맞춤")
        else:
            embed.set_footer(text=f"판을 연 사람만 누를 수 있습니다 · {PANEL_TIMEOUT // 60}분 동안 안 누르면 닫힙니다")
        return embed

    async def interaction_check(self, interaction):
        if interaction.channel_id != self.channel_id or interaction.user.id != self.owner_id:
            await interaction.response.send_message("판을 연 사람만 누를 수 있습니다. `!맞춤`으로 내 판을 열어 주세요.",
                                                    ephemeral=True)
            return False
        return True

    async def redraw(self, interaction):
        self.paint()
        await interaction.response.edit_message(embed=self.embed(), view=self)

    def toggle_callback(self, category):
        async def callback(interaction):
            self.selected ^= {category}
            await self.redraw(interaction)
        return callback

    async def all_on(self, interaction):
        self.selected = set(CATEGORIES)
        await self.redraw(interaction)

    async def all_off(self, interaction):
        self.selected = set()
        await self.redraw(interaction)

    async def edit_endings(self, interaction):
        await interaction.response.send_modal(EndingsModal(self))

    async def show_books(self, interaction):
        if self.picker is None:
            await interaction.response.send_message("낱말집 자료를 불러오지 못했습니다.", ephemeral=True)
            return
        self.book_mode = True
        self.layout()
        await self.redraw(interaction)

    async def show_parts(self, interaction):
        self.book_mode = False
        self.layout()
        await self.redraw(interaction)

    async def extract(self, interaction):
        books = self.books
        if not self.selected and not books:
            await interaction.response.send_message("품사를 하나 이상 켜거나 낱말집을 골라 주세요.", ephemeral=True)
            return
        if self.busy:
            await interaction.response.send_message("파일을 만드는 중입니다. 잠시만 기다려 주세요.", ephemeral=True)
            return
        self.busy = True
        result = None
        try:
            await interaction.response.defer(thinking=True)
            async with generation_lock():
                try:
                    result = await asyncio.to_thread(build_extract, self.mode, tuple(self.selected), self.endings,
                                                     None, tuple(books))
                except (OSError, LookupError, ValueError, EOFError) as error:
                    print(f"[경고] 맞춤사전 {self.mode} 추출 실패: {error}")
                    await interaction.followup.send(f"{self.mode}사전 단어 파일을 읽지 못했습니다. 운영자가 배포 로그를 확인해야 합니다.")
                    return
            if result.kept == 0:
                await interaction.followup.send("고른 조건에 맞는 단어가 하나도 없어 파일을 보내지 않았습니다. 품사·낱말집·음절 밴을 바꿔 주세요.")
                return
            file = discord.File(io.BytesIO(result.payload), filename=result.filename)
            try:
                await interaction.followup.send(embed=result_embed(result), file=file)
            except discord.HTTPException as error:
                print(f"[경고] 맞춤사전 파일 전송 실패: {error}")
                await interaction.followup.send("파일을 보내지 못했습니다. 잠시 뒤 다시 시도해 주세요.")
        finally:
            self.busy = False
            del result
            release_memory()

    async def close(self):
        """Grey out the panel; used on timeout and when its owner opens a new one."""
        if self.closed:
            return
        self.closed = True
        self.stop()
        if _open_panels.get((self.channel_id, self.owner_id)) is self:
            del _open_panels[(self.channel_id, self.owner_id)]
        for item in self.children:
            item.disabled = True
        if self.message:
            try:
                await self.message.edit(embed=self.embed(), view=self)
            except discord.HTTPException:
                pass

    async def on_timeout(self):
        await self.close()


async def open_panel(message, mode, endings):
    summary = await panel_summary(mode)
    catalog = await book_catalog()
    key = (message.channel.id, message.author.id)
    previous = _open_panels.pop(key, None)
    if previous is not None:
        await previous.close()
    view = PanelView(mode, summary, message.author.id, message.channel.id, endings, catalog, _last_books.get(key, ()))
    view.message = await message.channel.send(embed=view.embed(), view=view)
    _open_panels[key] = view


async def handle_message(message):
    mode = CHANNEL_MODES.get(message.channel.id)
    if mode is None or message.author.bot or message.guild is None:
        return False
    content = message.content.strip()
    if not content.startswith("!"):
        return False
    try:
        command = parse_command(content)
    except ValueError as error:
        await message.channel.send(str(error))
        return True
    if command is None:
        await message.channel.send("이 채널에서는 `!맞춤` 으로 맞춤사전 판을 열 수 있습니다. 사용법은 `!도움`")
        return True
    kind, endings = command
    if kind == "help":
        await message.channel.send(embed=help_embed(mode))
        return True
    try:
        await open_panel(message, mode, endings)
    except OSError as error:
        print(f"[경고] 맞춤사전 {mode} 단어 파일 읽기 실패: {error}")
        await message.channel.send(f"{mode}사전 단어 파일을 읽지 못했습니다. 운영자가 배포 로그를 확인해야 합니다.")
    return True
