"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
Stdlib-only, deterministic, no network, no randomness.
"""

import os

LINE = (
    "The style guide said variable names must be consistent, "
    "so I renamed them all data2. It never said they had to be different."
)


def main() -> None:
    base = os.path.dirname(os.path.abspath(__file__))
    _ = base  # entry lives next to this file; output goes to /output
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
