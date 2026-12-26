"""Hamster vs. Croissant: copy the wordless picture to /output."""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    assert os.path.getsize(src) <= 1_048_576  # gate: at most 1 MiB, 1024x1024
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
