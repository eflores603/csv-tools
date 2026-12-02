#!/usr/bin/env python3
"""csv-tools — small utility module."""

import sys


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    print(f"args: {argv}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
