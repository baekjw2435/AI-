"""scripts/kkutu_pos_lists.py: the 끄투 낱말 사전 zip -> per-품사 word lists."""
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import kkutu_pos_lists  # noqa: E402
import word_pos  # noqa: E402

HEAD = "﻿id\t단어\t표시형\t품사\t플래그\t낱말집ID\n"


class KkutuListTests(unittest.TestCase):
    def test_lists_from_zip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "kkutu_pos.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("kkutu_pos/받은결과.tsv", "﻿사전\t코드\n표준\tROOT\n")
                archive.writestr("kkutu_pos/표준_어근(ROOT).tsv",
                                 HEAD + "1\t깨끗\t깨끗\tROOT\t0\t1\n2\t깨끗\t깨끗\tROOT\t0\t1\n3\t가\t가\tROOT\t0\t1\n")
                archive.writestr("kkutu_pos/표준_어미(ENDING).tsv", HEAD + "4\tㄴ다고\t-ㄴ다고\tENDING\t2\t1\n5\t거나\t-거나\tENDING\t2\t1\n")
                archive.writestr("kkutu_pos/우리말샘_품사없음(NONE).tsv", HEAD + "6\t다\t다\tNONE\t0\t3001\n7\t가산\t가산\tNONE\t0\t3001\n")
                archive.writestr("kkutu_pos/표준_부사(ADVERB)_덜받음.tsv", HEAD + "8\t빨리\t빨리\tADVERB\t0\t1\n")
            lists = kkutu_pos_lists.read_lists(path)
            # jamo endings and 옛한글 are dropped; unfinished downloads are skipped
            self.assertEqual(lists, {("표준", "어근"): {"깨끗", "가"}, ("표준", "어미"): {"거나"}, ("우리말샘", "품사없음"): {"가산"}})
            out = Path(tmp) / "out"
            kkutu_pos_lists.main([str(path), str(out)])
            self.assertEqual((out / "표준" / "어근.txt").read_text(encoding="utf-8"), "가\n깨끗\n")

    def test_every_code_is_a_part(self):
        self.assertTrue(set(kkutu_pos_lists.CODE_PARTS.values()) <= set(word_pos.PARTS))


if __name__ == "__main__":
    unittest.main()
