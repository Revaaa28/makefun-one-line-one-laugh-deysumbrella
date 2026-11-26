"""One Line, One Laugh — entry program.

Writes a single funny one-line joke (<=140 chars) to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

LINE = "The office printer jammed on page 47 of 48, which is the closest thing to a cliffhanger my job has ever produced."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate, same rule the sealed scorer enforces: 1-140 chars, not only
    # whitespace, exactly one line. Fail loudly instead of writing junk.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.encode("utf-8")) == len(LINE), "entry must be plain ASCII"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
