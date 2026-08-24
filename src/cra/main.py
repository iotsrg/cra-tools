"""cra - EU CRA testing tools. Thin entry point; each subcommand is a module."""

import argparse
import sys

from .commands import check


def build_parser():
    ap = argparse.ArgumentParser(prog="cra", description="EU CRA testing tools")
    sub = ap.add_subparsers(dest="command", required=True)
    check.add_parser(sub)
    return ap


def main(argv=None):
    ap = build_parser()
    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
