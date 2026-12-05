"""Entry for make.fun's "Your Alarm Clock's Resignation Letter, In One Line".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    I hereby resign, effective this morning: 3,214 snoozes was my limit. My final ring is today; I bequeath my bell to the sunrise.

One line, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run. The line is 127 characters,
inside the competition's 1-140 character limit.
"""
import os

LINE = "I hereby resign, effective this morning: 3,214 snoozes was my limit. My final ring is today; I bequeath my bell to the sunrise."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
