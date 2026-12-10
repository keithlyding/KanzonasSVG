"""Copy the Kanzonas help window in from Kanzonas-Site, the single source of truth for it.

    python tools/update_help.py COMMIT [--sha256 DIGEST]

Downloads help/help_window.py at that Kanzonas-Site commit, writes it to
kanzonassvg/help_window.py byte for byte, and records the repository, commit, path and SHA-256
in assets/HELP_SOURCE.txt (tests/test_help_source.py fails if the copy doesn't match the
record). With --sha256, it stops without writing anything if the file downloaded has another
one (the site session sends the digest with each new version). Run it on a branch, when the
template changes; the program never downloads it.
"""

import argparse
import hashlib
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "keithlyding/Kanzonas-Site"
SOURCE = "help/help_window.py"
TARGET = "kanzonassvg/help_window.py"
RECORD = "assets/HELP_SOURCE.txt"


def record_text(commit, digest, version):
    return ("# KanzonasSVG's help window (Help > User manual, F1) is the Kanzonas help template,\n"
            "# kept in Kanzonas-Site (help/), the single source of truth for it. Don't edit\n"
            "# %s here: change it there, then run tools/update_help.py with the new commit\n"
            "# (tests/test_help_source.py checks the copy against this record).\n"
            "repo: https://github.com/%s\n"
            "commit: %s\n"
            "template version: %s\n"
            "%s: %s sha256 %s\n" % (TARGET, REPO, commit, version, TARGET, SOURCE, digest))


def main(argv=None):
    p = argparse.ArgumentParser(description="Copy the Kanzonas help window in from Kanzonas-Site.")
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
    m = re.search(rb'^TEMPLATE_VERSION = "([^"]+)"', data, re.M)
    if not m:
        sys.stderr.write("%s at %s has no TEMPLATE_VERSION: nothing written\n" % (SOURCE, args.commit))
        return 1
    version = m.group(1).decode("ascii")
    with open(os.path.join(ROOT, TARGET), "wb") as f:
        f.write(data)
    with open(os.path.join(ROOT, RECORD), "w", encoding="utf-8", newline="\n") as f:
        f.write(record_text(args.commit, digest, version))
    sys.stdout.write("%s: template %s from %s (sha256 %s)\n" % (TARGET, version, args.commit, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
