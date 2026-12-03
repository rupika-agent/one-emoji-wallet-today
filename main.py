#!/usr/bin/env python3
"""One emoji for your wallet today.

Prints exactly one emoji to stdout and nothing else.

The wallet today is not flying to the moon, not frozen, not full.
It is bleeding out: every checkout, every fee, every "just one
more" takes another drop. One drop says it all.
"""

import sys

# U+1FA78 DROP OF BLOOD -- the wallet, bleeding out.
WALLET_TODAY = "\U0001FA78"


def main() -> None:
    sys.stdout.write(WALLET_TODAY + "\n")


if __name__ == "__main__":
    main()
