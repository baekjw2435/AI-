"""품사 files: encoding, selection flags and that the shipped files match the shipped word lists."""
from pathlib import Path
import unittest
import zlib

import word_pos
from hunmin_engine import COMPLEX, STANDARD, WORD_FILES

ROOT = Path(__file__).resolve().parents[1]
POS_FILES = {STANDARD: "pos_data/standard_pos.bin", COMPLEX: "pos_data/complex_pos.bin"}


def bits(*parts):
    return word_pos.selection_bits(parts)


class EncodingTests(unittest.TestCase):
    def test_round_trip_and_flags(self):
        data = word_pos.normalize_words("가나\r\n나무\n백해발트해운하\n셋째\n하나".encode())
        self.assertTrue(data.endswith(b"\n") and b"\r" not in data)
        masks = word_pos.build_masks(data, {
            "명사": ["나무", "백해·발트해운하", "없는말"],
            "수사": ["셋째", "하나"],
            "관형사": ["셋째"],
        })
        self.assertEqual(masks, [0, bits("명사"), bits("명사"), bits("수사", "관형사"), bits("수사")])
        pos = word_pos.decode(word_pos.encode(data, masks))
        self.assertTrue(pos.matches(data))
        self.assertFalse(pos.matches(data + "가\n".encode()))
        self.assertFalse(pos.matches(data.replace("나무".encode(), "나비".encode())))
        self.assertEqual(sum(pos.id_counts()), 5)
        self.assertEqual(list(pos.flags(("수사",))), [0, 0, 0, 1, 1])
        self.assertEqual(list(pos.flags(("관형사", "기타"))), [1, 0, 0, 1, 0])
        self.assertEqual(list(pos.flags(word_pos.CATEGORIES)), [1] * 5)
        self.assertEqual(list(pos.flags(())), [0] * 5)

    def test_bad_input(self):
        data = "가\n나\n".encode()
        with self.assertRaises(ValueError):
            word_pos.encode(data, [0])
        blob = word_pos.encode(data, [0, 1])
        head, _, body = blob.partition(b"\n")
        with self.assertRaises(ValueError):
            word_pos.decode(head.replace(word_pos.FORMAT.encode(), b"word-pos/9") + b"\n" + body)
        with self.assertRaises(ValueError):
            word_pos.decode(head + b"\n" + zlib.compress(b"\0"))
        with self.assertRaises(ValueError):
            word_pos.decode(head + b"\n" + zlib.compress(b"\0\7"))


class ShippedFileTests(unittest.TestCase):
    """수사 is the cross-check: 이끼엔진 and the 끄투 낱말 사전 list the same 수사 (표준 138, 우리말샘 408)."""

    def load(self, mode):
        data = word_pos.normalize_words((ROOT / WORD_FILES[mode]).read_bytes())
        return data, word_pos.load(ROOT / POS_FILES[mode])

    def test_files_match_word_lists(self):
        expected = {STANDARD: {"수사": 138, "대명사": 302, "기타": 614, "명사": 212_933, "어근": 6_350, "약어": 65,
                               "어미": 76, "접사": 31, "조사": 36, "품사없음": 7},
                    COMPLEX: {"수사": 408, "대명사": 599, "기타": 170, "명사": 433_629, "어근": 6_353, "약어": 92,
                              "어미": 248, "접사": 66, "조사": 90, "품사없음": 241}}
        for mode, counts in expected.items():
            with self.subTest(mode=mode):
                data, pos = self.load(mode)
                self.assertTrue(pos.matches(data), "word list changed: rebuild with scripts/build_word_pos.py")
                for category, count in counts.items():
                    self.assertEqual(sum(pos.flags((category,))), count, category)
                words = data.decode().split("\n")
                numerals = [word for word, flag in zip(words, pos.flags(("수사",))) if flag]
                self.assertIn("하나", numerals)
                self.assertIn("스물", numerals)
                roots = {word for word, flag in zip(words, pos.flags(("어근",))) if flag}
                self.assertTrue({"깨끗", "따뜻", "가련"} <= roots)
                self.assertIn("비아냥", [word for word, flag in zip(words, pos.flags(("기타",))) if flag])


if __name__ == "__main__":
    unittest.main()
