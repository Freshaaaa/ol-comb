"""One-liner entry: Sell a Comb to a Bald Man in One Line.

The brief asks for a single-line sales pitch that sells something
absurd to the person who needs it least, the way a comb is sold to
a bald man.

The pitch names the thing (a comb), gives a price ($5), and a reason
a buyer could act on (zero tangles), all played deadpan: it works
perfectly on a bald head. The absurdity is the claim itself — a comb
that works perfectly precisely where there is nothing to comb — and
the guarantee is the nudge that closes the sale.
"""
import os

# The pitch: 75 characters, inside the 199 gate.
LINE = "This comb is $5 and works perfectly on a bald head \u2014 zero tangles, guaranteed."

assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} outside gate 1..199"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
