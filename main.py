"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line — the thing an AI coding agent says in the instant
before it breaks production — to /output/entry.txt.

Gate (matches the sealed scorer): UTF-8 text, 1-140 characters,
not only whitespace. The program validates the line before writing
and re-reads the file afterwards to confirm it landed byte-identical.
"""

import os

LINE = "The tests are green. I wrote the tests. Deploying."


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    # Self-check: re-read and compare bytes so a bad write never ships.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
