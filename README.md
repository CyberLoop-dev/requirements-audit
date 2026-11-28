<div align="center">

![Animated header](https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0F766E&height=180&section=header&text=Requirements%20Audit&fontSize=38&fontColor=FFFFFF&animation=fadeIn)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=900&color=5EEAD4&center=true&vCenter=true&width=720&lines=Spot+duplicate+and+unpinned+Python+requirements.)](https://git.io/typing-svg)

[![License](https://img.shields.io/github/license/CyberLoop-dev/requirements-audit)](LICENSE)
[![Top language](https://img.shields.io/github/languages/top/CyberLoop-dev/requirements-audit)](https://github.com/CyberLoop-dev/requirements-audit)
[![Stars](https://img.shields.io/github/stars/CyberLoop-dev/requirements-audit?style=social)](https://github.com/CyberLoop-dev/requirements-audit/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/CyberLoop-dev/requirements-audit)](https://github.com/CyberLoop-dev/requirements-audit/commits/main)

<img src="assets/mark.svg" width="120" alt="Requirements Audit mark">

</div>

## 🧭 Overview

A read-only Python CLI for inspecting requirements files before installation. It normalizes package names, finds repeated declarations, highlights differing version specifiers, and flags entries without an exact version pin.

## ✨ Features

- 🔎 Parses requirement syntax with the packaging library.
- 🧩 Groups duplicate package names even when capitalization or separators differ.
- 📌 Flags unpinned or range-only requirements for review.
- 🧾 Reports invalid lines and pip options/includes that were not expanded.
- 🔒 Never installs packages or modifies the input file.

## 🖥️ Demo

The sample requirements file includes a duplicate package, an unpinned package, and an include directive. The report explains each finding.

## ⚡ Quick Start

```bash
python -m pip install -e .
requirements-audit examples/requirements.txt
requirements-audit examples/requirements.txt --strict-unpinned
```

The strict command exits with status `1` when duplicates or unpinned entries are present.

## 🧰 Tech Stack

- **Python 3.10+** — packaging, argparse, and JSON.
- **Dependency** — packaging.
- **License** — MIT

## 🗂️ Folder Structure

```text
requirements-audit/
├── assets/mark.svg
├── examples/
│   ├── common.txt
│   └── requirements.txt
├── src/requirements_audit/
│   ├── __init__.py
│   └── cli.py
├── tests/test_cli.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## 🛣️ Roadmap

- [ ] Add optional recursive include-file expansion with cycle detection.
- [ ] Add constraints-file support.
- [ ] Add JSON output schema versioning.

## 🤝 Contributing

Issues and pull requests are welcome. Keep parsing standards-compliant and include test cases for markers, extras, and direct references.

## 📄 License

Released under the [MIT License](LICENSE).

<div align="center">

![Animated footer](https://capsule-render.vercel.app/api?type=waving&color=0:0F766E,100:111827&height=110&section=footer&animation=fadeIn)

</div>
