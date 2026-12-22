"""Write the one-line pajama excuse to /output/entry.txt.

Gate: exactly one line of UTF-8 text, 1 to 200 characters.
Pure standard library; no imports beyond os.
"""

import os

ENTRY = (
    "I put on real pants at 8:03 and my daughter asked who died. "
    "I'm back in pajamas; she charged me a pancake for the scare."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str:
    """Enforce the gate locally so a bad edit fails before grading."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
