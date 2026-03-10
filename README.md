<div align="center">
  <img src="banner.png" alt="markdowns-concatenation" />
</div>

# markdowns-concatenation

Concatenate Markdown files with metadata extraction, leveraging [pdf-markdown](https://github.com/SkinnnyJay/pdf-to-markdown) for its metadata helpers.

---

## Features

- **Metadata extraction** — uses `extract_metadata` from pdf-markdown to parse embedded metadata blocks (`<!-- pdf-markdown:metadata ... -->`)
- **Metadata embedding** — uses `embed_metadata` to add metadata to concatenated output
- **PDF metadata** — uses `get_pdf_metadata` when enriching from sibling PDFs
- **Concatenation** — merge multiple `.md` files with optional metadata preservation or merging

---

## Installation

```bash
git clone https://github.com/SkinnnyJay/markdowns-concatenation.git
cd markdowns-concatenation
make install-dev
```

This creates a virtual environment and installs the package with [pdf-markdown](https://github.com/SkinnnyJay/pdf-to-markdown) as a dependency.

---

## Quick Start

```bash
make install-dev    # create .venv and install package + dev deps
make check         # format and lint
make test          # run pytest
make help          # list all make targets
```

---

## Walkthrough: PDFs → Markdown → Combined file

This scenario walks through the full pipeline: generate test PDFs, convert them to Markdown with [pdf-markdown](https://github.com/SkinnnyJay/pdf-to-markdown), then concatenate the output into a single file.

**Assumption:** Both `pdf-to-markdown` and `markdowns-concatenation` live as sibling repos (e.g. `./pdf-to-markdown`, `./markdowns-concatenation`). Test data goes to `./testData`, converted output to `./transformed`.

### Step 1: Get Shakespeare PDFs

**Option A — Download full plays (recommended):** Fetch complete PDFs from [Folger Digital Texts](https://digitaltexts.folger.edu/download/pdf.html) (free, non-commercial use):

```bash
cd markdowns-concatenation
make install-dev
make download-shakespeare              # all 38 plays
# or
make download-shakespeare COUNT=5      # first 5 only (Comedy of Errors, Henry VI Part III, etc.)
```

**Option B — Generate placeholders:** Create minimal test PDFs (title page only, for quick pipeline testing):

```bash
make generate-shakespeare              # all 38 plays
make generate-shakespeare COUNT=5      # first 5 only
```

Output: `../testData/shakespeare/Shakespeare-Hamlet-1600.pdf`, `Shakespeare-Romeo-And-Juliet-1594.pdf`, etc.

### Step 2: Convert PDFs to Markdown

Use pdf-markdown to turn PDFs into `.md` files:

```bash
cd ../pdf-to-markdown
make install-dev
make run-input INPUT=../testData/shakespeare OUTPUT=../transformed
```

Output: `../transformed/shakespeare/Shakespeare-Hamlet-1600.md`, etc. Each file includes embedded metadata (author, title, source) in a hidden HTML comment.

### Step 3: Concatenate into one file

Merge all Markdown files into a single combined document:

```bash
cd ../markdowns-concatenation
make concatenate INPUT=../transformed/shakespeare OUTPUT=shakespeare-combined.md
```

Result: `shakespeare-combined.md` with all plays joined by `---` separators, metadata preserved per section.

### Optional: Limit files or change metadata

```bash
# Only first 3 plays
make concatenate INPUT=../transformed/shakespeare OUTPUT=shakespeare-sample.md LIMIT=3

# Merge all metadata into one block at the top
make concatenate INPUT=../transformed/shakespeare OUTPUT=shakespeare-merged.md MERGE_METADATA=1

# Bodies only, no metadata blocks
make concatenate INPUT=../transformed/shakespeare OUTPUT=shakespeare-bodies.md NO_METADATA=1
```

### Summary

| Step | Repo | Command | Output |
|------|------|---------|--------|
| 1 | markdowns-concatenation | `make download-shakespeare [COUNT=N]` or `make generate-shakespeare [COUNT=N]` | `testData/shakespeare/*.pdf` |
| 2 | pdf-to-markdown | `make run-input INPUT=... OUTPUT=...` | `transformed/shakespeare/*.md` |
| 3 | markdowns-concatenation | `make concatenate INPUT=... OUTPUT=...` | `shakespeare-combined.md` |

---

## Usage

### Metadata helpers (from pdf-markdown)

```python
from markdowns_concatenation import extract_metadata, embed_metadata, get_pdf_metadata
from pathlib import Path

# Extract metadata from markdown with embedded pdf-markdown block
meta, body = extract_metadata(md_text)
# meta: {"source_file": "report.pdf", "author": "...", ...} or None
# body: markdown content without the metadata block

# Embed metadata into markdown
header = embed_metadata({"source_file": "doc.pdf", "author": "Jane"})
full = header + body

# Get metadata from a PDF (via PyMuPDF)
pdf_meta = get_pdf_metadata(Path("report.pdf"))
```

### Read markdown with optional PDF enrichment

```python
from markdowns_concatenation.metadata import read_markdown_with_metadata

meta, body = read_markdown_with_metadata(Path("doc.md"), enrich_from_pdf=True)
# If doc.pdf exists alongside doc.md, PDF metadata is merged into meta
```

### Concatenate markdowns

```python
from markdowns_concatenation.concatenate import concatenate_markdowns
from pathlib import Path

paths = [Path("1880/census.md"), Path("1890/census.md")]

# Keep each file's metadata block before its body
out = concatenate_markdowns(paths, preserve_metadata=True)

# Merge all metadata into one block at the top
out = concatenate_markdowns(paths, merge_metadata=True)

# Strip metadata, concatenate bodies only
out = concatenate_markdowns(paths, preserve_metadata=False)
```

## API

| Function | Source | Description |
|----------|--------|-------------|
| `extract_metadata(markdown)` | pdf-markdown | Parse `<!-- pdf-markdown:metadata ... -->` block, return `(meta, body)` |
| `embed_metadata(metadata)` | pdf-markdown | Format metadata as HTML comment block |
| `get_pdf_metadata(pdf_path)` | pdf-markdown | Extract metadata from PDF via PyMuPDF |
| `read_markdown_with_metadata(path, enrich_from_pdf=False)` | this package | Read .md and optionally merge from sibling PDF |
| `concatenate_markdowns(paths, preserve_metadata=True, merge_metadata=False)` | this package | Concatenate .md files with metadata handling |
| `validate_pdf(pdf_path)` | pdf-markdown | Validate PDF is readable and has pages |
| `validate_markdown(md_path=..., content=...)` | pdf-markdown | Validate Markdown parses correctly |
| `validate_images(md_path, strict=..., check_metadata=...)` | pdf-markdown | Validate images exist and metadata ties back |
| `validate_output_tree(output_root, strict=...)` | pdf-markdown | Validate all .md files in a directory tree |

---

## Make Commands

| Target | Description |
|--------|-------------|
| `make help` | Show all available targets |
| `make install` | Create venv and install package |
| `make install-dev` | Install with dev deps (pytest, ruff) |
| `make format` | Format code with ruff |
| `make lint` | Lint with ruff |
| `make lint-fix` | Lint and auto-fix safe issues |
| `make check` | Format then lint (quality gate) |
| `make test` | Run pytest |
| `make test-cov` | Run pytest with coverage report |
| `make generate-shakespeare` | Generate placeholder Shakespeare PDFs (`COUNT=N`, `TEST_DATA_DIR`) |
| `make download-shakespeare` | Download full Shakespeare PDFs from Folger (`COUNT=N`, `TEST_DATA_DIR`) |
| `make concatenate` | Concatenate .md files (`INPUT=`, `OUTPUT=`, `LIMIT=N`, `MERGE_METADATA=1`, `NO_METADATA=1`) |
| `make validate` | Validate markdown output (`OUTPUT=<dir or file>`) |
| `make validate-strict` | Validate markdown output, fail on missing images |
| `make build` | Build wheel and sdist |
| `make clean` | Remove build artefacts and caches |

---

## Concatenation script

Concatenate Markdown files from a folder (e.g. pdf-markdown output) into a single file:

```bash
# Default: ../transformed/shakespeare → combined.md
make concatenate

# Custom paths
make concatenate INPUT=./transformed/shakespeare OUTPUT=shakespeare-combined.md

# Limit to first 5 files (or set TEST_DATA_FILE_LIMIT=5 in .env)
make concatenate LIMIT=5

# Merge all metadata into one block at top
make concatenate MERGE_METADATA=1

# Strip metadata, bodies only
make concatenate NO_METADATA=1
```

Environment variables (`.env`): `TEST_DATA_DIR`, `TEST_DATA_FILE_LIMIT`.

---

## License

MIT — see [LICENSE](LICENSE).

---

## Project Layout

```
markdowns-concatenation/
├── markdowns_concatenation/
│   ├── __init__.py       # re-exports metadata helpers
│   ├── metadata.py       # read_markdown_with_metadata
│   └── concatenate.py    # concatenate_markdowns
├── scripts/
│   ├── generate_shakespeare_pdfs.py   # placeholder PDFs
│   ├── download_shakespeare_folger.py  # full PDFs from Folger
│   └── concatenate_markdowns.py
├── tests/
│   ├── conftest.py
│   ├── test_metadata.py
│   └── test_concatenate.py
├── .env.example
├── Makefile
├── pyproject.toml
├── LICENSE
└── README.md
```
