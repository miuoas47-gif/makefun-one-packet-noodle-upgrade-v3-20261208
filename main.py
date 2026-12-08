#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single vivid sentence (1-180 characters) naming the one upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = (
    "Bloom the seasoning packet in hot oil with crushed garlic until it "
    "crackles and darkens, then add the water \u2014 the broth turns "
    "glossy, smoky, rich as a night-market stall\u2019s."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
