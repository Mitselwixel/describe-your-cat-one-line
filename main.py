#!/usr/bin/env python3
"""Write the one-line cat description entry to entry.txt."""

import os

ENTRY = (
    "Miso, a cross-eyed calico with one orange sock, nightly drags my left "
    "slipper to her water bowl, dunks it like tea, then stares until I "
    "apologize for owning feet she never approved."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
