#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the expired-session notice,
rewritten so the punchline lands on the final words.

The joke: the session died mid-sentence, and autosave — the one thing
supposed to save you from exactly this — was on break too. The sting is
the last three words: the work is not coming back, you rebuild it from
memory.
"""

import os

LINE = (
    "Your session expired mid-sentence; autosave was on break too. "
    "Please log in again and retype the last three hours from memory."
)


def main() -> None:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
