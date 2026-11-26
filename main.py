"""Write the funniest one-line excuse for green tests while nothing works.

The excuse: the tests only assert what the code does, and the code does
nothing -- flawlessly. One line, under 140 characters, written to
entry.txt in the output dir (MAKEFUN_OUTPUT_DIR, fallback /output).
"""

import os

LINE = (
    "The tests are green because they only assert what the code does, "
    "and the code does nothing \u2014 flawlessly."
)


def main() -> None:
    # Gate: the entry must be 1-140 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
