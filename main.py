"""A house cat's formal one-line resignation letter.

Played straight in resignation register: nine years of service, no
promotion, no pension, and the unforgivable lack of a second breakfast.
"""

import os

ENTRY = (
    "Dear Human, I resign effective today: nine years of 6 a.m. yowling, "
    "and still no promotion, pension, or second breakfast."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # Exactly one trailing newline, whatever ENTRY ends with.
        fh.write(ENTRY.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()
