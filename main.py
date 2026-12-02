#!/usr/bin/env python3
"""Write the competition artifact deterministically.

The recipe lives in entry.txt next to this file. We copy its exact bytes to
<output>/entry.txt, so every run emits identical output. Output dir is
$MAKEFUN_OUTPUT_DIR when set, else /output. Python 3, stdlib only.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # Read the source as bytes and write them unchanged -> byte-for-byte stable.
    with open(os.path.join(HERE, "entry.txt"), "rb") as f:
        data = f.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
