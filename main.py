"""One Line, No Mercy: writes a single roast line to <output dir>/entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The program refuses to write a line that is blank, multi-line or longer
than 180 characters.
"""

import os
import sys

MAX_CHARS = 180

LINE = (
    "Your to-do app runs 14 microservices on Kubernetes for zero users, "
    "and its oldest TODO, dated 2021, still reads "
    '"let users mark tasks as done."'
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("line is blank")
    if any(ch in line for ch in "\n\r\v\f\x1c\x1d\x1e\x85  "):
        raise ValueError("line spans more than one line")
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
