"""The One-Sentence Dev Horror Story.

Writes the entry's one sentence to /output/entry.txt.
Deterministic: the same fixed line on every run, stdlib only.
"""

LINE = "I typed rm -rf in the wrong terminal on Friday night, watched the production database vanish, and then remembered the backup job had been failing silently for months."


def main() -> None:
    import os

    # Gate guard: the sealed scorer refuses anything outside 1-200 chars,
    # so fail loudly here instead of writing an entry that can never be judged.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if LINE.strip() != LINE or not LINE.strip():
        raise ValueError("line must not be blank or padded with whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back: the two grading runs must produce the same bytes, so prove
    # the file on disk is exactly the line before the run ends.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
