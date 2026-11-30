"""Entry for make.fun bounty "One-Line Language Roast".

One line roasting Python: it forces you to type `self` in every method,
hundreds of times a day, while boasting about readability. The twist lands
on the last words: the language that calls itself readable is the one that
makes you repeat yourself the most.
"""

from pathlib import Path

# Twist: the readability brag frames Python as the language that makes you
# repeat `self` four hundred times a day, then calls itself readable.
TEXT = "Python makes you type `self` four hundred times a day, then has the nerve to call itself readable."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=160):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    # One-line bounty: the joke must stay a single line, so any newline
    # (e.g. from an accidental edit) is rejected here, not at the judge.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # No leading/trailing whitespace: stray spaces would pad the char count.
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    return size


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    # The roast must commit to one language from the first word — the
    # judge's top criterion. Lock that in so a careless edit can't lose it.
    assert TEXT.startswith("Python"), "entry must name its language up front"
    check_len(TEXT)
    # Round-trip assert below verifies the file on disk matches TEXT exactly.
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
