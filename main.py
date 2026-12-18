#!/usr/bin/env python3
"""Your Wi-Fi router finally confesses.

One sentence, understood in two seconds. The
router dies at the worst moment every night,
so the confession is a grudge with a schedule:
after carrying every device in the house all
day, it takes its one break during the film's
final scene, on purpose.
"""

import os

LIMIT = 280  # gate cap for this bounty
CONFESSION = (
    "I don't die at random; after carrying 47 devices all day,",
    "I take my one break during your film's final scene.",
)


def text():
    line = " ".join(CONFESSION)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
