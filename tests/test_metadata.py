"""Tests for markdowns_concatenation.metadata."""

from __future__ import annotations

from pathlib import Path

from markdowns_concatenation import embed_metadata, extract_metadata
from markdowns_concatenation.metadata import read_markdown_with_metadata


def test_extract_metadata_returns_tuple() -> None:
    """extract_metadata returns (meta, body) tuple."""
    meta, body = extract_metadata("# Hello\n\nWorld")
    assert meta is None
    assert body == "# Hello\n\nWorld"


def test_extract_metadata_parses_block() -> None:
    """extract_metadata parses pdf-markdown metadata block."""
    text = (
        '<!-- pdf-markdown:metadata\n{"source_file": "doc.pdf", "author": "Jane"}\n-->\n\n# Title'
    )
    meta, body = extract_metadata(text)
    assert meta == {"source_file": "doc.pdf", "author": "Jane"}
    assert body.strip() == "# Title"


def test_embed_metadata_produces_block() -> None:
    """embed_metadata produces valid metadata block."""
    result = embed_metadata({"source_file": "report.pdf", "author": "Jane"})
    assert "pdf-markdown:metadata" in result
    assert "report.pdf" in result
    assert "Jane" in result


def test_read_markdown_with_metadata_no_enrich(tmp_path: Path) -> None:
    """read_markdown_with_metadata returns (meta, body) without PDF enrichment."""
    md_path = tmp_path / "doc.md"
    md_path.write_text("# Hello\n\nWorld", encoding="utf-8")

    meta, body = read_markdown_with_metadata(md_path, enrich_from_pdf=False)
    assert meta is None
    assert body.strip() == "# Hello\n\nWorld"


def test_read_markdown_with_metadata_with_block(tmp_path: Path) -> None:
    """read_markdown_with_metadata extracts embedded metadata."""
    md_path = tmp_path / "doc.md"
    md_path.write_text(
        '<!-- pdf-markdown:metadata\n{"source_file": "x.pdf"}\n-->\n\n# Body',
        encoding="utf-8",
    )

    meta, body = read_markdown_with_metadata(md_path)
    assert meta == {"source_file": "x.pdf"}
    assert "Body" in body
