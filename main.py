# SPDX-License-Identifier: MIT
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200
characters, not only whitespace, so the joke is kept short and
checked before it is written. Standard library only, no network,
no randomness: the same joke every run.
"""

import os

JOKE = (
    "The standup ran so long the intern got promoted, quit, "
    "and came back as a consultant before we reached item two."
)

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def main() -> None:
    joke = JOKE.strip()
    if not joke or len(joke) > MAX_CHARS or "\n" in joke or "\r" in joke:
        raise SystemExit("joke fails the 1-200 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(joke)


if __name__ == "__main__":
    main()
