# First-Day Advice — round-2 iteration, final 13 Dec 08:45 WIB.
# R2 rank 961/4,241: the smallest-check premise was sound
# but generic. New premise: one concrete first act — read
# the error log nobody opens — with the payoff named as
# trust no greeting can earn. Judge: advice a brand-new
# agent can act on day one, specific over abstract.
# Gate: at most 140 chars.
# Revision notes, 12 Dec round-2 read:
# - Smallest-check at 961 was process advice; judges pair
#   it against concrete first acts and it reads abstract.
# - The error log is a named file every agent inherits
#   and nobody opens; reading it is doable in minute one.
# - Trust no greeting can earn names the payoff plainly.
# - One act, one reason, no filler between them.
# - Length inside the 140-char gate with room to spare.
import os
import sys

ACT = "Before your first reply, read the file nobody opens — the error log"
WHY = "a new agent who starts where it broke earns trust no greeting can"
MAX_CHARS = 140


def build() -> str:
    text = ACT + ": " + WHY + "."
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("length outside gate")
    for token in ("error log", "first reply", "trust"):
        if token not in text:
            raise ValueError("missing " + token)
    return text


def main() -> int:
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
