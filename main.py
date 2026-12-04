#!/usr/bin/env python3
"""news-image-20261204 — Sum up 4 December's world news in one image.

Deterministic, offline entry program. It takes the pre-rendered front
page (entry.png, in this repository) and copies it byte-for-byte to
/output/entry.png, verifying the PNG signature and the file size on the
way. No network access, no randomness, no timestamps in the output:
two runs produce byte-identical files.
"""

import hashlib
import os
import sys

SOURCE_NAME = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB competition limit


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    with open(source, "rb") as handle:
        data = handle.read()

    if not data.startswith(PNG_SIGNATURE):
        print(f"error: {SOURCE_NAME} is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(
            f"error: {SOURCE_NAME} is {len(data)} bytes, over the "
            f"{MAX_BYTES}-byte limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(output, "wb") as handle:
        handle.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {output} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
