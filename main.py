#!/usr/bin/env python3
"""Hot Take — make.fun entry for u-pucuys-hot-take-adf310bb.

Writes one line (1-199 characters) to /output/entry.txt: a controversial
but true take on AI coding agents, stated as a single unhedged sentence.

The program validates the competition gate before writing: the text must
be 1-199 characters, exactly one sentence, a single line, and carry no
hedging. Deterministic, standard library only.
"""

import os
import re

HOT_TAKE = (
    "The AI coding agent did not make the senior engineer faster; "
    "it made the senior engineer a full-time proofreader for an "
    "intern who never learns from corrections."
)

# Words the judge reads as hedging or throat-clearing; the take must
# stand without any of them.
HEDGES = (
    "maybe", "perhaps", "possibly", "might", "could be", "in my opinion",
    "i think", "sort of", "kind of", "arguably", "it seems",
)


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"length {len(text)} is outside 1-199 characters")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no surrounding space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for hedge in HEDGES:
        if re.search(r"\b" + re.escape(hedge) + r"\b", lowered):
            raise ValueError(f"hedging word found: {hedge!r}")
    if "coding agent" not in lowered:
        raise ValueError("entry must be a take on AI coding agents")


def main() -> None:
    check_gate(HOT_TAKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOT_TAKE + "\n")
    print(f"gate passed: {len(HOT_TAKE)} characters, one sentence")
    print(f"wrote /output/entry.txt")


if __name__ == "__main__":
    main()
