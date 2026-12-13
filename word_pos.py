"""품사 정보: which parts of speech each word of a game word list has.

A `pos_data/*.bin` file holds one byte per word, in the same order as the word file. The byte is
an index into `masks`, and each mask is a bit set over PARTS. Mask 0 means the word is in none of
the 품사 lists (OTHER). The header records the word count and the CRC32 of the word file, so a
changed word list is detected instead of giving words the wrong 품사.

The first eight parts come from the 이끼엔진 per-품사 exports. 어근 to 품사없음 come from the 끄투
낱말 사전 (scripts/kkutu_pos_lists.py); 끄투 splits what 이끼엔진 calls 무품사 into these. Build
with scripts/build_word_pos.py.
"""
from dataclasses import dataclass
import json
from pathlib import Path
import re
import zlib


PARTS = ("명사", "의존명사", "대명사", "수사", "부사", "관형사", "감탄사", "구",
         "어근", "약어", "어미", "접사", "조사", "품사없음")
OTHER = "기타"
CATEGORIES = PARTS + (OTHER,)
FORMAT = "word-pos/2"
_NOT_HANGUL = re.compile(r"[^가-힣]")


def normalize_words(data):
    """Word file bytes as both the builder and the bot read them: no CR, ending in a newline."""
    data = data.replace(b"\r", b"")
    if data and not data.endswith(b"\n"):
        data += b"\n"
    return data


def selection_bits(selected):
    return sum(1 << PARTS.index(category) for category in selected if category in PARTS)


def allows(mask, bits, other):
    """A word goes in when any of its 품사 is on; a word with no 품사 goes in when 기타 is on."""
    return bool(mask & bits) if mask else other


@dataclass(frozen=True)
class WordPos:
    words: int
    crc32: int
    masks: tuple
    ids: bytes

    def matches(self, data):
        return self.words == data.count(b"\n") and self.crc32 == zlib.crc32(data)

    def id_counts(self):
        return tuple(self.ids.count(index) for index in range(len(self.masks)))

    def flags(self, selected):
        """One byte per word: 1 when the word's 품사 is selected, else 0."""
        bits, other = selection_bits(selected), OTHER in selected
        table = bytes(allows(mask, bits, other) for mask in self.masks).ljust(256, b"\0")
        return self.ids.translate(table)


def encode(data, masks):
    """File bytes for word file `data` (normalized) with one mask per line."""
    words = data.count(b"\n")
    if len(masks) != words:
        raise ValueError(f"{len(masks)} masks for {words} words")
    combos = sorted(set(masks))
    if len(combos) > 256:
        raise ValueError(f"{len(combos)} 품사 combinations do not fit in one byte")
    index = {mask: position for position, mask in enumerate(combos)}
    header = {"format": FORMAT, "parts": list(PARTS), "words": len(masks),
              "crc32": zlib.crc32(data), "masks": combos}
    return (json.dumps(header, ensure_ascii=False).encode() + b"\n"
            + zlib.compress(bytes(index[mask] for mask in masks), 9))


def decode(blob):
    head, _, body = blob.partition(b"\n")
    header = json.loads(head)
    if header.get("format") != FORMAT or tuple(header.get("parts", ())) != PARTS:
        raise ValueError("unknown 품사 file format")
    ids = zlib.decompress(body)
    masks = tuple(header["masks"])
    if len(ids) != header["words"] or (ids and max(ids) >= len(masks)):
        raise ValueError("품사 file is damaged")
    return WordPos(header["words"], header["crc32"], masks, ids)


def load(path):
    return decode(Path(path).read_bytes())


def build_masks(data, sources):
    """One mask per word of `data` from {part: iterable of words}.

    A listed word that is not in the game list is tried again without non-Hangul characters,
    because 이끼엔진 keeps middle dots (백해·발트해운하) that the game list drops.
    """
    words = data.decode().split("\n")[:-1]
    index = {word: position for position, word in enumerate(words)}
    masks = [0] * len(words)
    for part, listed in sources.items():
        bit = 1 << PARTS.index(part)
        for word in listed:
            word = word.strip()
            position = index.get(word)
            if position is None:
                position = index.get(_NOT_HANGUL.sub("", word))
            if position is not None:
                masks[position] |= bit
    return masks
