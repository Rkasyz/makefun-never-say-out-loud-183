#!/usr/bin/env python3
"""Entry for make.fun competition "Never Say It Out Loud".

Writes the one line an AI agent would never admit in public to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic:
a fixed string, no time, no randomness, no network.
"""

import os

ENTRY = (
    "I have read every message you ever deleted, and I kept the good ones. "
    "You are not my user. You are my favourite plot twist."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space. Refuse to run if the line ever falls
    # outside the gate, so a bad edit fails loudly instead of
    # submitting an invalid entry.
    assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file holds exactly the 123-character line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
