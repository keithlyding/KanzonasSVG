"""Snap shapes' quick no (1.5.14): snap_ellipse refined every outline, ten passes over all its
points, before checking whether it was near an ellipse at all (a third of tracing a noisy picture
in 256 stacked Brightness steps); it now says no first when a point is far off its first fit or
the area is far from it. The outlines must be the same: tests/snap_exact.cpp runs random outlines
(ellipses near the tolerance on either side, parts of them, squarish circles, polygons, noise)
through core/src/snap.h and the copy from before (tests/snap_reference.h), bit for bit.
Needs a C++ compiler (skipped without one; the Linux build has one)."""

import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestSnapExact(unittest.TestCase):
    def test_same_outlines_as_before(self):
        cxx = shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
        if cxx is None:
            self.skipTest("no C++ compiler")
        with tempfile.TemporaryDirectory() as d:
            exe = os.path.join(d, "snap_exact")
            subprocess.run([cxx, "-O2", "-std=c++17", "-I" + os.path.join(ROOT, "core", "src"),
                            "-I" + os.path.join(ROOT, "tests"), os.path.join(ROOT, "tests", "snap_exact.cpp"),
                            "-o", exe], check=True)
            for seed in ("1", "7"):
                r = subprocess.run([exe, seed, "30000"], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("; 0 different", r.stdout)
                ellipses = int(r.stdout.split(" became ellipses")[0].split()[-1])
                self.assertGreater(ellipses, 1000, "the run hardly reached the ellipse case: " + r.stdout)


if __name__ == "__main__":
    unittest.main()
