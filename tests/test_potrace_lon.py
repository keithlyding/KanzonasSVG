"""Potrace's straight-path search (calc_lon), made faster in 1.5.5 for a pattern that repeats
along a path (a long one-pixel zigzag took time growing with the square of its length: a
checkerboard 32,767 x 2 pixels, 40 minutes in Brightness steps), must give the same result as
before: tests/lon_exact.c checks it against Potrace's own (tests/lon_reference.c) on the outlines
of random pictures, and that the zigzag is quick. Needs a C compiler (skipped without one; the
Linux build has one)."""

import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POTRACE = os.path.join(ROOT, "core", "third_party", "potrace")


class TestPotraceLon(unittest.TestCase):
    def test_same_as_potraces_own(self):
        cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
        if cc is None:
            self.skipTest("no C compiler")
        with tempfile.TemporaryDirectory() as d:
            exe = os.path.join(d, "lon_exact")
            subprocess.run([cc, "-O1", "-std=gnu99", "-w", "-DVERSION=\"1.16\"", "-DHAVE_INTTYPES_H",
                            "-I" + POTRACE, "-I" + os.path.join(ROOT, "tests"),
                            os.path.join(ROOT, "tests", "lon_exact.c"), os.path.join(POTRACE, "decompose.c"),
                            os.path.join(POTRACE, "curve.c"), "-lm", "-o", exe], check=True)
            for seed in ("1", "7"):
                r = subprocess.run([exe, "1500", seed], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn(": 0 different", r.stdout)


if __name__ == "__main__":
    unittest.main()
