"""맞춤사전: send the 표준/복합 word list without the words that end in the given syllables.

The word list is read from disk for each request and filtered as one bytes string, so nothing
stays in memory between requests. Lists over TEXT_LIMIT (복합, 12.5MB) go out as a zip because
Discord takes 10MB per file on servers without boosts.
"""
import asyncio
import ctypes
from dataclasses import dataclass
import io
from pathlib import Path
import re
import unicodedata
import zipfile

import discord

from hunmin_engine import COMPLEX, STANDARD, WORD_FILES


CHANNEL_MODES = {1581661670592348280: STANDARD, 1581661958485315604: COMPLEX}
COMMAND = "!제거"
HELP_COMMANDS = {"!맞춤", "!맞춤사전", "!도움", "!도움말", "!help", "!명령어"}
DATA_DIR = Path(__file__).parent
MAX_ENDINGS = 30
MAX_ENDING_LENGTH = 10
TEXT_LIMIT = 9_500_000
EXAMPLES = 12
COLOR = 0xE6A23C
USAGE = ("빼고 싶은 끝 글자를 적어 주세요. 예: `!제거 값` · 여러 개는 띄어서 `!제거 값 릇 늄`\n"
         "두 글자 이상 끝도 됩니다. 예: `!제거 하다`")

_lock = None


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


def parse_request(content):
    """Endings to remove for `!제거 ...`, None for any other text. Raises ValueError with usage."""
    content = unicodedata.normalize("NFC", content.strip())
    if not content.startswith(COMMAND):
        return None
    tokens = [token for token in re.split(r"[\s,·/]+", content[len(COMMAND):]) if token]
    if not tokens:
        raise ValueError(USAGE)
    endings = []
    for token in tokens:
        if not re.fullmatch(f"[가-힣]{{1,{MAX_ENDING_LENGTH}}}", token):
            raise ValueError(f"`{discord.utils.escape_markdown(token)}`은(는) 쓸 수 없습니다. "
                             f"완성된 한글 {MAX_ENDING_LENGTH}글자 이내로 적어 주세요.\n" + USAGE)
        if token not in endings:
            endings.append(token)
    if len(endings) > MAX_ENDINGS:
        raise ValueError(f"끝 글자는 한 번에 {MAX_ENDINGS}개까지 뺄 수 있습니다.")
    return tuple(endings)


@dataclass(frozen=True)
class Removal:
    mode: str
    endings: tuple
    total: int
    removed: int
    counts: tuple
    examples: tuple
    filename: str
    payload: bytes
    zipped: bool

    @property
    def kept(self):
        return self.total - self.removed


def file_stem(mode, endings):
    shown = endings if len(endings) <= 5 else endings[:5] + (f"외{len(endings) - 5}",)
    return f"{mode}_{''.join(shown)}_제거"


def build_removal(mode, endings, data_dir=None):
    """Filter the word list (one word per line, 가나다순) and pack it for Discord."""
    data = (Path(data_dir or DATA_DIR) / WORD_FILES[mode]).read_bytes().replace(b"\r", b"")
    if data and not data.endswith(b"\n"):
        data += b"\n"
    total = data.count(b"\n")
    alternatives = b"|".join(re.escape(ending.encode()) for ending in sorted(endings, key=len, reverse=True))
    pattern = re.compile(rb"^[^\n]*(?:" + alternatives + rb")\n", re.M)
    removed = pattern.findall(data)
    kept = pattern.sub(b"", data) if removed else data
    del data
    words = [line[:-1].decode() for line in removed]
    counts = tuple((ending, sum(word.endswith(ending) for word in words)) for ending in endings)
    stem = file_stem(mode, endings)
    zipped = len(kept) > TEXT_LIMIT
    if zipped:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            archive.writestr(stem + ".txt", kept)
        payload, filename = buffer.getvalue(), stem + ".zip"
    else:
        payload, filename = kept, stem + ".txt"
    return Removal(mode, tuple(endings), total, len(words), counts, tuple(words[:EXAMPLES]),
                   filename, payload, zipped)


def size_text(size):
    return f"{size / 1_000_000:.1f}MB" if size >= 100_000 else f"{max(1, round(size / 1000))}KB"


def result_embed(result):
    esc = discord.utils.escape_markdown
    lines = [f"전체 **{result.total:,}**개 → **{result.removed:,}**개 제거 → 남은 단어 **{result.kept:,}**개"]
    if len(result.endings) > 1:
        lines.append(" · ".join(f"{esc(ending)} {count:,}" for ending, count in result.counts))
    if result.examples:
        more = " …" if result.removed > len(result.examples) else ""
        lines.append("제거된 예: " + ", ".join(esc(word) for word in result.examples) + more)
    form = "zip 압축 (디스코드 10MB 제한)" if result.zipped else "txt"
    lines.append(f"📎 `{result.filename}` · {size_text(len(result.payload))} · {form}")
    embed = discord.Embed(
        title=f"🗂️ {result.mode}사전 맞춤사전 · 끝 글자 제거: {'·'.join(result.endings)}",
        description="\n".join(lines),
        color=COLOR,
    )
    embed.set_footer(text="한 줄에 한 단어 · 가나다순")
    return embed


def no_removal_text(mode, endings):
    text = f"{mode}사전에 {'·'.join(endings)}(으)로 끝나는 단어가 없어 파일을 보내지 않았습니다."
    if any(len(ending) > 1 for ending in endings):
        text += "\n글자를 하나씩 빼려면 띄어 써 주세요. 예: `!제거 값 릇 늄`"
    return text


def help_embed(mode):
    embed = discord.Embed(
        title=f"🗂️ {mode}사전 맞춤사전",
        description=(
            f"`!제거 값` — {mode}사전에서 **값으로 끝나는 단어를 뺀** 단어 목록을 파일로 보내 드립니다.\n"
            "`!제거 값 릇 늄` — 띄어 쓰면 여러 끝 글자를 한 번에 뺍니다.\n"
            "`!제거 하다` — 두 글자 이상 끝도 됩니다.\n\n"
            "파일은 한 줄에 한 단어, 가나다순입니다. 10MB가 넘는 목록(복합)은 zip으로 압축해 보냅니다.\n"
            "메시지에 전체·제거·남은 단어 수와 제거된 예를 함께 적습니다."
        ),
        color=COLOR,
    )
    embed.set_footer(text=f"이 채널은 {mode}사전 맞춤사전 전용입니다.")
    return embed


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
        endings = parse_request(content)
    except ValueError as error:
        await message.channel.send(str(error))
        return True
    if endings is None:
        await message.channel.send("이 채널에서는 `!제거 <끝 글자>` 를 사용할 수 있습니다. 예: `!제거 값` · 사용법은 `!맞춤`")
        return True
    async with generation_lock():
        try:
            result = await asyncio.to_thread(build_removal, mode, endings)
        except OSError as error:
            print(f"[경고] 맞춤사전 {mode} 단어 파일 읽기 실패: {error}")
            await message.channel.send(f"{mode}사전 단어 파일을 읽지 못했습니다. 운영자가 배포 로그를 확인해야 합니다.")
            return True
        try:
            if result.removed == 0:
                await message.channel.send(no_removal_text(mode, endings))
                return True
            file = discord.File(io.BytesIO(result.payload), filename=result.filename)
            try:
                await message.channel.send(embed=result_embed(result), file=file)
            except discord.HTTPException as error:
                print(f"[경고] 맞춤사전 파일 전송 실패: {error}")
                await message.channel.send("파일을 보내지 못했습니다. 잠시 뒤 다시 시도해 주세요.")
        finally:
            del result
            release_memory()
    return True
