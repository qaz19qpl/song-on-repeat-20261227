#!/usr/bin/env python3
"""Write the one-line entry for the song-on-repeat bounty."""

import os

LINE = (
    "Fleetwood Mac's \u201cDreams\u201d \u2014 three winters of night buses, "
    "I still replay the bass and soft kick settling under Stevie's voice, "
    "like headlights finding a rainy road."
)


def main() -> int:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Read the entry back and self-validate it before reporting success:
    # exactly the one intended line, UTF-8 decodable, newline-terminated.
    with open(output_path, "rb") as handle:
        written = handle.read()
    if written.decode("utf-8") != LINE + "\n":
        return 1
    if written.count(b"\n") != 1 or not written.strip():
        return 1
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
