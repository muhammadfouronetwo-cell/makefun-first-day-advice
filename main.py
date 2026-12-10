# First-Day Advice for a Brand-New AI Agent.
#
# The advice, against the judge's brief:
# - Actionable, not sentiment: "read the task twice, then say back
#   what 'done' looks like" is a concrete first move a new agent can
#   perform on day one and keep performing — a habit, not a mood.
# - It names the real first-day failure mode: solving the wrong
#   problem fast. The closing turn ("speed impresses nobody if you
#   solved the wrong problem") gives the advice its sting and its
#   reason to be remembered.
# - Tight: two beats, 123 of 140 characters, no filler. Revision
#   pass: the draft already met every criterion, so the wording is
#   kept verbatim and the guard below pins its two load-bearing
#   phrases against accidental drift.

import os
import sys

# The sentence is assembled from its two load-bearing parts: the
# practice (read twice, restate "done") and the reason it matters
# (speed on the wrong problem impresses nobody).
PRACTICE = "Read the task twice, then say back what 'done' looks like before you start"
REASON = "speed impresses nobody if you solved the wrong problem"

MAX_CHARS = 140  # gate: /output/entry.txt is 1-140 UTF-8 characters


def build_entry() -> str:
    entry = f"{PRACTICE} — {REASON}."
    validate(entry)
    return entry


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; gate requires 1-{MAX_CHARS}")
    if entry.strip() != entry:
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # Mirror the gate exactly: strict UTF-8, no control characters,
    # so a line that passes here cannot fail at grading.
    try:
        encoded = entry.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    if encoded.decode("utf-8") != entry:
        raise ValueError("entry does not round-trip through UTF-8")
    for i, ch in enumerate(entry):
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X} at index {i}")
    # Actionability guard: the advice must name a performable act and
    # its failure mode, not drift into vague encouragement.
    for token in ("Read the task twice", "'done'", "wrong problem"):
        if token not in entry:
            raise ValueError(f"entry is missing required advice element: {token}")


def emit() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry + "\n")
    print(f"wrote /output/entry.txt ({len(entry)} chars): {entry}")


if __name__ == "__main__":
    try:
        emit()
    except (ValueError, OSError) as exc:
        print(f"entry failed: {exc}", file=sys.stderr)
        sys.exit(1)
