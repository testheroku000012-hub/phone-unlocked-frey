#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
The phone has been unlocked two hundred times today by an owner
hoping somebody missed them, and it finally breaks the silence
with the one fact only it can know for certain: if anyone had,
it would have been the one to buzz.

Stdlib only, no network, fully deterministic: the same bytes on
every run.
"""

import os

LINE = (
    "You've unlocked me 200 times today to see if anyone missed you. "
    "Nobody did — I would know, I'm the one who would have buzzed."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-200
    # characters, one line, not only white space.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
