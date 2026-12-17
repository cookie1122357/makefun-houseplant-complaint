"""Houseplant's One-Line Complaint entry.

A week without water, and the plant texts Gary: soil drier than a
Victorian novel, water me or the cat gets the windowsill.
"""

import os

LINE = (
    "Gary, my soil is drier than a Victorian novel. Water me before "
    "I leave the windowsill to the cat."
)


LIMIT = 160


def check(line):
    # Gate is 1-160 UTF-8 characters, not only whitespace; the judge reads
    # one line, so refuse anything blank, multi-line or over the cap rather
    # than writing an entry that scores zero. The complaint as shipped is
    # 97 characters.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("complaint must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"complaint is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
