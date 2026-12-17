"""Self-Incriminating Bug Lines entry.

Writes one subject line for a bug report whose reporter plainly caused
the problem: a doorbell camera that can only film a wall, because its
owner pointed it the wrong way on purpose. The blunder is visible in
the line itself and the turn lands on the final word.
"""

import os


# The chosen line, picked over a calendar sick-day invite and a
# scheduled 9am email: this one is the most visual, the freshest
# detail, and it reads in a single breath.
LINE = "Bug: doorbell camera films only a blank wall since I pointed it inward for privacy"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
