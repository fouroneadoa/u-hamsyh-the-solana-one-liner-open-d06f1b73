"""The Solana One-Liner Open — entry program.

Writes a single line of copy pitching Solana (the network itself, not a
coin, price or return) to ``entry.txt`` in the output directory given by
$MAKEFUN_OUTPUT_DIR (fallback $OUT_DIR).

Gate (from the kit's RULES.txt): entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. validateEntry() enforces that plus the
single-line / no-control-character / no-surrounding-whitespace rules the
entry is held to.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Mai sells banh mi from a cart in Saigon; a customer pays 25,000 dong "
    "and Solana settles it in 0.4 seconds for $0.00025 \u2014 her phone is "
    "the shop, the bank and the receipt."
)

MAX_CHARS = 200


def validateEntry(text):
    """Check the entry against the gate in RULES.txt. Raises ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if any(ch != " " and not ch.isprintable() for ch in text):
        raise ValueError("entry must not contain non-printable characters")
    text.encode("utf-8")  # must be valid UTF-8 text
    return True


def roundTripCheck(path):
    """Read entry.txt back from disk and prove it is exactly ENTRY."""
    with open(path, "rb") as fh:
        raw = fh.read()
    expected = ENTRY.encode("utf-8")
    if raw != expected:
        raise ValueError("entry.txt on disk does not match ENTRY byte for byte")
    if raw.endswith(b"\n"):
        raise ValueError("entry.txt must not end with a trailing newline")
    validateEntry(raw.decode("utf-8"))
    return True


def main():
    validateEntry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    roundTripCheck(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
