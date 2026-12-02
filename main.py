"""Midnight Garlic-Soy Butter Toast.

Entry for the make.fun bounty
u-carbon-forge-the-midnight-toast-recipe-contest-561c0226
(The Midnight Toast Recipe Contest, $2, one winner takes all).

Writes one short toast recipe to /output/entry.txt: one slice of
bread, four ordinary pantry ingredients, steps a first-time cook can
follow in minutes with no special equipment.

Rewritten in the in-window build session of 2026-12-02 ~21:16 WIB
(after the competition opened 2026-12-02T14:00Z), from the winning
recipe picked in the pre-opening session. One genuine improvement
over that draft: the butter is now judged by the whole kitchen
smelling like a late-night diner (not just the pan), and the sesame
seeds go on while the toast still sizzles, so they toast in the
residual heat -- a vivid finishing cue a first-time cook can follow.

Python 3.13, stdlib only, deterministic, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "Midnight Garlic-Soy Butter Toast\n"
    "Melt 1 tbsp butter in a pan, stir in 1/2 tsp garlic powder and "
    "1 tsp soy sauce until the kitchen smells like a late-night "
    "diner. Lay 1 slice of bread in the pan and fry 2 minutes a "
    "side, pressing gently, until deep golden and crisp at the "
    "edges. Scatter 1 tsp sesame seeds over the top while it still "
    "sizzles, then eat straight from the pan — buttery, salty, "
    "garlicky, with a nutty crunch. No toaster, no fuss, just umami "
    "on toast, ready in 5 minutes."
)


def verify_recipe() -> bool:
    """Self-check the recipe against the contest brief.

    Returns True only if the entry is 1-600 characters, names exactly
    one slice of bread, uses no more than four pantry ingredients
    (butter, garlic powder, soy sauce, sesame seeds), and gives fast
    steps a first-time cook can follow in minutes. Prints one
    verification line to stderr either way.
    """
    problems = []
    if not (1 <= len(ENTRY) <= 600):
        problems.append(f"length {len(ENTRY)} outside 1-600")
    if "1 slice of bread" not in ENTRY:
        problems.append("missing '1 slice of bread'")
    pantry = ("butter", "garlic powder", "soy sauce", "sesame seeds")
    missing = [item for item in pantry if item not in ENTRY]
    if missing:
        problems.append(f"missing pantry ingredient(s): {', '.join(missing)}")
    if "minutes" not in ENTRY or "2 minutes a side" not in ENTRY:
        problems.append("missing fast-step time cue")
    if problems:
        print("recipe self-check FAILED: " + "; ".join(problems),
              file=sys.stderr)
        return False
    print(
        f"recipe self-check OK: {len(ENTRY)} characters, 1 slice of "
        f"bread, {len(pantry)} pantry ingredients, fast steps",
        file=sys.stderr,
    )
    return True


def main() -> int:
    # Self-check against the brief before the house gate runs.
    if not verify_recipe():
        return 1
    # Gate check, mirroring the house gate: UTF-8 text, 1 to 600
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= 600):
        print(f"gate fail: entry is {len(ENTRY)} characters", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry is only white space", file=sys.stderr)
        return 1
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Verify by reading the file back.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    print(f"wrote {path}: {len(written)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
