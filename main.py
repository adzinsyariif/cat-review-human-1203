"""Entry for One Line Only: Your Cat's Honest Review of You.

Writes the final one-line cat review to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), as UTF-8 with no trailing newline.
"""

import os

ENTRY_TEXT = "Chin scratches: five stars. Calling the red dot 'exercise' and never letting me catch it: a formal complaint."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
