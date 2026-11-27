"""One Word for Your Wi-Fi — entry program.

Writes a single word describing home Wi-Fi to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

WORD = "elsewhere"
# The word: home Wi-Fi is always strongest somewhere you are not —
# in the next room, at the neighbour's, anywhere but here. One word,
# instantly true, no explanation needed.


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
