/* A fatal error while Autotrace fits curves (KanzonasSVG 1.5.6): fitted_splines freed the
   background color, then at_splines_free freed it again (upstream e61325d, GHSA-7qjh-rrv3-frfw;
   KanzonasSVG sets no message handler, so tracing goes on to the cleanup). The only fatal error
   raised there comes from acos() in Vangle (vector.c), which can't fail on real input: built
   by tests/test_autotrace_fatal.py with acos replaced (the linker's --wrap) by __wrap_acos below, which
   always fails. A double free aborts the program (glibc checks it); exit 0: no splines returned,
   nothing freed twice. */

#include <errno.h>
#include <stdio.h>
#include <string.h>

#include "autotrace.h"

double __wrap_acos(double v)
{
  (void)v;
  errno = EDOM;
  return 0.0;
}

int main(void)
{
  enum { W = 40, H = 30 };
  static unsigned char pixels[W * H * 3];
  at_bitmap bitmap;
  at_fitting_opts_type *opts;
  at_color white = {255, 255, 255};
  at_splines_type *splines;
  int x, y;

  autotrace_init();
  memset(pixels, 255, sizeof pixels);
  for (y = 8; y < 22; y++) {           /* a red block: an outline with corners to fit */
    for (x = 10; x < 30; x++) {
      unsigned char *p = &pixels[(y * W + x) * 3];
      p[0] = 200; p[1] = 20; p[2] = 30;
    }
  }
  bitmap.width = W;
  bitmap.height = H;
  bitmap.np = 3;
  bitmap.bitmap = pixels;
  opts = at_fitting_opts_new();
  opts->background_color = &white;     /* (copied into the result: the color freed twice) */
  opts->color_count = 0;
  splines = at_splines_new_full(&bitmap, opts, NULL, NULL, NULL, NULL, NULL, NULL);
  opts->background_color = NULL;       /* (not Autotrace's to free) */
  at_fitting_opts_free(opts);
  if (splines != NULL) {
    printf("FAIL: splines returned after a fatal error\n");
    at_splines_free(splines);
    return 1;
  }
  printf("a fatal error while fitting: no splines, nothing freed twice\n");
  return 0;
}
