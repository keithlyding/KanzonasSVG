"""Potrace's path inversion (xor_path), made faster in 1.5.13: inverted row by row
(xor_path_rows), where each step of a path was inverted out to the path's left edge, time growing
with the square of a long path's width (a 32,767 x 2 checkerboard: 25 ms a layer, a quarter of
tracing it in Brightness steps). It must invert exactly the same pixels: tests/xor_exact.c checks
it against Potrace's own (tests/xor_reference.c) on every path of random pictures, with Potrace's
64-bit words and, as Windows has them, 32-bit ones; and that the zigzag's outlines are quick.
Needs a C compiler (skipped without one; the Linux build has one)."""

import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POTRACE = os.path.join(ROOT, "core", "third_party", "potrace")


class TestPotraceXor(unittest.TestCase):
    def build(self, d, source_dir):
        cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
        if cc is None:
            self.skipTest("no C compiler")
        exe = os.path.join(d, "xor_exact")
        subprocess.run([cc, "-O1", "-std=gnu99", "-w", "-DVERSION=\"1.16\"", "-DHAVE_INTTYPES_H",
                        "-I" + source_dir, "-I" + os.path.join(ROOT, "tests"),
                        os.path.join(ROOT, "tests", "xor_exact.c"), os.path.join(source_dir, "curve.c"),
                        "-lm", "-o", exe], check=True)
        return exe

    def run_it(self, exe, seeds):
        for seed in seeds:
            r = subprocess.run([exe, "800", seed], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn(": 0 different", r.stdout)

    def test_same_as_potraces_own(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_it(self.build(d, POTRACE), ("1", "7"))

    def test_same_with_32_bit_words(self):
        # (Potrace's word is an unsigned long: 32 bits with Visual C++ on Windows)
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "potrace")
            shutil.copytree(POTRACE, src)
            header = os.path.join(src, "potracelib.h")
            with open(header) as f:
                text = f.read()
            self.assertIn("typedef unsigned long potrace_word;", text)
            with open(header, "w") as f:
                f.write(text.replace("typedef unsigned long potrace_word;", "typedef unsigned int potrace_word;"))
            self.run_it(self.build(d, src), ("3",))


if __name__ == "__main__":
    unittest.main()
