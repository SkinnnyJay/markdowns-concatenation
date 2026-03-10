"""Concatenate Markdown files with metadata extraction via pdf-markdown."""

from pdf_markdown.markdown_metadata import embed_metadata, extract_metadata
from pdf_markdown.pdf_metadata import get_pdf_metadata

try:
    from pdf_markdown.validation import (
        validate_images,
        validate_markdown,
        validate_output_tree,
        validate_pdf,
        validate_single_file,
    )

    _validation_available = True
except ImportError:
    validate_images = None  # type: ignore[assignment]
    validate_markdown = None  # type: ignore[assignment]
    validate_output_tree = None  # type: ignore[assignment]
    validate_pdf = None  # type: ignore[assignment]
    validate_single_file = None  # type: ignore[assignment]
    _validation_available = False

__all__ = [
    "embed_metadata",
    "extract_metadata",
    "get_pdf_metadata",
    "validate_images",
    "validate_markdown",
    "validate_output_tree",
    "validate_pdf",
    "validate_single_file",
]
