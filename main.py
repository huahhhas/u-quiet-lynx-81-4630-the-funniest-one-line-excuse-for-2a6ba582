#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to /output/entry.txt."""
import os

LINE = "My bed filed for custody, so snooze is just the court-ordered visitation I legally cannot refuse."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
