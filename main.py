"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""

import os

ENTRY = (
    "Grandma's beef rendang: toast grated coconut until dark as strong "
    "coffee and pound it in last — steam rises off the glossy, "
    "smoky-sweet sauce, and Dad calls it 'almost hers', mouth full."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
