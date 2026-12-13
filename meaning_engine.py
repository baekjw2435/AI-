"""Find words by their meaning, for crossword-style clues such as `기차가`, `~역` or `~보라색~`.

A pattern is split on `~`:
  `기차가` or `기차가~` -> the meaning starts with 기차가
  `~역`                -> the meaning ends with 역
  `~보라색~`           -> 보라색 is somewhere in the meaning
  `기차~역`            -> starts with 기차 and ends with 역 (pieces in the middle keep their order)
Spaces, punctuation, 한자 and letter case are ignored on both sides, and every meaning of a word
(the parts joined by " / ") is checked on its own.

The data stays in two UTF-8 byte strings per dictionary: the original rows, and the squashed
meanings wrapped as \x01meaning\x02 with one row per line. A compiled bytes pattern scans the
squashed text, so a search never builds a Python object per row.
"""
from array import array
from bisect import bisect_right
import gzip
import json
from pathlib import Path
import re
import unicodedata
import zlib


DATA_DIR = Path(__file__).parent / "meaning_data"
STANDARD = "표준"
EOINJEONG = "어인정"
DATA_FILES = {STANDARD: "standard.tsv.gz", EOINJEONG: "eoinjeong.tsv.gz"}

SEP = " / "
_HAN = "⺀-⿟々〇〡-〩〸-〻㐀-䶿一-鿿豈-﫿\U00020000-\U000323af"
_HAN_CHAR = re.compile(f"[{_HAN}]")
_DROP_QUERY = re.compile(rf"[\W_]+|[{_HAN}]+")
_DROP_BLOB = re.compile(rf"(?:[^\w\x01\x02\n]|_|[{_HAN}])+")
_TILDES = str.maketrans({"～": "~", "〜": "~", "∼": "~"})
_GAP = rb"[^\x01\x02]*?"


def squash(text):
    """Letters and digits only, without 한자, in lower case."""
    return _DROP_QUERY.sub("", text).lower()


def kept(ch):
    return ch.isalnum() and not _HAN_CHAR.match(ch)


def parse_pattern(text):
    """Squashed pieces of a pattern, or None when nothing searchable is left.

    The first piece must start a meaning, the last must end it, and pieces in between are found in
    order. A pattern without `~` only fixes the start.
    """
    raw = unicodedata.normalize("NFC", text).translate(_TILDES)
    pieces = [squash(piece) for piece in raw.split("~")]
    if not "".join(pieces):
        return None
    if len(pieces) == 1:
        pieces.append("")
    return tuple(pieces)


def describe(text):
    """Human-readable form of a pattern, e.g. "시작: 기차 · 끝: 역"."""
    raw = unicodedata.normalize("NFC", text).translate(_TILDES)
    pieces = [piece.strip() for piece in raw.split("~")]
    if len(pieces) == 1:
        pieces.append("")
    out = []
    if squash(pieces[0]):
        out.append(f"시작: {pieces[0]}")
    for piece in pieces[1:-1]:
        if squash(piece):
            out.append(f"포함: {piece}")
    if squash(pieces[-1]):
        out.append(f"끝: {pieces[-1]}")
    return " · ".join(out)


def match_spans(norm, parts):
    """[start, end) spans of the pieces in one squashed meaning, or None when it does not fit."""
    first, last = parts[0], parts[-1]
    if not norm.startswith(first):
        return None
    spans = [(0, len(first))] if first else []
    pos = len(first)
    for piece in parts[1:-1]:
        if not piece:
            continue
        at = norm.find(piece, pos)
        if at < 0:
            return None
        spans.append((at, at + len(piece)))
        pos = at + len(piece)
    if len(norm) - len(last) < pos or not norm.endswith(last):
        return None
    if last:
        spans.append((len(norm) - len(last), len(norm)))
    return spans


def mark_ranges(meaning, parts):
    """Where the pattern sits in one original meaning, as [start, end) ranges of it, or None."""
    norm, start, end = [], [], []
    for i, ch in enumerate(meaning):
        if kept(ch):
            for low in ch.lower():
                norm.append(low)
                start.append(i)
                end.append(i + 1)
    spans = match_spans("".join(norm), parts)
    if spans is None:
        return None
    return [(start[a], end[b - 1]) for a, b in spans if b > a]


