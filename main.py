"""Write one line for make.fun's "The Office One-Liner Open" bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The line is one joke about office life. The joke is the hypocrisy
every office worker recognises: the no-food-at-your-desk rule, enforced
by the same managers who eat lunch in every meeting and call it
collaboration. The punchline reframes the meeting itself as the real
rule-breaking. The revision cuts "My office has a strict" to "Our
office bans", so the joke starts on the rule instead of the setup.
"""

import os
from pathlib import Path

LINE = (
    "Our office bans food at desks, a rule enforced by the same "
    "managers who eat lunch in every meeting and call it collaboration."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-280")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
