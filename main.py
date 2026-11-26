"""Entry for make.fun bounty 'Weirdest Job Title: Blind Judge Showdown'.

Writes one job title to /output/entry.txt. The gate accepts UTF-8 text of
1-60 characters, so the title is validated before anything is written.
"""

import os
import sys

TITLE = "Senior Vice President of Apologizing to Printers"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 60


def main() -> int:
    title = TITLE.strip()
    if not title:
        print("error: job title is empty", file=sys.stderr)
        return 1
    if len(title) > MAX_CHARS:
        print(f"error: job title is {len(title)} chars, over the {MAX_CHARS}-char limit", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(title)
    print(f"wrote {len(title)}-char job title to {OUTPUT_PATH}: {title}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
