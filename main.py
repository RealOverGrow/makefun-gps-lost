#!/usr/bin/env python3
"""make.fun entry: The GPS Has No Idea Where You Are.

Writes exactly one joke line -- a single line of dialogue spoken by a
GPS unit to a driver who is completely lost -- to entry.txt in the
output directory. Python 3 standard library only, no network, no secrets.

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. The assert below enforces the
same shape locally before the file is written.
"""

import os

LINE = (
    "In 400 metres, turn right onto Ferry Road, cross the river, "
    "turn left at the lighthouse, and I should mention the ferry "
    "stopped running in 2019, so good luck with the swimming."
)


def main() -> None:
    text = LINE.strip()
    # Gate: exactly one line, 1-200 characters, not only white space.
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.strip(), "entry must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
