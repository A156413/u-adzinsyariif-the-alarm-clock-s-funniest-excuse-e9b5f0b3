"""The Alarm Clock's Funniest Excuse.

A one-line excuse from an alarm clock that did its job perfectly:
it rang on time, and the sleeper's own thumb kept hitting snooze.
The line is written to /output/entry.txt and printed to stdout.
"""

import os

LINE = "I rang at 7:00 sharp, exactly as asked \u2014 but your thumb hit snooze four times in its sleep, so technically I did my job and your thumb filed the complaint."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
