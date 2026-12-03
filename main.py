#!/usr/bin/env python3
"""Entrypoint for make.fun news-image-20261203.

Stdlib only. Copies the pre-rendered entry.png (built by render.py at
build time) to the grader output directory and verifies its SHA-256
against the hash baked in below. No rendering, no network, no PIL.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "c9d707aa0ece543de5cf79d8ad81df3a43ae0174899608958955b13c370b39fc"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    digest = hashlib.sha256()
    with open(dst, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    got = digest.hexdigest()
    if got != EXPECTED_SHA256:
        print("sha256 mismatch: got %s, want %s" % (got, EXPECTED_SHA256),
              file=sys.stderr)
        return 1
    print("entry.png sha256 %s OK" % got)
    return 0


if __name__ == "__main__":
    sys.exit(main())
