#!/usr/bin/env python3
"""Download Shakespeare PDFs from Folger Digital Texts.

Output: <TEST_DATA_DIR>/shakespeare/Shakespeare-<Title>-<Year>.pdf

Uses TEST_DATA_DIR from .env or environment. Supports --count to limit
how many plays to download.

Usage:
    python scripts/download_shakespeare_folger.py [--count N]
    make download-shakespeare [COUNT=N]

Uses urllib (stdlib); no extra dependencies.
"""

from __future__ import annotations

import argparse
import urllib.request
import os
import re
import sys
from pathlib import Path


# Minimal .env loader (no external deps)
def _load_dotenv(dotenv_path: Path) -> None:
    if not dotenv_path.is_file():
        return
    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key not in os.environ:
            os.environ[key] = value


# Shakespeare plays: (title, year) -> Folger PDF short code
# From https://digitaltexts.folger.edu/download/pdf.html
FOLGER_PLAYS: list[tuple[str, int, str]] = [
    ("The Comedy of Errors", 1589, "Err"),
    ("Henry VI Part III", 1590, "3H6"),
    ("Henry VI Part II", 1590, "2H6"),
    ("Henry VI Part I", 1591, "1H6"),
    ("Richard III", 1592, "R3"),
    ("Titus Andronicus", 1593, "Tit"),
    ("The Taming of the Shrew", 1593, "Shr"),
    ("The Two Gentlemen of Verona", 1594, "TGV"),
    ("Romeo and Juliet", 1594, "Rom"),
    ("Love's Labour's Lost", 1594, "LLL"),
    ("A Midsummer Night's Dream", 1595, "MND"),
    ("Richard II", 1595, "R2"),
    ("King John", 1596, "Jn"),
    ("The Merchant of Venice", 1596, "MV"),
    ("Henry IV Part I", 1597, "1H4"),
    ("Henry IV Part II", 1597, "2H4"),
    ("Much Ado About Nothing", 1598, "Ado"),
    ("Henry V", 1598, "H5"),
    ("Julius Caesar", 1599, "JC"),
    ("As You Like It", 1599, "AYL"),
    ("Twelfth Night", 1599, "TN"),
    ("Hamlet", 1600, "Ham"),
    ("The Merry Wives of Windsor", 1600, "Wiv"),
    ("Troilus and Cressida", 1601, "Tro"),
    ("All's Well That Ends Well", 1602, "AWW"),
    ("Othello", 1604, "Oth"),
    ("Measure for Measure", 1604, "MM"),
    ("Macbeth", 1605, "Mac"),
    ("King Lear", 1605, "Lr"),
    ("Antony and Cleopatra", 1606, "Ant"),
    ("Timon of Athens", 1607, "Tim"),
    ("Coriolanus", 1607, "Cor"),
    ("Pericles", 1608, "Per"),
    ("Cymbeline", 1609, "Cym"),
    ("The Winter's Tale", 1610, "WT"),
    ("The Tempest", 1611, "Tmp"),
    ("Henry VIII", 1612, "H8"),
    ("The Two Noble Kinsmen", 1613, "TNK"),
]

FOLGER_BASE = "https://digitaltexts.folger.edu/download/pdf"


def slugify(title: str) -> str:
    """Convert title to filename-safe slug: lowercase, hyphens, no special chars."""
    s = title.replace("'", "").replace("'", "").replace("'", "")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def format_filename(title: str, year: int) -> str:
    """Format as: Shakespeare-Title-Year.pdf (name-title-year)."""
    slug = slugify(title)
    parts = [p.capitalize() for p in slug.split("-") if p]
    title_part = "-".join(parts)
    return f"Shakespeare-{title_part}-{year}.pdf"


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    _load_dotenv(repo_root / ".env")

    default_test_data = (repo_root / ".." / "testData").resolve()
    test_data_dir = Path(os.environ.get("TEST_DATA_DIR", str(default_test_data)))
    out_dir = test_data_dir / "shakespeare"

    parser = argparse.ArgumentParser(
        description="Download Shakespeare PDFs from Folger Digital Texts."
    )
    parser.add_argument(
        "--count",
        "-n",
        type=int,
        default=None,
        metavar="N",
        help=f"Number of plays to download (default: all {len(FOLGER_PLAYS)})",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=out_dir,
        help="Output directory (default: TEST_DATA_DIR/shakespeare)",
    )
    args = parser.parse_args()

    plays = FOLGER_PLAYS
    if args.count is not None:
        if args.count < 1:
            print("Error: --count must be >= 1", file=sys.stderr)
            return 1
        plays = plays[: args.count]

    args.output.mkdir(parents=True, exist_ok=True)

    for title, year, code in plays:
        filename = format_filename(title, year)
        path = args.output / filename
        url = f"{FOLGER_BASE}/{code}.pdf"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "markdowns-concatenation/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                path.write_bytes(resp.read())
            print(f"Downloaded: {path}")
        except OSError as e:
            print(f"Failed {title}: {e}", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
