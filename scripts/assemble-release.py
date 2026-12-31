#!/usr/bin/env python3
"""Download and reconstruct KISS Team Showcase v0.3.8 from GitHub segments."""
from __future__ import annotations

import base64
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

BASE_URL = (
    "https://raw.githubusercontent.com/atulnag2/"
    "kiss-team-showcase/main/releases/"
)
PARTS = [
    "kiss-team-showcase-0.3.8.zip.b64.part01",
    "kiss-team-showcase-0.3.8.zip.b64.part02",
    "kiss-team-showcase-0.3.8.zip.b64.part02a",
    "kiss-team-showcase-0.3.8.zip.b64.part03",
    "kiss-team-showcase-0.3.8.zip.b64.part02b",
    "kiss-team-showcase-0.3.8.zip.b64.part04",
    "kiss-team-showcase-0.3.8.zip.b64.part04b",
    "kiss-team-showcase-0.3.8.zip.b64.part05",
    "kiss-team-showcase-0.3.8.zip.b64.part05b",
    "kiss-team-showcase-0.3.8.zip.b64.part06",
    "kiss-team-showcase-0.3.8.zip.b64.part06b",
]


def main() -> int:
    chunks: list[str] = []
    for filename in PARTS:
        url = BASE_URL + filename
        print(f"Downloading {filename} ...")
        request = urllib.request.Request(
            url, headers={"User-Agent": "KISS-Team-Showcase-release-builder"}
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            chunks.append(response.read().decode("ascii"))

    encoded = "".join(chunks)
    encoded = "".join(encoded.split())
    archive_bytes = base64.b64decode(encoded, validate=True)

    output = Path.cwd() / "kiss-team-showcase-0.3.8.zip"
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise RuntimeError(f"ZIP CRC check failed for: {bad_member}")
        if len(archive.namelist()) < 10:
            raise RuntimeError("The reconstructed ZIP appears incomplete.")

    output.write_bytes(archive_bytes)
    print(f"Verified {len(archive_bytes):,} bytes and wrote {output}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # report network, decode, and ZIP failures clearly
        print(f"Release reconstruction failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
