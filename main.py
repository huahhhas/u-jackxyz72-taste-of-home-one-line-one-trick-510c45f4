"""Taste of Home: one line, one trick. Writes the entry line."""
import os

LINE = (
    "Grandma's chicken congee trick: freeze washed rice overnight so grains "
    "burst into silk in 20 minutes — ginger steam fogs my glasses while she "
    "asks, between spoonfuls, if I'm 'too thin'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
