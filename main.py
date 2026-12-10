"""Agents vs Humans: one sentence on who ships better apps.

Writes the entry sentence to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to the current directory when the variable is unset).
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than "
    "humans, because they won't ship one app for everyone — they'll "
    "quietly reshape it nightly around how each person actually lives, "
    "and no human team can afford to care about you that specifically."
)


def main() -> None:
    # The scorer's working directory may be read-only, so always honour
    # MAKEFUN_OUTPUT_DIR when the harness provides it.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
