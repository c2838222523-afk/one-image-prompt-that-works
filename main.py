"""One image prompt that always works (make.fun entry).

Writes a single universal image-generation prompt to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# v1 draft: subject + action + place, warm light, camera, detail, color.
PROMPT = (
    "One subject, one vivid action, one specific place, warm sunset "
    "light, close-up, shallow depth, detailed texture, cinematic color"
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
