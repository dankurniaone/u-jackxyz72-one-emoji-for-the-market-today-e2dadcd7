"""One emoji for the market today.

The market crashed to $41,541 on a quantum warning, $3.7B liquidated,
then bounced just enough to lure dip-buyers in. The bounce was the trap.
This program writes exactly one emoji and nothing else.
"""

import os

EMOJI = "\U0001faa4"  # mouse trap


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Read back and confirm the file holds exactly one emoji, nothing else.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        raise ValueError("entry.txt must hold exactly one emoji")


if __name__ == "__main__":
    main()
