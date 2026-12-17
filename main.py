#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Midnight Pantry Rescue
Recipe Cards".

One recipe card a tired cook can make at midnight from
pantry staples: peanut-chili noodles with a crispy egg.
The card names exact quantities, a numbered method with
heat and timing, and one pro tip. Written to
/output/entry.txt. Deterministic: no randomness, no
clock, no network, no input.
"""

from pathlib import Path

ENTRY = """MIDNIGHT PEANUT-CHILI NOODLES — serves 1, 10 minutes, one pan
Need: 100g dried noodles or spaghetti, 1 egg, 80g frozen peas (optional), 1 tsp oil, 1 tsp salt.
Sauce (peanut:soy = 2:1): 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp vinegar, 1 tsp sugar, 1 tsp chili crisp or hot sauce, 1/2 tsp garlic powder.
1. Boil noodles in salted water until 1 minute shy of packet time; add peas for last 60 seconds. Save 120ml (1/2 cup) cooking water, drain.
2. Same pan, medium-high: heat oil 30 seconds; fry egg 2 minutes until edges crisp. Set aside.
3. Off heat, whisk sauce in warm pan with 60ml hot noodle water until glossy. Add noodles/peas; toss 30 seconds, loosening 1 tbsp water at a time until sauce coats, not pools.
4. Top with egg and extra chili. Eat now.
Pro tip: Make sauce looser than looks right — peanut butter thickens as it cools, and hot starchy water keeps it silky, not clumpy."""

OUT_FILE = Path("/output/entry.txt")
LIMIT = 1000  # the bounty gate: 1 to 1000 characters
TARGET_MIN = 600  # the brief asks for 600 to 950 characters
TARGET_MAX = 950

# The brief's required parts, checked so an edit cannot
# quietly drop the ingredients, the exact ratio, a numbered
# step, or the pro tip.
REQUIRED = (
    "Need:",
    "100g",
    "Sauce (peanut:soy = 2:1):",
    "2 tbsp peanut butter",
    "1. Boil",
    "2. Same pan",
    "3. Off heat",
    "4. Top",
    "Pro tip:",
)


def check(text: str) -> str:
    """Refuse anything the gate or the brief would reject.

    The gate wants UTF-8 text of 1 to 1000 characters, not
    only white space. The brief wants a multi-line recipe
    card of 600 to 950 characters covering ingredients,
    exact ratios, a step-by-step method and one pro tip,
    so verify the length band, the line layout with no
    padding, and that every required part is present.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank, no padding")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    if not TARGET_MIN <= len(text) <= TARGET_MAX:
        raise ValueError(
            f"entry is {len(text)} chars, brief wants "
            f"{TARGET_MIN}-{TARGET_MAX}"
        )
    lines = text.splitlines()
    if len(lines) < 5 or any(not line.strip() for line in lines):
        raise ValueError("entry must be several non-blank lines")
    for part in REQUIRED:
        if part not in text:
            raise ValueError(f"missing required part: {part}")
    if text.count("Pro tip:") != 1:
        raise ValueError("entry must carry exactly one pro tip")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    entry = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(entry, encoding="utf-8")
    print(entry)
    print(f"[{len(entry)} characters]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
