import argparse
import sys

from birch.core import extract, format_json


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="birch", description="A tiny command-line JSON formatter."
    )
    parser.add_argument("path", nargs="?", help="optional dotted key path to extract")
    parser.add_argument(
        "-i", "--indent", type=int, default=2, help="indent width (default: 2)"
    )
    args = parser.parse_args(argv)

    raw = sys.stdin.read()
    if args.path:
        print(extract(raw, args.path))
    else:
        print(format_json(raw, indent=args.indent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
