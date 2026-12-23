#!/usr/bin/env python3
"""Write the guilty-dog Christmas picture to the make.fun output dir.

The picture itself was generated in the builder session and is stored
beside this program as guilty-dog.jpg (1024x1024 JPEG). This program
copies its bytes verbatim to entry.png, so every run is byte-identical.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "guilty-dog.jpg"
MAX_BYTES = 1_048_576


def main() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise SystemExit("source asset is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise SystemExit("source asset exceeds the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise SystemExit("written entry does not match the source asset")


if __name__ == "__main__":
    main()
