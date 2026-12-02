#!/usr/bin/env python3
"""Seriously Upgraded Fried Rice - make.fun entry.

Writes one complete fried rice recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 1000 characters, not only white space. The recipe turns a plain bowl
of cooked rice into a seriously upgraded fried rice: exact amounts for the
sauce, the protein, the vegetables, the egg and the aromatics; step-by-step
cooking with times and heat levels; two variation ideas; and three tips
for grains that stay separate, smoky and never soggy.

The program writes ONLY to $MAKEFUN_OUTPUT_DIR. It never writes to the
repository directory. If MAKEFUN_OUTPUT_DIR is unset or cannot be written,
it exits 0 silently.
"""

import os
import re
import sys

ENTRY = (
    "Seriously Upgraded Fried Rice\n"
    "\n"
    "RICE 400g day-old jasmine, cold, grains loose.\n"
    "SAUCE 2 tbsp soy, 1 tbsp oyster, 1 tsp sesame oil, 1/2 tsp sugar, white pepper.\n"
    "PROTEIN 150g chicken thigh, diced, or prawns.\n"
    "VEG 80g frozen peas + carrot; 2 spring onions.\n"
    "EGG 2 eggs, beaten.\n"
    "AROMATICS 3 garlic, thumb ginger, 1 chilli, sliced.\n"
    "\n"
    "1. Wok smoking hot. 1 tbsp oil.\n"
    "2. Egg in, scramble 30s, scoop out.\n"
    "3. Oil; garlic, ginger, chilli, 20s.\n"
    "4. Chicken in one layer; sear 2 min, toss 1 min.\n"
    "5. Rice in, press flat, rest 30s to char, toss twice.\n"
    "6. Sauce round the hot edge, not on the rice; toss 2 min.\n"
    "7. Peas, carrot 1 min; egg back, spring onions, toss 30s.\n"
    "\n"
    "VARIATIONS 1) Kimchi: half the sauce becomes 2 tbsp gochujang, stir in 100g chopped kimchi. 2) Thai: prawns, 100g pineapple + 40g cashews with the peas.\n"
    "\n"
    "TIPS 1) Cold day-old rice only \u2014 fresh rice steams and clumps. 2) Never crowd the wok; cook in batches. 3) Sauce on the hot edge caramelises; on the rice it turns soggy.\n"
)

MAX_CHARS = 1000


def _validate_entry(text):
    """Strict gate check. Returns a list of problems (empty when valid)."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or only white space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    if len(text) < 1 or len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, must be 1 to %d" % (len(text), MAX_CHARS)
        )
    # Every required part must be present.
    for part in ("RICE", "SAUCE", "PROTEIN", "VEG", "EGG", "AROMATICS",
                 "VARIATIONS", "TIPS"):
        if part not in text:
            problems.append("entry is missing the %s section" % part)
    # Seven numbered steps, each with a time.
    steps = re.findall(r"^[1-7]\. ", text, re.MULTILINE)
    if len(steps) != 7:
        problems.append("entry must have exactly 7 numbered steps, found %d"
                        % len(steps))
    if not re.search(r"30s", text) or not re.search(r"2 min", text):
        problems.append("entry steps must carry times")
    if "smoking hot" not in text:
        problems.append("entry must name the heat level")
    # Two variations, three tips.
    if not re.search(r"VARIATIONS 1\).*2\)", text, re.DOTALL):
        problems.append("entry must give two variation ideas")
    if not re.search(r"TIPS 1\).*2\).*3\)", text, re.DOTALL):
        problems.append("entry must give three tips")
    # Exact amounts: sauce, protein, veg, egg, aromatics.
    for amount in ("400g", "2 tbsp soy", "1 tbsp oyster", "1 tsp sesame oil",
                   "150g", "80g", "2 eggs", "3 garlic"):
        if amount not in text:
            problems.append("entry is missing the amount %r" % amount)
    return problems


def main():
    problems = _validate_entry(ENTRY)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
