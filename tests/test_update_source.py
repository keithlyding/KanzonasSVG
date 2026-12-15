"""When KanzonasSVG checks for updates by itself is the Kanzonas apps' shared standard, copied in
unchanged from Kanzonas-Site (assets/UPDATES_SOURCE.txt records it; tools/update_schedule_source.py
copies it)."""

import hashlib
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestUpdateSource(unittest.TestCase):
    def test_the_update_schedule_matches_the_record(self):
        with open(os.path.join(ROOT, "assets", "UPDATES_SOURCE.txt"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn("repo: https://github.com/keithlyding/Kanzonas-Site\n", text)
        self.assertRegex(text, r"(?m)^commit: [0-9a-f]{40}$")
        found = re.findall(r"^([\w./-]+): updates/update_schedule\.py sha256 ([0-9a-f]{64})$", text, re.M)
        self.assertEqual([p for p, _ in found], ["kanzonassvg/update_schedule.py"])
        with open(os.path.join(ROOT, "kanzonassvg", "update_schedule.py"), "rb") as f:
            data = f.read()
        self.assertEqual(hashlib.sha256(data).hexdigest(), found[0][1],
                         "kanzonassvg/update_schedule.py isn't the file from Kanzonas-Site: change it "
                         "there, then run tools/update_schedule_source.py")
        version = re.search(rb'^SCHEDULE_VERSION = "([^"]+)"', data, re.M).group(1).decode()
        self.assertIn("schedule version: %s\n" % version, text)


if __name__ == "__main__":
    unittest.main()
