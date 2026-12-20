#!/usr/bin/env python3
"""Entry for the make.fun bounty "World's Worst Guard Dog: The Snack Heist".

The picture is a generated image shipped openly in this repository as
guard-dog.jpg: a proud golden retriever guard dog in a security cap
cheerfully pushing a shopping cart full of snacks, with a delighted
chubby orange cat thief riding on top holding a cookie jar.

This program copies that shipped JPEG, byte for byte, to
/output/entry.png (or to $MAKEFUN_OUTPUT_DIR/entry.png when the
environment variable is set). Pure standard library, no network,
no randomness: repeated runs produce identical output.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "guard-dog.jpg"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir) / "entry.png"
    else:
        destination = Path("/output/entry.png")

    destination.parent.mkdir(parents=True, exist_ok=True)
    # Copy the shipped picture unchanged so the entry the judge sees is
    # exactly the generated image declared in the README.
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
