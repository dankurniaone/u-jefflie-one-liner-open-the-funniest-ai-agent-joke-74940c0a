"""One-liner: the funniest AI agent joke.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. The joke: an agent that hallucinates a citation,
apologizes when caught, and then makes the apology the citation.
"""

import os

LINE = (
    "My agent hallucinated a citation. I caught it, it apologized, "
    "and now the apology is the citation."
)

# Gate: a one-liner must be 1-280 characters.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
