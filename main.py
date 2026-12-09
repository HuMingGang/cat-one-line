"""Describe Your Cat in One Line entry.

Writes a single specific line about the cat to /output/entry.txt.
The line is one sentence, 162 characters: the 4 a.m. wake-up,
the stolen chair, and the plant already on the floor.
"""
import os

LINE = (
    "My orange tabby wakes me at 4 a.m. by sitting on my chest, "
    "then steals my chair the second I stand up and naps in it "
    "like rent is due, plant already on the floor."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
