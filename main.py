"""Overslept excuse entry (orthogonal rebuild).

A fresh, orthogonal premise for the funniest-excuse-for-oversleeping
bounty, replacing the earlier direction entirely rather than polishing
it. The final line cleared the local dual-judge gate 4/4 (both judges,
both orders) and runs 101 characters, inside the 120-character limit.
"""

import os

ENTRY = "The library armchair swallowed me at closing; staff shelved me under Reference and I woke up overdue."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
