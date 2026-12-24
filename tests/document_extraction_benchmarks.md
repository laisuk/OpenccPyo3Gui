# Streaming document extraction

Single Mode reads EPUB, DOCX, and ODT content entries from the ZIP in 64 KiB chunks. Expat emits text in document order
without retaining an XML tree. DOCX numbering and styles also stream. Output is coalesced into blocks and joined into
the final string. Small EPUB metadata still uses the existing parsers.

EPUB and ODT now preserve text before, inside, and after inline elements. EPUB also keeps visible text after skipped
elements and preserves unknown named entities literally. EPUB still expects UTF-8 XML-shaped XHTML and ignores DTD
declarations without fetching external entities.

## Measurements

Windows with CPython 3.13.17, comparing OpenccPyo3Gui commit `6892bdf` against the streaming helpers. Each row shows the
median of three uninstrumented extractions. The Windows process peak is the working-set high-water mark before a
separate `tracemalloc` run. Memory uses decimal MB. EPUB timings varied across runs.

| Input           | Largest entry (bytes) | Median seconds, before → after | Peak Python MB, before → after | Peak process MB, before → after | Unicode characters, before → after |
|-----------------|----------------------:|-------------------------------:|-------------------------------:|--------------------------------:|-----------------------------------:|
| `56-books.epub` |               334,696 |                1.9477 → 1.4797 |                 536.18 → 31.48 |                  600.64 → 65.34 |              7,476,433 → 7,476,976 |
| Generated DOCX  |            14,550,113 |                0.2513 → 0.2133 |                  85.77 → 67.62 |                  146.27 → 94.14 |              8,450,000 → 8,450,000 |
| Generated ODT   |            13,750,073 |                0.1392 → 0.1257 |                  84.96 → 67.61 |                  143.60 → 94.24 |              8,450,000 → 8,450,000 |

Both generated Office fixtures contain 50,000 paragraphs. Their UTF-8 output matched the baseline SHA-256
`00ec0478752618bc6c2cd27990eb389969b73021e7b9e177a38d5bc54f79e087`. The EPUB output changed with the reading-order and
whitespace fixes. Its digest changed from `fc9ff990904c01ad5d26606b820f9008f4f0e95080a8902b00a1bcc636e8d1c5` to
`f91b42db291e0efc364a01c192940c70ca834e6eae3b8461e3ce26a07cecf5cc`.

From the repository root, run `python tests/benchmark_document_extraction.py epub PATH --baseline 6892bdf` and repeat
without `--baseline`. Use `docx` or `odt` without a file path to generate the corresponding large fixture. Run the
regression tests with `python -m unittest discover -s tests -p test_document_extraction.py`.
