# SPDX-License-Identifier: MIT
"""Write the one-sentence welcome line to /output/entry.txt.

The sentence carries a concrete home artifact (the kitchen table
program), names the public judgement, and ends on the cash reason
to join.
"""
from pathlib import Path

SENTENCE = (
    "Take the AI program on your kitchen table to make.fun's public "
    "contests, where strangers judge it and winning pays cash."
)

# ponytail: single literal output; add templating only if a second sentence is ever needed.
if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")
