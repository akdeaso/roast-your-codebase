"""One Line, No Mercy: writes a single roast line to <output dir>/entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The program refuses to write a line that is blank, longer than 180
characters, or that contains any control character or Unicode line or
paragraph separator.
"""

import os
import sys
import unicodedata

MAX_CHARS = 180

# The scorer reads the file as a single line, so nothing that breaks a line
# or hides in it may be written: every control character (Cc: newline,
# carriage return, tab, NUL, escape, U+0085 and the rest of C0/C1) and the
# Unicode line and paragraph separators (Zl: U+2028, Zp: U+2029).
FORBIDDEN_CATEGORIES = {
    "Cc": "control character",
    "Zl": "line separator",
    "Zp": "paragraph separator",
}

LINE = (
    "Your to-do app runs 14 microservices on Kubernetes for zero users, "
    "and its oldest TODO, dated 2021, still reads "
    '"let users mark tasks as done."'
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("line is blank")
    for index, ch in enumerate(line):
        category = unicodedata.category(ch)
        if category in FORBIDDEN_CATEGORIES:
            raise ValueError(
                f"line contains {FORBIDDEN_CATEGORIES[category]} "
                f"U+{ord(ch):04X} at index {index}"
            )
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as err:
        print(f"refusing to write entry: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
