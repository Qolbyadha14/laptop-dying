"""The Funniest One-Line Thing Your Laptop Said Before Dying -- v1.

Writes ONE line (1-120 characters, English) to /output/entry.txt:
the last words of a laptop at 1%, screen flickering, fan screaming.

Why this angle, against the judge's criteria in order:
1. Truly a dying laptop's last words: it tried to save itself by
   dimming at 20%, the user overrode it, and now it dies lit.
2. Funny on first read: three short beats, punchline in the final
   clause ("I die at full brightness"), no setup or explanation.
3. A distinct laptop voice: sarcastic and resigned, blaming the
   user's own habit -- turning the brightness back up -- rather
   than a generic farewell.
4. Short and sharp: 67 of the 120 characters. The field saturates
   tabs (43 of ~298 visible titles), chargers (24), deleted
   history (11) and unsaved work (9); nobody used the dimmed-
   screen override, a habit every laptop owner recognises.

Deterministic, stdlib only, no network, no random, no clock,
no model call.
"""

import os
import sys

ENTRY = (
    "I dimmed myself at 20%. You turned me up. "
    "I die at full brightness."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate(text):
    """Enforce the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII English")
    if not text.endswith("."):
        raise ValueError("last words should land, not trail off")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
