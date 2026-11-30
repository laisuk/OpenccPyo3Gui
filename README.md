# OpenccPyo3Gui

[![GitHub Release](https://img.shields.io/github/v/release/laisuk/OpenccPyo3Gui?display_name=tag&sort=semver)](https://github.com/laisuk/OpenccPyo3Gui/releases/latest)
[![Total Downloads](https://img.shields.io/github/downloads/laisuk/OpenccPyo3Gui/total.svg)](https://github.com/laisuk/OpenccPyo3Gui/releases)
[![Latest Downloads](https://img.shields.io/github/downloads/laisuk/OpenccPyo3Gui/latest/total.svg)](https://github.com/laisuk/OpenccPyo3Gui/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Release](https://github.com/laisuk/OpenccPyo3Gui/actions/workflows/release.yml/badge.svg)

**OpenccPyo3Gui** is a cross-platform desktop application for Chinese text and document conversion, built with
**Python**, **PySide6**, and **Qt**.

It uses [opencc-pyo3](https://github.com/laisuk/opencc_pyo3), a high-performance **Rust/PyO3-powered OpenCC engine**,
for Simplified and Traditional Chinese conversion, Taiwan and Hong Kong variants, Japanese Shinjitai, and Small Seal
Script.

## Download

Download a packaged application from [GitHub Releases](https://github.com/laisuk/OpenccPyo3Gui/releases/latest).
**Packaged release applications do not require a separate Python installation.**

The release workflow targets:

| Platform                                    | Distribution                   |
|---------------------------------------------|--------------------------------|
| Windows x64                                 | Portable ZIP and MSI installer |
| Windows ARM64                               | Portable ZIP                   |
| Linux x64 and ARM64                         | Standalone TAR.GZ archives     |
| macOS Intel (x64) and Apple Silicon (ARM64) | Application ZIP archives       |

**Availability varies by release.** Check the assets on the selected release page; the latest published release may not
yet include every CI target.

> The instructions under *Running from Source* are for running the Python project directly, rather than using a packaged
> release. Features documented here reflect the current source tree and may precede the most recent packaged release;
> see [CHANGELOG.md](./CHANGELOG.md).

## Features

### Chinese conversion

- **Simplified ↔ Traditional Chinese**, with Taiwan and Hong Kong regional characters and phrase variants.
- **Traditional Chinese ↔ Japanese Shinjitai**.
- **Small Seal Script** conversion in supported configurations.
- **Optional punctuation conversion**.
- **Normalize Compat**: extended Unicode compatibility normalization in the source editor.
- **DeTofu**: replace mapped rare CJK characters with display-compatible alternatives in the destination editor.
- **Custom dictionaries**: apply ordered UTF-8, tab-separated dictionary files to selected slots using Append or
  Override modes.

### Text editing and files

- Interactive text conversion in **Single Mode** and multiple-file processing in **Batch Mode**.
- Open, edit, paste, copy, convert, and save text; drag-and-drop files into the application.
- **Automatic CJK encoding detection** for text files, including UTF-8, UTF-16, GB18030/GBK, Big5, and Shift-JIS.
- **Manual encoding selection and reload** when automatic detection is not appropriate.
- **Find and Replace**: `Ctrl+F` searches the focused editor, `Ctrl+H` replaces in Source, `F3` / `Shift+F3` navigate
  matches. Supports case matching, whole words, regular expressions, highlighting, match counts, and undoable Replace
  All.
- Go to line and character-count indicators.
- **Follow System / Light / Dark** themes with saved preferences.
- Optional conversion of output filenames in batch mode.

### PDF text extraction

- Extract and convert the text layer from PDF files using the engine's PDFium-backed helpers.
- **Page headers**, **compact extracted text**, and **automatic CJK paragraph reflow** options.
- Manually reflow selected source text or the entire document to remove artificial line breaks while preserving
  paragraph and heading boundaries.
- Background extraction with progress and cancellation support.

PDF processing extracts **text** for conversion; it does not rewrite the original PDF page layout. OCR is not provided
for image-only documents.

### Office, OpenDocument, and EPUB

Convert text in supported document packages while retaining their supported container structure and formatting:

| Format                    | Extensions |
|---------------------------|------------|
| Microsoft Word            | `.docx`    |
| Microsoft Excel           | `.xlsx`    |
| Microsoft PowerPoint      | `.pptx`    |
| OpenDocument Text         | `.odt`     |
| OpenDocument Spreadsheet  | `.ods`     |
| OpenDocument Presentation | `.odp`     |
| EPUB ebooks               | `.epub`    |

**Single Mode** can extract text from EPUB, DOCX, and ODT into the editor. These extractors use bounded ZIP-entry
streaming and event-driven XML parsing to avoid retaining whole XML trees; EPUB and ODT also preserve text order around
inline elements and meaningful whitespace.

See the [document extraction benchmarks](./tests/document_extraction_benchmarks.md) for the methodology, measured
results, and regression notes.

## Usage

### Single Mode

![Single Mode](./assets/image01.png)

1. Paste text, open a file, or drag a supported file into the Source editor.
2. Select a conversion configuration and any optional punctuation or regional settings.
3. Use **Normalize Compat** or **Reflow** on source text if needed.
4. Click **Process** to convert.
5. Review the Destination text, optionally apply **DeTofu**, then copy or save the result.

For plain-text files, enable automatic encoding detection or reload the file using another encoding when necessary.

For PDFs, use the PDF extraction settings for page headers, compact text, and automatic paragraph reflow.

### Batch Mode

![Batch Mode](./assets/image02.png)

Batch Mode supports plain-text files, text-based PDFs, Office/OpenDocument documents, and EPUB ebooks.

1. Add or drag files into the batch source list.
2. Choose the desired conversion configuration.
3. Set the output directory.
4. Optionally enable **Convert Filename in batch mode** from the **File** menu.
5. Click **Process** to start batch conversion.

### Custom Dictionary

![Custom Dictionary](./assets/image03.png)

Use the **Dictionary** tab to configure one or more files, in order:

1. Choose a dictionary slot used by the selected conversion configuration (for example, `STPhrases` for `s2t`).
2. Choose **Append** to merge entries or **Override** to replace a slot's entries.
3. Select a UTF-8 dictionary file containing tab-separated source and replacement text.
4. Click **Apply to Current Converter** to activate the list for interactive and batch conversion.

Configured rows are retained between sessions. Remove the configured files and apply again to restore the default
dictionaries. Custom dictionary file support requires a compatible `opencc-pyo3` version (`>=0.11.0`; the current
project requirements specify `>=0.12.0`).

## Conversion configurations

The Rust/PyO3 engine supports 24 configurations, including:

| Family                   | Configurations                                                     |
|--------------------------|--------------------------------------------------------------------|
| Simplified / Traditional | `s2t`, `t2s`                                                       |
| Taiwan                   | `s2tw`, `tw2s`, `s2twp`, `tw2sp`, `t2tw`, `tw2t`, `t2twp`, `tw2tp` |
| Hong Kong                | `s2hk`, `hk2s`, `s2hkp`, `hk2sp`, `t2hk`, `hk2t`, `t2hkp`, `hk2tp` |
| Japanese Shinjitai       | `t2jp`, `jp2t`                                                     |
| Small Seal Script        | `s2seal`, `t2seal`, `seal2s`, `seal2t`                             |

The Manual configuration selector exposes supported conversion directions, including Seal conversion. Displaying Seal
glyphs requires a Unicode font with the necessary character coverage.

## Normalize Compat and DeTofu

**Normalize Compat** applies extended Unicode compatibility normalization to the Source editor. This is useful for
documents containing compatibility ideographs, radicals, and other compatibility forms that may interfere with
consistent conversion.

**DeTofu** applies the engine's mapped fallback replacements to rare CJK characters in the Destination editor. It can
improve readability in environments whose fonts lack some CJK extension glyphs; it is not a general-purpose translation
feature.

## Running from Source

The packaged application downloads above are self-contained. To run the source project instead:

### Clone

```bash
git clone https://github.com/laisuk/OpenccPyo3Gui.git
cd OpenccPyo3Gui
```

### Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install and run

```bash
python -m pip install -U pip
python -m pip install -r requirements.txt
python mainwindow.py
```

The project uses [PySide6](https://doc.qt.io/qtforpython-6/) for the GUI
and [opencc-pyo3](https://pypi.org/project/opencc-pyo3/) for conversion. The requirements file also includes Nuitka
tooling used for packaging. Use a supported Python version for the current PySide6, opencc-pyo3, and Nuitka builds.

## About opencc-pyo3

[opencc-pyo3](https://github.com/laisuk/opencc_pyo3) is a Python extension built using **Rust** and **PyO3**. In
addition to the conversion engine, it exposes normalization, custom-dictionary, document-processing, PDF extraction, and
CJK reflow helpers consumed by this GUI.

Unlike [OpenccPurepyGui](https://github.com/laisuk/OpenccPurepyGui), which uses a pure-Python conversion engine,
OpenccPyo3Gui is powered by a compiled Rust/PyO3 extension.

## Acknowledgements

- [OpenCC](https://github.com/BYVoid/OpenCC) — Chinese conversion dictionaries and lexicon.
- [opencc-pyo3](https://github.com/laisuk/opencc_pyo3) — Rust/PyO3 conversion engine used by this application.
- [PySide6](https://doc.qt.io/qtforpython-6/) — Qt bindings for Python.
- [Qt](https://www.qt.io/) — cross-platform GUI framework.

## License

This project is licensed under the **MIT License**. See [LICENSE](./LICENSE) for details.
