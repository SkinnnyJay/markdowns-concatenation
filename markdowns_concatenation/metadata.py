"""Metadata helpers — re-export and extend pdf-markdown's metadata API."""

from pathlib import Path

from pdf_markdown.markdown_metadata import embed_metadata, extract_metadata
from pdf_markdown.pdf_metadata import get_pdf_metadata

__all__ = ["embed_metadata", "extract_metadata", "get_pdf_metadata", "read_markdown_with_metadata"]


def read_markdown_with_metadata(
    path: Path,
    *,
    enrich_from_pdf: bool = False,
) -> tuple[dict[str, str] | None, str]:
    """Read a Markdown file and extract any embedded pdf-markdown metadata.

    Uses pdf-markdown's extract_metadata to parse the standard metadata block.
    If enrich_from_pdf is True and a sibling PDF exists (same stem), merges
    PDF metadata into the result.

    Args:
        path: Path to the .md file.
        enrich_from_pdf: If True, look for path.with_suffix('.pdf') and merge
            its metadata when present.

    Returns:
        Tuple of (metadata_dict or None, body_without_metadata).
    """
    text = path.read_text(encoding="utf-8")
    meta, body = extract_metadata(text)

    if enrich_from_pdf:
        pdf_path = path.with_suffix(".pdf")
        if pdf_path.exists():
            pdf_meta = get_pdf_metadata(pdf_path)
            meta = {**(meta or {}), **pdf_meta}

    return meta, body
