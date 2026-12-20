"""어인정 낱말집: book names and the words in each book.

The data is the 뜻 검색 file `meaning_data/eoinjeong.tsv.gz`, so both features follow the same
feed. Its first line is a JSON list of book names; after that, one row per meaning:
`word<TAB>book,book<TAB>meaning`, sorted by word, so the rows of one word sit together. A word can
be in several books.

Nothing here stays in memory: callers read what they need and keep only that.
"""
from dataclasses import dataclass
import gzip
import json
from pathlib import Path
import re


BOOK_FILE = Path("meaning_data") / "eoinjeong.tsv.gz"
DATA_DIR = Path(__file__).parent
_ROW = re.compile(rb"^([^\t\n]+)\t([0-9,]+)\t", re.M)
_SPACE = re.compile(r"\s+")


@dataclass(frozen=True)
class Catalog:
    """Book names in file order, and how many different words each book has."""
    names: tuple
    counts: tuple
    words: int

    def __len__(self):
        return len(self.names)


def book_path(data_dir=None):
    return Path(data_dir or DATA_DIR) / BOOK_FILE


def open_rows(path):
    """(book names, the rows as one bytes string)."""
    data = gzip.decompress(Path(path).read_bytes())
    head, _, body = data.partition(b"\n")
    names = json.loads(head)
    if not isinstance(names, list) or not all(isinstance(name, str) and name for name in names):
        raise ValueError("낱말집 자료의 첫 줄이 낱말집 이름 목록이 아닙니다.")
    return tuple(names), body


def word_rows(body, book_count):
    """(word bytes, frozenset of book numbers) once per word, in file order."""
    previous, ids = None, set()
    for match in _ROW.finditer(body):
        word = match.group(1)
        if word != previous:
            if previous is not None:
                yield previous, frozenset(ids)
            previous, ids = word, set()
        for number in match.group(2).split(b","):
            if not number:
                continue
            number = int(number)
            if number >= book_count:
                raise ValueError(f"낱말집 번호 {number}이(가) 목록({book_count}권) 밖입니다.")
            ids.add(number)
    if previous is not None:
        yield previous, frozenset(ids)


def load_catalog(path):
    names, body = open_rows(path)
    counts, total = [0] * len(names), 0
    for _, ids in word_rows(body, len(names)):
        total += 1
        for number in ids:
            counts[number] += 1
    return Catalog(names, tuple(counts), total)


def words_of(books, path):
    """(book names, sorted unique words as bytes) of the words in any of `books`."""
    names, body = open_rows(path)
    chosen = frozenset(books)
    words = [word for word, ids in word_rows(body, len(names)) if ids & chosen]
    del body
    return names, sorted(set(words))


def squash(text):
    return _SPACE.sub("", text).casefold()


def find_books(names, query):
    """Book numbers whose name holds every word of `query` (spaces and case ignored).

    The exact name comes first, then names that start with the query, then the rest, each in
    file order.
    """
    tokens = [squash(token) for token in query.split()]
    if not tokens:
        return []
    whole = "".join(tokens)
    found = []
    for number, name in enumerate(names):
        key = squash(name)
        if all(token in key for token in tokens):
            found.append((0 if key == whole else 1 if key.startswith(whole) else 2, number))
    return [number for _, number in sorted(found)]


def books_label(names, books, limit=3):
    """`포켓몬스터 · 속담 외 2권` for the chosen books, in file order."""
    chosen = sorted(books)
    shown = [names[number] for number in chosen[:limit]]
    more = f" 외 {len(chosen) - limit}권" if len(chosen) > limit else ""
    return " · ".join(shown) + more
