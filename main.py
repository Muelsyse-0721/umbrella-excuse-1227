"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "You aimed me into the gust at 45 degrees, sprinted in dress "
    "shoes, late for an interview, and expected eight six-dollar "
    "ribs to out-argue "
    "physics, so I folded into the puddle and kept my dignity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
