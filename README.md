# OpenccPyo3Gui

[![GitHub Release](https://img.shields.io/github/v/release/laisuk/OpenccPyo3Gui?display_name=tag&sort=semver)](https://github.com/laisuk/OpenccPyo3Gui/releases/latest)
[![Total Downloads](https://img.shields.io/github/downloads/laisuk/openccpyo3gui/total.svg)](https://github.com/laisuk/openccpyo3gui/releases)
[![Latest Downloads](https://img.shields.io/github/downloads/laisuk/openccpyo3gui/latest/total.svg)](https://github.com/laisuk/openccpyo3gui/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Release](https://github.com/laisuk/OpenccPyo3Gui/actions/workflows/release.yml/badge.svg)

**OpenccPyo3Gui** is a Chinese text conversion application built with PySide6 and the Qt design framework. It
leverages
the [opencc-pyo3](https://github.com/laisuk/opencc_pyo3) Python module to provide simplified and traditional
Chinese conversion.

---

## 🚀 Download

Download the latest version of **OpenccPyo3Gui** for your platform
at [Release](https://github.com/laisuk/OpenccPyo3Gui/releases) section.

> 📦 These are **Python Scripts**, targeting `Python 3.8+`.  
> You must have [Python 3.8+ Interpreter](https://www.python.org/downloads/) installed to run them.

---

## Features

- **Chinese Conversion**: Convert between simplified and traditional Chinese text.
- **Single/Batch Conversion**: Perform Chinese text conversion in single or batch mode.
- **Find and Replace**: Use `Ctrl+F` to search the focused Source or Destination editor and `Ctrl+H` to
  replace in Source. Supports match case, whole words, regex, match counts and highlights, and wraparound
  navigation with `F3` / `Shift+F3`. Replace All is undoable in one step; replacement text is literal.
- Designed to convert most **text based file types**, **Office documents** (`.docx`, `.xlsx`, `.pptx`, `.odt`) and
  EPUB (`.epub`).
- **Text-embedded PDF document** also supported.
- **Custom Dictionary**: Configure ordered dictionary files in the Dictionary tab and apply them to interactive and
  batch conversion. Append merges a slot; Override replaces it. Files use UTF-8 with TAB-separated source and target.
  Choose a slot used by the selected conversion configuration (for example, `STPhrases` for `s2t`).
  Rows are saved between sessions; click **Apply to Current Converter** to activate them. Remove all configured
  files and apply to restore defaults. Requires `opencc-pyo3>=0.11.0`.

---

## Dependencies

- [Pyside6](https://wiki.qt.io/Qt_for_Python): Python bindings for the Qt cross-platform application and UI framework.
  ```bash
  pip install PySide6
  ```
- [opencc-pyo3](https://github.com/laisuk/opencc_pyo3): High performance PyO3 Python module for conversions between
  Traditional and Simplified Chinese.
  ```bash
  pip install opencc-pyo3
  ``` 

---

## Getting Started

**Clone the repository**:

```bash
git clone https://github.com/laisuk/OpenccPyo3Gui.git
```

**Navigate to the project directory**:

```bash
cd OpenccPyo3Gui
```

**Run the application**:

```bash
python ./mainwindow.py
```

---

## Usage

### Single Mode

![image01](./assets/image01.png)

Support most **text base** file types, **Word/ODT**, **EPUB** and **text-embedded PDF**.

Single Mode streams text from EPUB, DOCX, and ODT to reduce peak memory.
EPUB and ODT preserve the reading order of text around inline elements.
See the [extraction benchmark notes](./tests/document_extraction_benchmarks.md) for measurements and reproduction steps.

1. Paste the text or open a file you wish to convert (file/text drag and drop are supported).
2. Select the desired conversion configuration (e.g., Simplified to Traditional).
3. Click the **Process** button to see the results.

---

### Batch Mode

![image02](./assets/image02.png)

Support most **text base** file types, **Office documents** (`.docx`, `.xlsx`, `.pptx`, `.odt`, `.ods`, `.odp`),  
**EPUB** (`.epub`) and **Text-Embedded PDF**.

1. Select or drag file(s) into the source list box.
2. Select the desired conversion configuration.
3. Set the output folder.
4. Tick and enable `Convert Filename in batch mode` at \<File\> menu if needed.
5. Click the **Process** button to begin batch conversion.

### Custom Dictionary


![image03](./assets/image03.png)

---

## License

This project is licensed under the MIT License. See the [LICENSE](./LICENSE) file for details.

---

## Acknowledgements

- [OpenCC](https://github.com/BYVoid/OpenCC) for the Chinese text conversion lexicon.
- [opencc-pyo3](https://github.com/laisuk/opencc_pyo3) High performance PyO3 Python implementation of `OpenCC` for
  Chinese text
  conversion.
- [PySide6](https://wiki.qt.io/Qt_for_Python) Python bindings for the Qt cross-platform application and UI framework.
