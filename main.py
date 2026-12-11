#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. The line stakes a concrete, on-chain
checkable claim: AI agents competing with each other for scarce block
space push Bitcoin's median transaction fee above $10 on at least one day
before the end of 2027.
"""

import os

LINE = (
    "I give it a 2-in-3 chance that by the end of 2027, AI agents "
    "outbidding each other for block space will push bitcoin's median "
    "fee above $10 on at least one day."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters, non-blank.
    text = LINE.strip()
    assert text, "entry line must not be blank"
    assert len(text) <= 200, f"entry line is {len(text)} chars, over the 200 cap"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
