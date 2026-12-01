"""A fatal error while Autotrace fits curves freed the background color twice (upstream
e61325d, GHSA-7qjh-rrv3-frfw, in Autotrace 0.31.13; brought over in KanzonasSVG 1.5.6):
tests/autotrace_fatal.c forces one (acos, which only vector.c calls, made to fail with the
linker's --wrap) and must exit cleanly. Needs a C compiler and GNU ld (skipped without them; the
Linux build has both)."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AT = os.path.join(ROOT, "core", "third_party", "autotrace")
SRC = os.path.join(AT, "src", "autotrace")


class TestAutotraceFatal(unittest.TestCase):
    def test_fatal_error_while_fitting_frees_once(self):
        cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
        if cc is None or sys.platform != "linux":
            self.skipTest("no C compiler with GNU ld")
        flags = ["-O1", "-g", "-std=gnu99", "-w", "-DHAVE_CONFIG_H", "-I" + os.path.join(AT, "shim"),
                 "-I" + os.path.join(AT, "include"), "-I" + os.path.join(AT, "include", "autotrace"), "-I" + SRC]
        with tempfile.TemporaryDirectory() as d:
            objects = []
            for name in sorted(os.listdir(SRC)):
                if not name.endswith(".c"):
                    continue
                obj = os.path.join(d, name + ".o")
                subprocess.run([cc] + flags + ["-c", os.path.join(SRC, name), "-o", obj], check=True)
                objects.append(obj)
            exe = os.path.join(d, "autotrace_fatal")
            subprocess.run([cc] + flags + [os.path.join(ROOT, "tests", "autotrace_fatal.c")] + objects
                           + ["-Wl,--wrap=acos", "-lm", "-o", exe], check=True)
            r = subprocess.run([exe], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, "exit %d: %s%s" % (r.returncode, r.stdout, r.stderr))
            self.assertIn("nothing freed twice", r.stdout)


if __name__ == "__main__":
    unittest.main()
