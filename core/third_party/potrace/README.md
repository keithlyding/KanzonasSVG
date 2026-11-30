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

