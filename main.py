"""Deterministic one-line entry for make.fun: u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e"""
import os

ENTRY = 'Honey, I love you more than bingo night — and I once elbowed a nun for B-12.'
LIMIT = 120


def validate(entry: str) -> str:
    """Gate check: exactly one line, within the competition character limit.

    Beyond the length gate, reject anything that would render badly as a
    one-liner: tabs, control characters, doubled spaces, or a missing
    terminal punctuation mark.
    """
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert "\t" not in entry, "no tabs in a one-liner"
    assert all(ch.isprintable() for ch in entry), "printable characters only"
    assert "  " not in entry, "no doubled spaces"
    assert entry.endswith((".", "!", "?")), "must end with punctuation"
    assert 1 <= len(entry) <= LIMIT, f"{len(entry)} chars exceeds limit {LIMIT}"
    # The joke's load-bearing details must survive any future edit:
    # bingo night is the yardstick, B-12 is the evidence.
    assert "bingo night" in entry and "B-12" in entry, "keep bingo + B-12"
    assert len(entry.split()) >= 10, "a one-liner, not a fragment"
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
