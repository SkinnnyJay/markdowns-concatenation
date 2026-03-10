"""Tests for markdowns_concatenation.concatenate."""

from __future__ import annotations

from pathlib import Path

from markdowns_concatenation.concatenate import concatenate_markdowns


def test_concatenate_empty_returns_empty() -> None:
    """concatenate_markdowns with empty paths returns empty string."""
    assert concatenate_markdowns([]) == ""


def test_concatenate_single_file(tmp_path: Path) -> None:
    """concatenate_markdowns with one file returns its content."""
    md = tmp_path / "a.md"
    md.write_text("# A\n\nContent A", encoding="utf-8")

    result = concatenate_markdowns([md])
    assert result == "# A\n\nContent A"


def test_concatenate_preserves_metadata(tmp_path: Path) -> None:
    """concatenate_markdowns with preserve_metadata keeps blocks."""
    a = tmp_path / "a.md"
    b = tmp_path / "b.md"
    a.write_text(
        '<!-- pdf-markdown:metadata\n{"source": "a.pdf"}\n-->\n\n# A',
        encoding="utf-8",
    )
    b.write_text(
        '<!-- pdf-markdown:metadata\n{"source": "b.pdf"}\n-->\n\n# B',
        encoding="utf-8",
    )

    result = concatenate_markdowns([a, b], preserve_metadata=True)
    assert "a.pdf" in result
    assert "b.pdf" in result
    assert "---" in result


def test_concatenate_strips_metadata(tmp_path: Path) -> None:
    """concatenate_markdowns with preserve_metadata=False strips blocks."""
    a = tmp_path / "a.md"
    a.write_text(
        '<!-- pdf-markdown:metadata\n{"source": "a.pdf"}\n-->\n\n# A',
        encoding="utf-8",
    )

    result = concatenate_markdowns([a], preserve_metadata=False)
    assert "pdf-markdown:metadata" not in result
    assert "# A" in result


def test_concatenate_merge_metadata(tmp_path: Path) -> None:
    """concatenate_markdowns with merge_metadata merges into one block."""
    a = tmp_path / "a.md"
    b = tmp_path / "b.md"
    a.write_text(
        '<!-- pdf-markdown:metadata\n{"a": "1", "shared": "x"}\n-->\n\n# A',
        encoding="utf-8",
    )
    b.write_text(
        '<!-- pdf-markdown:metadata\n{"b": "2", "shared": "y"}\n-->\n\n# B',
        encoding="utf-8",
    )

    result = concatenate_markdowns([a, b], merge_metadata=True)
    assert "a" in result and '"1"' in result
    assert "b" in result and '"2"' in result
    assert "shared" in result and '"y"' in result  # later overrides
    assert "---" in result
