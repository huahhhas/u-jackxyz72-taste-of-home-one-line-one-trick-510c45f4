"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: Grandma's chicken
congee and the frozen-rice trick that makes it taste like home.
Stdlib only, deterministic; ENTRY_OUTPUT overrides the output path.
"""

import os

ENTRY = (
    "Grandma's chicken congee: freeze the washed rice overnight so the "
    "grains burst into silk in 20 minutes — ginger steam fogs my glasses, "
    "and she still asks if I'm 'too thin' between spoonfuls."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
