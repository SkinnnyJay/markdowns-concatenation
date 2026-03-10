# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Project Does

markdowns-concatenation is a Python package that concatenates Markdown files with metadata extraction. It leverages [pdf-markdown](https://github.com/SkinnnyJay/pdf-to-markdown) for metadata helpers (`extract_metadata`, `embed_metadata`, `get_pdf_metadata`) and validation. Typical use: merge multiple `.md` files (e.g. from pdf-markdown conversion) into a single combined document with optional metadata preservation or merging.

## Common Commands

```bash
# Setup
make install-dev # create .venv and install with dev deps

# Quality
make check # ruff format + lint (full quality gate)
make lint-fix # auto-fix safe lint issues

# Tests
make test # run pytest
make test-cov # pytest with coverage
.venv/bin/pytest tests/test_metadata.py -v # single test file
.venv/bin/pytest tests/test_metadata.py::test_name -v # single test

# Concatenation (after pdf-markdown conversion)
make concatenate INPUT=../transformed/shakespeare OUTPUT=combined.md

# Validation (via pdf-markdown CLI)
make validate OUTPUT=../transformed
```

## Architecture

- **Package**: `markdowns_concatenation` — re-exports pdf-markdown metadata/validation APIs and adds `read_markdown_with_metadata`, `concatenate_markdowns`.
- **Scripts**: `scripts/concatenate_markdowns.py` — CLI for concatenation; `scripts/generate_shakespeare_pdfs.py`, `scripts/download_shakespeare_folger.py` — test data helpers.
- **Dependency**: `pdf-markdown` from git (PyMuPDF, Typer, Rich for metadata and validation).

## Code Conventions

- **Python ≥ 3.12** required. Uses `X | Y` union syntax, not `Optional`/`Union`.
- **Ruff** for formatting and linting. Line length: 100. See `[tool.ruff]` in `pyproject.toml`.
- Build system: **Hatchling** with flat layout (`markdowns_concatenation/`).
- Tests use `tmp_path` and `tmp_pdf` fixture (defined in `conftest.py`).
