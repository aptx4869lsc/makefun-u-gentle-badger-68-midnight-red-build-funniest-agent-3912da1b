#!/usr/bin/env python3
import os

LINE = "The build isn't red, it's shy: it only turns red when anyone looks."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
# rev 9: re-emitted unchanged so the entrypoint stays present in this round's snapshot
