"""Pytest fixtures for markdowns-concatenation tests."""

from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture
def tmp_md(tmp_path: Path) -> Path:
    """Return a temporary directory for creating .md files."""
    return tmp_path


@pytest.fixture
def tmp_pdf(tmp_path: Path) -> Path:
    """Return a path for a minimal valid PDF file."""
    pdf_path = tmp_path / "test.pdf"
    pdf_path.write_bytes(
        b"%PDF-1.4\n"
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n"
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] >>\nendobj\n"
        b"xref\n0 4\n0000000000 65535 f \n"
        b"0000000009 00000 n \n"
        b"0000000058 00000 n \n"
        b"0000000115 00000 n \n"
        b"trailer\n<< /Root 1 0 R /Size 4 >>\nstartxref\n190\n%%EOF\n"
    )
    return pdf_path
