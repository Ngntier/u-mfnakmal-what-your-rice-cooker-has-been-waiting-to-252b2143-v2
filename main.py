"""Entry for the make.fun bounty "What Your Rice Cooker Has Been Waiting to Say".

Writes one line, in the voice of a rice cooker that has sat on the kitchen
counter for years and finally gets to speak, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Stdlib only; deterministic.

The line is built as a patient-machine complaint with the punchline saved
for the last few words: seven years of perfect rice, one specific habit
(lifting the lid to check rice that was already done), and a dry shrug.
"""

import os

# Joke structure: seven-year setup (loyal service), toast contrast (the
# owner's own failure), then the lid-check punchline — the one habit that
# finally makes the cooker speak.
LINE = (
    "Seven years I've cooked your rice perfectly while you burned the toast "
    "\u2014 and you still lift my lid to check."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
