# Potrace 1.16 (library part)

The files of `libpotrace` (`libsources` in Potrace's `src/Makefile.am`), from
https://potrace.sourceforge.net/download/1.16/potrace-1.16.tar.gz
(SHA-256 `be8248a17dedd6ccbaab2fcc45835bb0502d062e40fbded3bc56028ce5eb7acc`).
Copyright (C) 2001-2019 Peter Selinger. GNU GPL version 2 or later (COPYING).

Changed for KanzonasSVG (each change marked "(KanzonasSVG)" in the code):

- Canceling during a path (KanzonasSVG 1.5.4). `potrace_progress_t` (`potracelib.h`) and
  `progress_t` (`progress.h`) have one more field, `cancelled`, a function asked with the
  progress data; `progress_subrange_start` passes it on (also when there's no progress
  callback), `potrace_trace` copies it in. `calc_lon` and `bestpolygon` (`trace.c`) ask it after
  every 65,536 steps of their loops and `process_path` after every 65,536 points of paths, and
  end as on a failed allocation when it says to stop. Why: a long outline along a straight line
  with a corner at every point (a one-pixel zigzag) makes those two steps take time growing with
  the square of its length (a picture 32,767 x 2 pixels of checkerboard: about 40 minutes in
  Brightness steps, 9 s a layer), and Potrace could only stop between paths. The tracing itself
  is unchanged: the SVGs of the reference pictures in every mode are byte for byte the same.
- A faster `calc_lon` on a repeating pattern (KanzonasSVG 1.5.5). For each point, `calc_lon`
  searches along the path for as long as it stays straight; along a long one-pixel zigzag that
  is the whole zigzag, from every point: time growing with the square of its length. The search
  from a point depends only on the points it looks at, as seen from where it starts, and their
  corners. So where the path repeats itself p points further on (p up to 16), shifted by one
  same amount, as far as the search from p points further on went (done already: `calc_lon`
  goes backwards), the search from here goes the same way up to p points before that one's last
  corner: it starts there, with that search's directions and constraints (kept for the last 17
  points), instead of from the start. It's switched on for the rest of a path once a search
  there has gone over 64 corners (keeping track of the pattern at every point of every path
  cost 10-20% of tracing a painting; now no measurable time). The same `lon` for every path: `tests/lon_exact.c`
  checks it against Potrace's own `calc_lon` (`tests/lon_reference.c`) on the outlines of
  random pictures (noise, checkerboards, stripes, dashes, dithering, lines at any slope, long
  thin strips, every turn policy), and fails when the shortcut is broken on purpose. The
  checkerboard 32,767 x 2 pixels: 2.4 s in Brightness steps (40 minutes before). Not faster: a
  long straight edge with one-pixel notches in no pattern (about 5 s a layer at 32,767 pixels),
  which no period fits.
- That check made quicker (KanzonasSVG 1.5.13): whether the path repeats itself p points
  further on was three positions and four remainders, for each of the 16 periods at every
  point; it's now one comparison of what decides it, kept for each point once a search is long
  (`kz_lon_keys`: the step to the next point and how far ahead the next corner is). The same
  `lon` (`tests/lon_exact.c`).
- Inverting a path row by row (KanzonasSVG 1.5.13, `decompose.c`). After finding a path,
  `xor_path` inverts the pixels inside it by inverting, for each vertical step, the row from the
  step to the path's left edge: on a long one-pixel zigzag, time growing with the square of its
  width (25 ms a layer at 32,767 pixels, more than `calc_lon`). A closed path steps across each
  row an even number of times, so a pixel ends up inverted when an odd number of the row's steps
  are at or left of it: `xor_path_rows` marks each row's steps and inverts the pixels between them
  in one pass along the row, and `xor_path` uses it when that's less work. The same pixels:
  `tests/xor_exact.c` checks it against Potrace's own (`tests/xor_reference.c`) on every path of
  random pictures, with 64-bit and 32-bit words. With both: the checkerboard 32,767 x 2 pixels in
  256 Brightness steps 1.0 s on 4 cores (2.75 s before), 3.6 s on one (11.1 s); the SVGs of the
  reference pictures, every mode, byte for byte the same.

