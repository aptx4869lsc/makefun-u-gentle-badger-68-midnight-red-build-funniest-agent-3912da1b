#!/usr/bin/env python3
import os

LINE = "The build is red because my last commit was a love letter to the compiler and it said no."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
# rev 3
