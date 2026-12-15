"""Copy the Kanzonas update schedule in from Kanzonas-Site, the single source of truth for it.

    python tools/update_schedule_source.py COMMIT [--sha256 DIGEST]

Downloads updates/update_schedule.py (when the app checks for updates by itself: the first
start of the day and 8 AM; updates/SPEC.md) at that Kanzonas-Site commit, writes it to
kanzonassvg/update_schedule.py byte for byte, and records the repository, commit, path and
SHA-256 in assets/UPDATES_SOURCE.txt (tests/test_update_source.py fails if the copy doesn't
match the record). With --sha256, it stops without writing anything if the file downloaded has
another one. Run it on a branch, when the standard changes; the program never downloads it.
"""

import argparse
import hashlib
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "keithlyding/Kanzonas-Site"
SOURCE = "updates/update_schedule.py"
TARGET = "kanzonassvg/update_schedule.py"
RECORD = "assets/UPDATES_SOURCE.txt"


def record_text(commit, digest, version):
    return ("# When KanzonasSVG checks for updates by itself is the Kanzonas apps' shared standard,\n"
            "# kept in Kanzonas-Site (updates/SPEC.md), the single source of truth for it. Don't edit\n"
            "# %s here: change it there, then run tools/update_schedule_source.py with\n"
            "# the new commit (tests/test_update_source.py checks the copy against this record).\n"
            "repo: https://github.com/%s\n"
            "commit: %s\n"
            "schedule version: %s\n"
            "%s: %s sha256 %s\n" % (TARGET, REPO, commit, version, TARGET, SOURCE, digest))


def main(argv=None):
    p = argparse.ArgumentParser(description="Copy the Kanzonas update schedule in from Kanzonas-Site.")
    p.add_argument("commit", help="the Kanzonas-Site commit (all 40 characters)")
    p.add_argument("--sha256", help="the SHA-256 the file must have")
    args = p.parse_args(argv)
    if not re.fullmatch(r"[0-9a-f]{40}", args.commit):
        p.error("give the whole commit id (40 hexadecimal characters)")
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (REPO, args.commit, SOURCE)
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read()
    digest = hashlib.sha256(data).hexdigest()
    if args.sha256 and digest != args.sha256.lower():
        sys.stderr.write("%s at %s has SHA-256 %s, not %s: nothing written\n"
                         % (SOURCE, args.commit, digest, args.sha256))
        return 1
    m = re.search(rb'^SCHEDULE_VERSION = "([^"]+)"', data, re.M)
    if not m:
        sys.stderr.write("%s at %s has no SCHEDULE_VERSION: nothing written\n" % (SOURCE, args.commit))
        return 1
    version = m.group(1).decode("ascii")
    with open(os.path.join(ROOT, TARGET), "wb") as f:
        f.write(data)
    with open(os.path.join(ROOT, RECORD), "w", encoding="utf-8", newline="\n") as f:
        f.write(record_text(args.commit, digest, version))
    sys.stdout.write("%s: schedule %s from %s (sha256 %s)\n" % (TARGET, version, args.commit, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
