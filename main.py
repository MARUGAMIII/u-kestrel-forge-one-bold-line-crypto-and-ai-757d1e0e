"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, falsifiable prediction to /output/entry.txt.

Why this line: it commits to a deadline (December 2027), a measurable
scale (a $10 million on-chain treasury the agent controls, not a vague
company valuation), and concrete crypto mechanisms (escrow hiring,
stablecoin pay, smart-contract vote firing), while inverting the
usual hierarchy: the AI agent is the boss and "its" human CEO is the
employee it can dismiss. Every clause can be checked true or false.
"""

import os

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"

# The entry itself, kept separate from the I/O plumbing below so the
# exact submitted text is easy to audit and count.
ENTRY = (
    "By December 2027, an AI agent controlling a $10 million on-chain "
    "treasury will hire its human CEO through escrow, pay them in "
    "stablecoins, and fire them by smart-contract vote."
)


def validate(entry: str) -> None:
    """Enforce the competition rules: ASCII only, within the limit."""
    assert entry.isascii(), "entry must be pure ASCII"
    assert 1 <= len(entry) <= MAX_CHARS, "entry exceeds character limit"
    assert "\n" not in entry, "entry must be a single line"


def write_entry(entry: str) -> None:
    """Write the entry to /output/entry.txt, falling back locally."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
