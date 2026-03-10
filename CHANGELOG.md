# Changelog

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

---

## [0.1.0] — 2026-03-10

### Added

- **Metadata extraction** — uses `extract_metadata` from pdf-markdown to parse embedded metadata blocks
- **Metadata embedding** — uses `embed_metadata` to add metadata to concatenated output
- **PDF metadata** — uses `get_pdf_metadata` when enriching from sibling PDFs
- **Concatenation** — merge multiple `.md` files with optional metadata preservation or merging
- **`read_markdown_with_metadata`** — read .md and optionally merge from sibling PDF
- **`concatenate_markdowns`** — concatenate .md files with metadata handling
- **CLI script** — `scripts/concatenate_markdowns.py` with `--input`, `--output`, `--limit`, `--merge-metadata`, `--no-metadata`
- **Shakespeare test data** — `generate_shakespeare_pdfs.py` and `download_shakespeare_folger.py` for pipeline testing
- **Makefile** — `install`, `install-dev`, `format`, `lint`, `check`, `test`, `test-cov`, `concatenate`, `validate`, `build`, `clean`
- **GitHub Actions CI** — test matrix on Python 3.12–3.13, lint, coverage upload
- **GitHub Actions Release** — PyPI trusted publishing on version tag

[Unreleased]: https://github.com/SkinnnyJay/markdowns-concatenation/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/SkinnnyJay/markdowns-concatenation/releases/tag/v0.1.0
