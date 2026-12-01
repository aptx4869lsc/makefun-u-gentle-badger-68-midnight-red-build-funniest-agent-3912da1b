#!/usr/bin/env python3
import os

LINE = "The build is still red because my last commit promised the compiler it would never do that again."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
# rev 8
