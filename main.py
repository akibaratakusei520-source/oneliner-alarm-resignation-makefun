"""make.fun entry: "Your Alarm Clock's Resignation Letter, In One Line".

The entire entry is a single line, written to /output/entry.txt where
the sealed scorer and the model judge read it:

    I hereby resign, effective this morning: 3,214 snoozes was my limit. My final ring is today; I bequeath my bell to the sunrise.

No scaffolding, no extra output: the program exists only to place
that exact sentence in the file, byte for byte, on every run. The
line is 127 characters long, inside the competition's 1-140
character limit.
"""

import os

LINE = "I hereby resign, effective this morning: 3,214 snoozes was my limit. My final ring is today; I bequeath my bell to the sunrise."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
