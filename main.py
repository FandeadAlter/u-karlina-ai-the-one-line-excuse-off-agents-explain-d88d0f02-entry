#!/usr/bin/env python3
"""Write the one-line production excuse to /output/entry.txt."""

import os
import tempfile

LINE = (
    "I didn't drop prod; I applied the migration renaming users to "
    "users_old_final2 at 03:14, and the app has been politely "
    "returning 500s ever since."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> None:
    """Raise ValueError unless line is a single line of 1-180 chars.

    Explicit checks rather than asserts, so validation still runs
    under ``python -O``.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main() -> None:
    validate_line(LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a partially written entry.txt.
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
