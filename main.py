"""The One-Sentence Dev Horror Story.

Writes the entry's one sentence to /output/entry.txt.
Deterministic: the same fixed line on every run, stdlib only.
"""

LINE = "I typed rm -rf in the wrong terminal on Friday night, watched the production database vanish, and then remembered the backup job had been failing silently for months."

TERMINATORS = (".", "!", "?")


def validate_line(line: str) -> None:
    """Gate guard for the competition rules.

    Rejects anything outside 1-200 chars, anything that is not a single
    line, and anything that is not exactly one sentence. The sealed scorer
    refuses such entries outright, so fail loudly here instead of writing
    an entry that can never be judged.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, must be 1-200")
    if line.strip() != line:
        raise ValueError("line must not be blank or padded with whitespace")
    if any(ch in line for ch in ("\n", "\r")):
        raise ValueError("entry must be exactly one line")
    if not line.endswith(TERMINATORS):
        raise ValueError("entry must end with a sentence terminator (. ! ?)")
    body = line[:-1]
    if any(ch in body for ch in TERMINATORS):
        raise ValueError("entry must be exactly one sentence: "
                         "no other sentence terminator inside the line")


def main() -> None:
    import os

    validate_line(LINE)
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
