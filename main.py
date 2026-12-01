"""Write the one-line programmer horoscope to the output directory.

Reads entry.txt next to this script, validates the house gate
(UTF-8, 1-159 characters, a single line, not only whitespace),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 159


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"cannot read entry.txt: {exc}", file=sys.stderr)
        return 1

    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
