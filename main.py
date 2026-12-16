#!/usr/bin/env python3
"""Write one funny, realistic, wholesome prediction about life in 2030.

Drafts that lost, and why:

1. "In 2030, the robot barista will remember your order, your birthday, and
   your last breakup, but still confidently write 'Brian' on your cup."
   - Warm and specific, but the wrong-name-on-a-cup gag is well-worn, and
     "your last breakup" slightly cools the all-ages warmth.
2. "In 2030, two self-driving buses will politely wave each other through
   one intersection until the passengers applaud one of them into moving."
   - A lovely visual, but buses waving is a bigger sci-fi leap than the
     brief's believable slice of ordinary life.
3. "In 2030, drone delivery will be flawless, except every neighborhood cat
   will treat the landing pad as a heated throne with free snacks."
   - Cute, but the cat-on-a-warm-surface joke is familiar and the punchline
     arrives as description rather than a twist.
4. "In 2030, your AI coworker will take the meeting notes, chase the action
   items, and use its PTO before you remember to book yours."
   - Plausible office humor, yet it reads as a wry sigh more than a laugh,
     and it has no single vivid scene.
5. "In 2030, your car will parallel-park flawlessly, apologize to the curb,
   and gently ask if the coffee on the roof was meant to travel."
   - Specific and gentle, but it splits into two jokes, so neither lands
     as hard as one clean punchline.
6. "In 2030, your smart fridge will text Grandma that you're out of eggs,
   and she'll still arrive with soup, because some notifications need a
   human."
   - The warmest draft, but more sweet than funny; it smiles where the
     winner laughs.

Why the winner wins: it keeps the smart-fridge-and-Grandma warmth of draft
6, swaps sentiment for a concrete 2 a.m. cheese raid anyone can picture,
and saves the twist for the final three words -- the "growing" child is
thirty-four. Smart fridges reporting to family is a believable 2030
annoyance, Grandma overruling the appliance is pure family logic, and the
whole line stays G-rated enough to read aloud at the table it describes.

Revision pass: the first version only had the fridge *report* the cheese,
which made it a tattletale but gave nobody anything to push against. The
shipped line has it lock the cheese up first, so Grandma's phone call is
an actual override of a locked appliance, not just a comment on a
notification -- a tiny three-way power struggle (you, fridge, Grandma)
resolved in her favour. Contractions ("who'll", "You're") were swapped
in at the same time so the extra beat still lands inside 160 characters
with room to spare, and ``validate_line`` was tightened alongside it so
the one-line gate rejects control characters and sloppy whitespace
instead of trusting the constant to stay clean forever.
"""

import os
import unicodedata
from pathlib import Path

LINE = (
    "In 2030, your smart fridge will lock up the 2 a.m. cheese and report "
    "you to Grandma, who'll overrule it by phone: 'Still growing.' "
    "You're thirty-four."
)


def validate_line(line: str) -> str:
    """Return ``line`` if it satisfies the entry gate, else raise.

    The gate is deliberately stricter than "fits in 160 characters": the
    entry must read as exactly one clean prediction -- no control or
    format characters smuggled in, no leading/trailing or doubled
    whitespace, no tabs, anchored to 2030, and closed with terminal
    punctuation so a truncated line can never ship by accident.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if any(unicodedata.category(ch) in ("Cc", "Cf") for ch in line):
        raise ValueError("entry must not contain control/format characters")
    if "\t" in line:
        raise ValueError("entry must use plain spaces, not tabs")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line:
        raise ValueError("entry must not be empty")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.startswith("In 2030, "):
        raise ValueError("entry must be one prediction anchored to 2030")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    return line


def main() -> None:
    line = validate_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
