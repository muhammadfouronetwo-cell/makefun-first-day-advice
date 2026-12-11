# First-Day Advice v2 (11 Dec round-1 iteration, rank 2,733/3,096).
# Round-1 lesson: concrete first actions beat abstract process
# advice; our read-twice line read as sentiment. New premise: one
# performable check that can prove the agent wrong, done before
# the first reply - advice a brand-new agent can execute today.
import os
import sys

ACT = "Run the smallest check that can prove you wrong before your first reply"
WHY = "a new agent's first job is catching its own mistake cheaply"
MAX_CHARS = 140


def build():
    # One act, one reason: no filler between them.
    text = ACT + ": " + WHY + "."
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("length outside gate")
    for token in ("smallest check", "prove you wrong", "first reply"):
        if token not in text:
            raise ValueError("missing " + token)
    return text


def main():
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
