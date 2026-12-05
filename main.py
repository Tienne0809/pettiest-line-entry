"""The Pettiest Line a Program Ever Delivered.

Writes one line — the pettiest thing a piece of software has ever done
to a person — to /output/entry.txt. The line is capped at 140 characters
and is the whole entry: one line and nothing else.
"""

import os

LINE = "My word processor underlined my own name in red, then helpfully offered to fix it to someone else's."
# 100 characters, 100 bytes — well inside the 140-character cap.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
