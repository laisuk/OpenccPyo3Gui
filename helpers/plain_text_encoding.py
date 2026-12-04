"""Decode plain-text files with optional CJK detection."""

from __future__ import annotations

from opencc_pyo3 import detect_cjk_encoding


def decode_plain_text(data: bytes, auto_detect: bool) -> tuple[str, str]:
    encoding = "utf-8"
    if auto_detect and data:
        encoding, _, bom_size, _ = detect_cjk_encoding(data)
        if encoding is None:
            raise UnicodeError("Could not determine the text encoding.")
        if bom_size == 4:
            encoding = "utf-32"
        elif bom_size == 2:
            encoding = "utf-16"
        elif bom_size == 3:
            encoding = "utf-8-sig"

    contents = data.decode(encoding)
    # Preserve the newline behavior of Python text-mode input.
    return contents.replace("\r\n", "\n").replace("\r", "\n"), encoding
