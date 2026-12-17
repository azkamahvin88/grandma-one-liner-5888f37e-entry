"""Deterministic one-line entry for make.fun: u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e"""
import os

ENTRY = 'Honey, I love you more than bingo night — and I once elbowed a nun for B-12.'
LIMIT = 120


def validate(entry: str) -> str:
    """Gate check: exactly one line, within the competition character limit."""
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert 1 <= len(entry) <= LIMIT, f"{len(entry)} chars exceeds limit {LIMIT}"
    return entry


def main():
    validate(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
