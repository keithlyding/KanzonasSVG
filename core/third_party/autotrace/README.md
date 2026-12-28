# Autotrace 0.40.0

As bundled with Inkscape (`src/3rdparty/autotrace` at Inkscape commit 70feba2), from
https://github.com/autotrace/autotrace. Changes for KanzonasSVG:

- Left out: the input and output modules (`input.c`, `output.c`, `filename.c`,
  `module.c`), which read and write files; KanzonasSVG hands Autotrace a bitmap in memory
  and reads the splines back. `no-modules.c` stands in for their set-up functions.
- `config.h`: no translations (NLS).
- `shim/glib.h`, `shim/glib-object.h`: the few GLib definitions the tracing code uses, so
  that it builds without GLib.
- `xstd.h` (`XGROW`, `XCAPACITY`), and its use in `curve.c`, `fit.c`, `pxl-outline.c` and
  `spline.c`: lists grown one element at a time are reallocated when their length reaches a
  power of two, to twice that, instead of at every element (building a list took time
  proportional to the square of its length: 147 s for a noisy picture in 256 colors under
  AddressSanitizer, 2.5 s now). The output is the same.
- `thin-image.c` (centerline thinning): looks only at the pixels that can be deleted (pixels
  of the color next to another one, kept in a list) instead of going over the whole picture
  on every pass, a solid area needing a pass for each pixel from its edge to its middle
  (20 s for a scanned page at 3 times its size, half an hour and more for big solid areas;
  a second or two now). The same pixels: `tests/thin_exact.c` checks it against the original
  (`tests/thin_reference.c`). It also stops when `test_cancel` says so (checked every pass;
  `thin_image` takes it, and `autotrace.c` passes it on and checks it after thinning), and the
  background color is passed along instead of kept in a static variable.
- `pxl-outline.c`: `find_centerline_pixels` checks `test_cancel` at each row (it only did after
  the whole picture).
- Fixes from Autotrace's own releases (checked up to 0.50.1) to the code carried here:
  `find_centerline_pixels` counts rows and columns in `unsigned int` (169cdf3; a `signed short`
  went negative past 32,767 and read far outside the picture: a crash on Centerline);
  `find_one_outline`'s outline and `fit_one_spline`'s spline start zeroed (356e4e8, eb2f6ae);
  `at_bitmap_copy` and `at_bitmap_init` multiply the size in `size_t` (ba1f172, c23e19d);
  `fitted_splines` no longer frees the background color on a fatal error, which
  `at_splines_free` then freed again (e61325d, GHSA-7qjh-rrv3-frfw, in 0.31.13; KanzonasSVG
  sets no message handler, so a fatal error goes on to the cleanup). 0.31.14's security fixes
  (GHSA-c4w4-hw85-3m6v in the TGA reader, GHSA-rgh6-2qv6-hx52 in the PNM reader) are in the
  file readers, left out here; 0.31.13's `at_splines_new_full` returning an uninitialized
  result when cancelled (bf6e233) was already right in this copy (it allocates the result just
  before fitting). Their changes to tracing itself (one fit for a border two colors share, the
  points of centerlines on the pixel centers, right-angle corners after thinning, holes kept
  with a background color, a pool of threads) aren't brought over: they change the SVG.
  The rest of 0.31.12's security fixes (GHSA-f57q-wgfx-9vp3, GHSA-4cx5-xpv3-hqq5) are in the
  file readers, left out here; the size they check (at most 65,535 pixels wide and high, what
  `at_bitmap` holds) KanzonasSVG's engine checks before calling Autotrace. Not brought over,
  as nothing here runs them: the fixes to despeckling (e55e676) and to Autotrace's own color
  reduction (90a7ff7), and the bound on subdividing curves (ce590cd; it recursed for ever with
  an error threshold of 0, and the engine keeps it at 0.1 or more).
  0.40.0 and 0.40.1 (December 2026) list no security fixes (0.40.1 only repairs the Windows
  installer). Autotrace's other advisories don't reach this copy: GHSA-f847-h4mj-mgmf (an
  overflow growing `pxl-outline.c`'s lists with GLib older than 2.72) is in code replaced here
  by `XGROW`, which counts in `size_t`; GHSA-4vm4-phf3-4pfr (an overflow despeckling pictures
  over 716 million pixels) is in despeckling, which the engine never turns on (`fit.c`'s
  `despeckle_level` stays 0); GHSA-6hvf-q3qj-fj9v, GHSA-666m-6qxm-3623 and GHSA-75xg-mchm-ch42
  are in the EMF and SVG writers and the BMP reader, left out here.
  0.50.0 and 0.50.1 (December 2026; 0.40.2 and 0.31.15 carry the same fix) bring one security
  fix, GHSA-fhjh-6fh9-6ffq (an off-by-one stack overflow in the PNM reader, 4680cb0), in a file
  reader left out here. Their changes to the code carried here (`fit.c`, `autotrace.c`) are new
  options (recognizing lines and arcs, a chordal-axis centerline, cleaning anti-aliasing before
  a centerline trace), not fixes; not brought over, as they would change the SVG.

Copyright (C) 2000-2002 Martin Weber and the Autotrace authors. GNU GPL version 2 or later
(COPYING); some files GNU LGPL 2.1 or later, as their headers say (COPYING.LIB).
