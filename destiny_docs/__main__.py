"""Build and verify the original Destiny reference and the current migration guide."""
import argparse
import json
from pathlib import Path
import sys

from .inventory import DOCS, ROOT
from .pipeline import check, generate, validate_saved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("build", "check", "validate"))
    parser.add_argument("--output", type=Path, default=ROOT / "build/destiny-docs")
    parser.add_argument("--doxygen", type=Path, help="Official Doxygen 1.18.0 executable")
    args = parser.parse_args()
    try:
        if args.command == "build":
            report = generate(args.output, DOCS, args.doxygen)
        elif args.command == "check":
            report = check(args.output, args.doxygen)
        else:
            report = validate_saved(DOCS, args.output / "html", args.doxygen)
    except (ValueError, OSError) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
