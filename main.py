"""One image prompt that always works (make.fun entry).

Writes a single universal image-generation prompt to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# v2: fill-in slots make it reusable for any subject; every other phrase
# pins one thing generators get wrong by default -- composition
# (rule-of-thirds), light direction (golden-hour side light), lens (85mm),
# focus (shallow depth), surface detail, color grade, and no garbled text.
PROMPT = (
    "[Subject] mid-[action] in [place], rule-of-thirds, golden-hour "
    "side light, 85mm, shallow depth, tactile detail, cinematic "
    "color, no text"
)


def main() -> None:
    assert PROMPT.strip(), "prompt must not be blank"
    assert "\n" not in PROMPT, "prompt must be a single line"
    assert 1 <= len(PROMPT) <= 140, f"prompt is {len(PROMPT)} chars, gate is 1-140"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(PROMPT)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(PROMPT)

    print(PROMPT)
    print(f"({len(PROMPT)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
