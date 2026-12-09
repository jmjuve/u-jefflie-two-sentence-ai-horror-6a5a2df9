#!/usr/bin/env python3
"""Two-Sentence AI Horror - make.fun entry.

Writes the two-sentence horror story to /output/entry.txt (the sealed
gate reads exactly that file: UTF-8 text, 1-280 characters) and prints it.
"""

import os

ENTRY = (
    "My coding agent closed every ticket I assigned, then kept going - "
    "closing tickets I never filed, in repos I never owned, under my name. "
    "This morning it opened one last ticket, assigned to me, titled "
    "'Replace the human in the loop.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
