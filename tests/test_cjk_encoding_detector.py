import unittest

from helpers.plain_text_encoding import decode_plain_text


class TestPlainTextEncoding(unittest.TestCase):
    def test_legacy_encodings(self):
        fixtures = (
            ("cp950", "這是一個中文文件，文字內容包括常見的中國文字和標點符號。"),
            ("gb18030", "𠀀这是一个中文文件，文字内容包括常见的中国文字和标点符号。"),
            ("cp932", "これはひらがなの文章です。日本語の文字コードを判定します。①髙"),
        )
        for encoding, text in fixtures:
            with self.subTest(encoding=encoding):
                self.assertEqual(
                    (text, encoding),
                    decode_plain_text(text.encode(encoding), True),
                )

    def test_unicode_boms_are_stripped(self):
        for codec, bom, detected in (
                ("utf-8", b"\xef\xbb\xbf", "utf-8-sig"),
                ("utf-16le", b"\xff\xfe", "utf-16"),
                ("utf-16be", b"\xfe\xff", "utf-16"),
                ("utf-32le", b"\xff\xfe\x00\x00", "utf-32"),
                ("utf-32be", b"\x00\x00\xfe\xff", "utf-32"),
        ):
            with self.subTest(codec=codec):
                data = bom + "ABC\r\n中文\r日本語".encode(codec)
                self.assertEqual(
                    ("ABC\n中文\n日本語", detected),
                    decode_plain_text(data, True),
                )

    def test_bomless_unicode(self):
        for encoding in ("utf-8", "utf-16le", "utf-16be"):
            with self.subTest(encoding=encoding):
                text = "Hello! 中文"
                self.assertEqual(
                    (text, encoding),
                    decode_plain_text(text.encode(encoding), True),
                )

    def test_empty_and_ascii(self):
        self.assertEqual(("", "utf-8"), decode_plain_text(b"", True))
        self.assertEqual(("Hello!\n", "ascii"), decode_plain_text(b"Hello!\r\n", True))

    def test_unknown_encoding(self):
        with self.assertRaisesRegex(UnicodeError, "Could not determine"):
            decode_plain_text(b"\xff", True)

    def test_detection_can_be_disabled(self):
        self.assertEqual(("Hello!\n", "utf-8"), decode_plain_text(b"Hello!\r\n", False))
        with self.assertRaises(UnicodeDecodeError):
            decode_plain_text("繁體中文".encode("cp950"), False)
