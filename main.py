#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty — make.fun entry
program.

Writes the entry text (one short recipe for a single Indonesian dish,
written for a home cook; at most 1000 characters) to the grader's
output directory.

Judge brief (published with the bounty, competition.yaml): a cookbook
editor who has spent years testing Indonesian home cooking compares
recipes two at a time, most important first — (1) a concrete
Indonesian food recipe with its ingredients and amounts and clear
steps; anything vague or off the subject loses; (2) feels authentically
Indonesian: the ingredients, aromatics, technique and seasoning belong
to the dish and the region it comes from, with no shortcut that changes
what the dish is; (3) clear enough to cook from: amounts, timings,
heat levels and doneness cues leave a first-time cook nothing to guess
at; (4) makes the dish desirable: a line or two of aroma, texture and
taste that has the reader hungry for this specific plate; (5) keeps its
promise of one dish from first line to last, with every ingredient and
step earning its place. A recipe that reads like a list of instructions
with no taste to it is weaker than one that cooks well and sounds like
food. Length for its own sake does not count.

Board lesson (learned 6 Dec 23:42 WITA from the Out of Office, Last
Slice and Green Checks leaderboards): the entries that beat ours
share three traits — (1) ONE concrete, specific detail does all the
work; (2) the point is delivered BY the detail itself, never an
abstract label; (3) tight scenes anchored by a number or time. Applied
here: the recipe names concrete amounts and cues — cold rice, 1
minute until fragrant, grains separate and smoky — instead of vague
"cook until done".

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 1000 characters.
"""

import os
import stat

ENTRY_TEXT = (
    "NASI GORENG KAMPUNG (serves 2).\n"
    "Rice: 2 cups cold cooked rice, 3 shallots, 2 garlic cloves, 2 red chillies, 1 tsp shrimp paste, 1 tbsp kecap manis, 1 tsp soy sauce, 1 egg, spring onion, cucumber, kerupuk.\n"
    "1) Pound shallots, garlic, chillies and shrimp paste into a rough paste.\n"
    "2) Fry paste in 2 tbsp hot oil on medium-high until fragrant, 1 minute.\n"
    "3) Add rice, toss 2 minutes until grains separate and smell smoky.\n"
    "4) Stir in kecap manis and soy sauce; fry 1 more minute.\n"
    "5) Push rice aside, fry the egg, then fold it through.\n"
    "Serve on a warm plate with sliced cucumber, spring onion and kerupuk; the rice should be glossy, smoky and faintly sweet, with crisp egg edges.\n"
)


def main() -> int:
    text = ENTRY_TEXT.strip()
    if len(text) > 1000:
        raise ValueError("entry text is %d characters, over the 1000 limit" % len(text))

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text + "\n":
            raise ValueError("entry.txt did not read back as written")
    if os.path.getsize(path) != len((text + "\n").encode("utf-8")):
        raise ValueError("entry.txt size mismatch after write")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify the grader can read it: the world-readable bit must be set.
    if not os.stat(path).st_mode & stat.S_IROTH:
        raise ValueError("entry.txt is not world-readable")
    # The grader expects exactly mode 0644: readable by everyone, writable by the owner only.
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
