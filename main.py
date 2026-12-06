#!/usr/bin/env python3
"""Write the one-line roast entry to /output/entry.txt (fallback ./entry.txt)."""

import os

LINE = "Agent autonomy means it makes the mess at machine speed, then leaves you to clean it up at human speed."


def main() -> None:
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
    assert "\n" not in LINE, "entry must be a single line"

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        target = "./entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
