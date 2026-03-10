"""Concatenate Markdown files, preserving or merging metadata."""

from pathlib import Path

from pdf_markdown.markdown_metadata import embed_metadata, extract_metadata

__all__ = ["concatenate_markdowns"]


def concatenate_markdowns(
    paths: list[Path],
    *,
    preserve_metadata: bool = True,
    merge_metadata: bool = False,
) -> str:
    """Concatenate Markdown files with optional metadata handling.

    Args:
        paths: Ordered list of .md file paths.
        preserve_metadata: If True, keep each file's metadata block before its body.
        merge_metadata: If True and preserve_metadata, merge all metadata into one
            block at the top. Keys from later files override earlier ones.

    Returns:
        Concatenated Markdown string.
    """
    if not paths:
        return ""

    if merge_metadata:
        merged: dict[str, str] = {}
        bodies: list[str] = []
        for p in paths:
            meta, body = extract_metadata(p.read_text(encoding="utf-8"))
            if meta:
                merged.update(meta)
            bodies.append(body)
        header = embed_metadata(merged) if merged else ""
        return header + "\n\n---\n\n".join(bodies)

    parts: list[str] = []
    for p in paths:
        text = p.read_text(encoding="utf-8")
        if preserve_metadata:
            parts.append(text)
        else:
            _, body = extract_metadata(text)
            parts.append(body)

    return "\n\n---\n\n".join(parts)
