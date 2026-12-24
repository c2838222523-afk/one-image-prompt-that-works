"""One image prompt that always works (make.fun entry, v2).

Revision notes: v1 was a single 136-character template line, but the
contest asks for TWO lines totalling at most 140 characters: line 1
a reusable prompt, line 2 the one concrete visual detail it forces.
v1 had no second line and forced no specific detail, so it failed
judge criteria 2 and 3 outright. v2 shortens the prompt, drops the
generic polish words, and forces one believable detail that fits
almost any scene: dust drifting in side light.
"""

import os

PROMPT = (
    "[Subject] mid-[action] in a lived-in [place], side light, 85mm, "
    "shallow depth, dust in the light, no text"
)
DETAIL = "dust drifting in the side light"
ENTRY = PROMPT + "\n" + DETAIL


def main() -> None:
    assert PROMPT.strip() and DETAIL.strip(), "both lines must be non-blank"
    assert ENTRY.count("\n") == 1, "entry must be exactly two lines"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
