"""Build pos_data/<mode>_pos.bin from per-품사 word lists.

Each source is PART=FILE, one word per line (UTF-8), PART one of word_pos.PARTS. A word can be in
several lists, and a PART can be given more than once (the lists are joined). Game words in no list
get mask 0 (기타).

    python3 scripts/build_word_pos.py standard_words.txt pos_data/standard_pos.bin \
        명사=이끼_표준/명사.txt ... 구=이끼_표준/구.txt 어근=pos_kkutu/표준/어근.txt ... 품사없음=pos_kkutu/표준/품사없음.txt

명사 to 구 come from the 이끼엔진 exports, 어근 to 품사없음 from the 끄투 낱말 사전 download
(scripts/kkutu_pos_lists.py). The 복합 build gives each 끄투 part both the 우리말샘 and the 표준 list.
"""
import argparse
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import word_pos  # noqa: E402


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("words", type=Path, help="game word file (one word per line)")
    parser.add_argument("output", type=Path)
    parser.add_argument("sources", nargs="+", metavar="PART=FILE")
    args = parser.parse_args(argv)

    sources = {}
    for item in args.sources:
        part, _, path = item.partition("=")
        if part not in word_pos.PARTS or not path:
            parser.error(f"bad source {item!r}; parts are {', '.join(word_pos.PARTS)}")
        sources.setdefault(part, []).extend(Path(path).read_text(encoding="utf-8-sig").splitlines())

    data = word_pos.normalize_words(args.words.read_bytes())
    masks = word_pos.build_masks(data, sources)
    blob = word_pos.encode(data, masks)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(blob)

    loaded = word_pos.decode(blob)
    counts = Counter()
    for mask, count in zip(loaded.masks, loaded.id_counts()):
        for bit, part in enumerate(word_pos.PARTS):
            if mask >> bit & 1:
                counts[part] += count
        if not mask:
            counts[word_pos.OTHER] += count
    print(f"{args.output}: {loaded.words:,} words, {len(loaded.masks)} combinations, {len(blob):,} bytes")
    for category in word_pos.CATEGORIES:
        print(f"  {category}\t{counts[category]:,}")


if __name__ == "__main__":
    main()
