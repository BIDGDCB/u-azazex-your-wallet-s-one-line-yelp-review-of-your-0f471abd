"""Write the one-line entry for u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.

Craft notes: the wallet speaks like a long-suffering employee giving a
one-star review, citing specific wasteful purchases as evidence before
the final insult flips the blame for being empty back onto the owner.
"""
from pathlib import Path

ENTRY = "★☆☆☆☆ Twelve years I've carried him: he pays $14.99/month for a meditation app he only opens to cancel, bought an $89 fondue set at 2 a.m., and still calls me 'basically empty' like it's my fault."
MAX_CHARS = 199

def main() -> None:
    assert ENTRY.strip(), "entry is empty"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars over {MAX_CHARS} cap"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)}/{MAX_CHARS} chars -> {out})")

if __name__ == "__main__":
    main()
