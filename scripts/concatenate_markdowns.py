#!/usr/bin/env python3
"""Concatenate Markdown files from a folder into a single file.

Usage:
    python scripts/concatenate_markdowns.py --input ./transformed/shakespeare --output combined.md
    python scripts/concatenate_markdowns.py --input ./md --output out.md --limit 5 --merge-metadata
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

# Add project root to path for development
_ROOT = Path(__file__).parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from markdowns_concatenation.concatenate import concatenate_markdowns  # noqa: E402


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="concatenate_markdowns",
        description="Concatenate .md files from a folder into a single file.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--input",
        "-i",
        type=Path,
        required=True,
        help="Input directory containing .md files.",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        required=True,
        help="Output file path.",
    )
    parser.add_argument(
        "--limit",
        "-n",
        type=int,
        default=None,
        help="Max number of files to include (default: no limit).",
    )
    parser.add_argument(
        "--merge-metadata",
        action="store_true",
        help="Merge all metadata into one block at the top.",
    )
    parser.add_argument(
        "--no-metadata",
        action="store_true",
        help="Strip metadata, concatenate bodies only.",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()

    limit = args.limit
    if limit is None:
        limit = os.environ.get("TEST_DATA_FILE_LIMIT")
        if limit is not None:
            try:
                limit = int(limit)
            except ValueError:
                limit = None

    if not args.input.is_dir():
        print(f"Error: input path is not a directory: {args.input}", file=sys.stderr)
        return 1

    paths = sorted(args.input.glob("*.md"))
    if limit is not None:
        paths = paths[:limit]

    if not paths:
        print(f"No .md files found in {args.input}", file=sys.stderr)
        return 1

    preserve = not args.no_metadata
    merge = args.merge_metadata
    out = concatenate_markdowns(paths, preserve_metadata=preserve, merge_metadata=merge)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(out, encoding="utf-8")
    print(f"Wrote {len(paths)} file(s) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