def compile_pattern(parts):
    """One bytes regex over the squashed blob that finds a meaning fitting the pieces."""
    first, last = parts[0], parts[-1]
    middle = [piece for piece in parts[1:-1] if piece]
    out = b"\x01" + re.escape(first.encode()) if first else b""
    for piece in middle:
        out += (_GAP if out else b"") + re.escape(piece.encode())
    if last:
        out += (_GAP if out else b"") + re.escape(last.encode()) + b"\x02"
    return re.compile(out)


def _line_starts(blob):
    starts = array("I", [0])
    starts.extend(match.end() for match in re.finditer(b"\n", blob))
    return starts


def _rows(data, starts, first, count):
    """Bytes of rows first..first+count-1 (starts ends with one past the data)."""
    last = min(first + count, len(starts) - 1)
    return data[starts[first]:starts[last] - 1]


ROWS_PER_BLOCK = 128
LOAD_CHUNK = 8192


class MeaningDictionary:
    """Rows of `word\\tmeaning` (표준) or `word\\tbook,book\\tmeaning` (어인정), sorted by word.

    Original rows are kept zlib-compressed in blocks of ROWS_PER_BLOCK and opened only for the
    rows a result page shows. Rows are built in chunks so loading never holds the whole data
    set as Python strings.
    """

    def __init__(self, data, books=()):
        data = data.replace(b"\r", b"").replace(b"\x01", b"").replace(b"\x02", b"").strip(b"\n")
        self.books = tuple(books)
        starts = _line_starts(data) if data else array("I")
        self.row_count = len(starts)
        starts.append(len(data) + 1)

        self.blocks = [zlib.compress(_rows(data, starts, i, ROWS_PER_BLOCK), 6)
                       for i in range(0, self.row_count, ROWS_PER_BLOCK)]
        norm, previous = [], None
        self.word_ids = array("I")
        for i in range(0, self.row_count, LOAD_CHUNK):
            lines = _rows(data, starts, i, LOAD_CHUNK).decode().split("\n")
            for line in lines:
                word = line.split("\t", 1)[0]
                self.word_ids.append(len(self.word_ids) and self.word_ids[-1] + (word != previous))
                previous = word
            meanings = "\n".join("\x01" + line.rsplit("\t", 1)[-1].replace(SEP, "\x02\x01") + "\x02" for line in lines)
            norm.append(_DROP_BLOB.sub("", meanings).lower().encode())
            del lines, meanings
        del starts, data
        self.norm = b"\n".join(norm)
        del norm
        self.norm_starts = _line_starts(self.norm) if self.row_count else array("I")
        if len(self.norm_starts) != self.row_count:
            raise ValueError("뜻 자료의 정규화 결과가 원본 줄 수와 맞지 않습니다.")
        self.word_count = self.word_ids[-1] + 1 if self.row_count else 0

    @classmethod
    def from_lines(cls, lines, books=()):
        return cls("\n".join(lines).encode(), books)

    @classmethod
    def from_file(cls, path):
        data = gzip.decompress(Path(path).read_bytes())
        books = ()
        if data.startswith(b"["):
            head, _, data = data.partition(b"\n")
            books = json.loads(head)
        return cls(data, books)

    def _block(self, number):
        cached = self._cached  # one read, so another thread swapping the cache cannot mix blocks
        if cached[0] != number:
            cached = (number, zlib.decompress(self.blocks[number]).decode().split("\n"))
            self._cached = cached
        return cached[1]

    _cached = (-1, ())

    def row(self, index):
        """(word, book titles, meaning) of one row."""
        if not 0 <= index < self.row_count:
            raise IndexError(index)
        fields = self._block(index // ROWS_PER_BLOCK)[index % ROWS_PER_BLOCK].split("\t")
        if len(fields) == 3:
            return fields[0], tuple(self.books[int(n)] for n in fields[1].split(",")), fields[2]
        return fields[0], (), fields[-1]

    def search(self, parts):
        """Indexes of the rows with at least one meaning that fits, in 가나다 order."""
        pattern = compile_pattern(parts)
        starts, hits, pos, size = self.norm_starts, array("I"), 0, len(self.norm)
        while pos < size:
            found = pattern.search(self.norm, pos)
            if found is None:
                break
            index = bisect_right(starts, found.start()) - 1
            hits.append(index)
            pos = starts[index + 1] if index + 1 < len(starts) else size
        return hits


    def count_words(self, hits):
        """Different words among rows found by search (rows of one word sit next to each other)."""
        ids = self.word_ids
        return len({ids[index] for index in hits})


def load(mode, data_dir=DATA_DIR):
    return MeaningDictionary.from_file(Path(data_dir) / DATA_FILES[mode])
