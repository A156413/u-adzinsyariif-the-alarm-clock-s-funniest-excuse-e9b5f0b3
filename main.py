"""The Alarm Clock's Funniest Excuse.

A one-line excuse from an alarm clock that did its job perfectly:
it rang on time, and the sleeper's own thumb kept hitting snooze.

Running ``python3 main.py`` writes the entry line to ``/output/entry.txt``
(overridable with the ``OUTPUT_PATH`` environment variable) and prints the
same line to stdout. After writing, the program reads the
file back and verifies it matches the entry line exactly, exiting with a
non-zero status if the check fails, so a bad or truncated write can never
pass silently.
"""

import os
import sys

LINE = "I rang at 7:00 sharp, exactly as asked \u2014 but your thumb hit snooze four times in its sleep, so technically I did my job and your thumb filed the complaint."
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as entry_file:
        written = entry_file.read()
    if written != LINE + "\n":
        print("error: output does not match the entry line", file=sys.stderr)
        raise SystemExit(1)
    print(LINE)


if __name__ == "__main__":
    main()
