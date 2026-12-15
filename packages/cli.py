"""Local CLI for the experimental Markdown subset."""
import argparse
import sys
from pathlib import Path
from packages.mdcore import render

MAX_BYTES = 1_000_000

def main(argv=None):
    parser = argparse.ArgumentParser(description="Render experimental Markdown subset")
    parser.add_argument("source", type=Path)
    args = parser.parse_args(argv)
    try:
        with args.source.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("input exceeds 1000000 bytes")
        print(render(raw.decode("utf-8")))
    except (OSError, UnicodeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
