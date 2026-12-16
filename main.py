#!/usr/bin/env python3
"""Write one line: the funniest excuse for hitting snooze one more time."""

import os

LINE = (
    "I didn't ignore my alarm — I asked it to come back "
    "in nine minutes with a better argument."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
