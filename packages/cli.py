"""Local CLI; legacy output stays the default for compatibility."""
import argparse
import json
import sys
from pathlib import Path
from packages.mdcore import render

MAX_BYTES = 1_000_000

def main(argv=None):
    parser = argparse.ArgumentParser(description="Render or lint Markdown")
    parser.add_argument("source", type=Path)
    parser.add_argument("--mode", choices=("legacy", "commonmark", "gfm"), default="legacy")
    parser.add_argument("--lint", action="store_true", help="Report heading-level warnings as JSON")
    args = parser.parse_args(argv)
    try:
        with args.source.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("input exceeds 1000000 bytes")
        source = raw.decode("utf-8")
        if args.lint:
            from packages.standards import validate
            warnings = validate(source, "gfm" if args.mode == "legacy" else args.mode)
            print(json.dumps(warnings, ensure_ascii=False))
            return 1 if warnings else 0
        if args.mode == "legacy":
            print(render(source))
        else:
            from packages.standards import render as render_standard
            print(render_standard(source, args.mode), end="")
    except (OSError, UnicodeError, ValueError, ImportError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
