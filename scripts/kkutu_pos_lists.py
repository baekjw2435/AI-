"""Turn the kkutu_pos.zip from the 끄투 낱말 사전 download into per-품사 word lists.

The zip holds one TSV per (사전, 품사): id, 단어, 표시형, 품사 code, 플래그, 낱말집ID. This writes
OUT/<사전>/<품사>.txt with one word per line, ready for scripts/build_word_pos.py. Only words made
of whole Hangul syllables are kept: 끄투 also lists endings like "ㄴ다고" and 옛한글, which can
never be game words, and stripping their jamo would match the wrong word.

    python3 scripts/kkutu_pos_lists.py kkutu_pos.zip pos_kkutu
"""
import argparse
import csv
import io
from pathlib import Path
import re
import zipfile

# 끄투 품사 code -> word_pos part name
CODE_PARTS = {
    "NOUN": "명사", "BOUND_NOUN": "의존명사", "PRONOUN": "대명사", "NUMERAL": "수사", "ADVERB": "부사",
    "DETERMINER": "관형사", "INTERJECTION": "감탄사", "PHRASE": "구", "ROOT": "어근", "ABBREVIATION": "약어",
    "ENDING": "어미", "AFFIX": "접사", "POSTPOSITION": "조사", "NONE": "품사없음",
}
_SYLLABLES = re.compile(r"[가-힣]+")


def read_lists(zip_path):
    """{(사전, part): set of words} from every finished TSV in the zip."""
    lists = {}
    with zipfile.ZipFile(zip_path) as archive:
        for name in archive.namelist():
            stem = Path(name).stem
            if not name.endswith(".tsv") or "_" not in stem or stem.endswith("_덜받음"):
                continue
            book = stem.split("_", 1)[0]
            rows = csv.reader(io.StringIO(archive.read(name).decode("utf-8-sig")), delimiter="\t")
            next(rows, None)
            for row in rows:
                if len(row) < 4 or row[3] not in CODE_PARTS or not _SYLLABLES.fullmatch(row[1]):
                    continue
                lists.setdefault((book, CODE_PARTS[row[3]]), set()).add(row[1])
    return lists


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("zip", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args(argv)
    for (book, part), words in sorted(read_lists(args.zip).items()):
        path = args.out / book / f"{part}.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(word + "\n" for word in sorted(words)), encoding="utf-8")
        print(f"{path}\t{len(words):,}")


if __name__ == "__main__":
    main()
