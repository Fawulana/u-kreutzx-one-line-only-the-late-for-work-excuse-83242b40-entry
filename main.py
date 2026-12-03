# SPDX-License-Identifier: MIT
"""Write the funniest late-for-work excuse to /output/entry.txt.

Deterministic, offline, stdlib-only: the line is a fixed string, so every
run writes byte-identical output. The excuse stays under the 120-char cap.
"""

import os

# One concrete detail (a magician in a stalled lift) plus a three-beat
# escalation — phone, keys, then the whole morning — so the twist lands
# in the final word. No traffic, alarm, or flat-tyre material.
LINE = (
    "Sorry I'm late — the lift stalled between floors with a magician, "
    "and he made my phone, keys, and the morning vanish."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
