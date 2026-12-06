import os

LINE = "My agent wrote a 40-page plan for a two-line fix, apologized twice for the length, then summarized it in 41 pages."
MAX_CHARS = 280


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, "line outside the 1-280 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
