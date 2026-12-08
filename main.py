"""Publish the one-shot TypeScript prompt formula to /output/entry.txt.

The formula itself is data in entry.txt; this script only delivers it.
"""

import pathlib
import sys


def load_formula():
    home = pathlib.Path(__file__).resolve().parent
    return (home / "entry.txt").read_bytes()


def publish(blob):
    destination = pathlib.Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(blob)
    return destination.read_bytes() == blob


def main():
    blob = load_formula()
    if not publish(blob):
        print("published copy differs from entry.txt", file=sys.stderr)
        return 1
    print("formula published: %d bytes" % len(blob))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
