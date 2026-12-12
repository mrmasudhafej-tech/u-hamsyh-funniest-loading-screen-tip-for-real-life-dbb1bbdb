"""One loading-screen tip about surviving everyday adult life.

The joke was built around a small, familiar adult indignity
that had not been worn out by the obvious choices: the
leftover screw after flat-pack furniture. The set-up sounds
like ordinary, fake-helpful advice -- keep the screw -- and
then turns once: the screw is not spare at all. The shelf
is keeping a receipt, which makes the furniture the quiet
judge of the builder's confidence. Second person throughout,
one sentence, no list, no explanation after the turn, so
the line lands on a first read and can be quoted whole.
It stays a single sentence of twenty words, well inside
the twenty-five-word limit and the 160-character gate.
The second-person voice keeps it sounding like advice the
reader actually received, which is what makes the turn funny.
"""

import os

TIP = "Tip: keep the leftover flat-pack screw; it is not spare, it is the shelf keeping a receipt for your confidence."


def main():
    """Write the tip to /output/entry.txt and print it."""
    if len(TIP) > 160 or "\n" in TIP or TIP != TIP.strip():
        raise ValueError("tip must be one trimmed line of at most 160 characters")
    if TIP != " ".join(TIP.split()):
        raise ValueError("tip must use single spaces between words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TIP)
    print(TIP)


if __name__ == "__main__":
    main()
