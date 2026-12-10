"""The help window is the Kanzonas help template, copied in unchanged from Kanzonas-Site
(assets/HELP_SOURCE.txt records it; tools/update_help.py copies it)."""

import hashlib
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestHelpSource(unittest.TestCase):
    def test_the_help_window_matches_the_record(self):
        with open(os.path.join(ROOT, "assets", "HELP_SOURCE.txt"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn("repo: https://github.com/keithlyding/Kanzonas-Site\n", text)
        self.assertRegex(text, r"(?m)^commit: [0-9a-f]{40}$")
        found = re.findall(r"^([\w./-]+): help/help_window\.py sha256 ([0-9a-f]{64})$", text, re.M)
        self.assertEqual([p for p, _ in found], ["kanzonassvg/help_window.py"])
        with open(os.path.join(ROOT, "kanzonassvg", "help_window.py"), "rb") as f:
            data = f.read()
        self.assertEqual(hashlib.sha256(data).hexdigest(), found[0][1],
                         "kanzonassvg/help_window.py isn't the file from Kanzonas-Site: change it "
                         "there, then run tools/update_help.py")
        version = re.search(rb'^TEMPLATE_VERSION = "([^"]+)"', data, re.M).group(1).decode()
        self.assertIn("template version: %s\n" % version, text)


if __name__ == "__main__":
    unittest.main()
