#!/usr/bin/env python3
import os

LINE = "It's not a failing build, it's a very committed build: it keeps saying no until the tests learn to read."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
