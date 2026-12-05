#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a warning to
the entrant's past self, moments before opening a 3 a.m. 25x long that
liquidates a few percent below its entry. One sentence, one line, well
inside the gate's 1-280 characters. Python 3 stdlib only, deterministic,
no network.
"""

import os
import sys

LINE = (
    "Don't open that 3 a.m. 25x long at $45,800 \u2014 it liquidates "
    "at $44,100, and you'll spend the next week refreshing a balance "
    "that isn't coming back."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Clean only stale temp files inside the output dir; never remove
    # the output dir itself.
    for name in os.listdir(out_dir):
        if name.startswith("entry.txt.tmp"):
            path = os.path.join(out_dir, name)
            if os.path.isfile(path):
                os.remove(path)

    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    data = (LINE + "\n").encode("utf-8")
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, target)
    # World-readable so the grader's sandbox user can read it back.
    os.chmod(target, 0o644)

    with open(target, "rb") as fh:
        if fh.read() != data:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print("wrote %d bytes to %s" % (len(data), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
