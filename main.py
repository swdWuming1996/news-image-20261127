#!/usr/bin/env python3
"""make.fun entry program for news-image-20261127.

Writes the pre-rendered poster ``entry.png`` (in the same directory as this
script) to ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``) as ``entry.png``.

Standard library only; no network access. The output is deterministic: the
source PNG is copied byte-for-byte and the copy is verified against the
source's SHA-256 before the program exits.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    if not source.is_file():
        print(f"error: {SOURCE_NAME} not found next to main.py", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / SOURCE_NAME

    expected = sha256_of(source)
    shutil.copyfile(source, destination)
    actual = sha256_of(destination)
    if actual != expected:
        print(
            f"error: hash mismatch after copy: {actual} != {expected}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    print(f"sha256: {actual}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
