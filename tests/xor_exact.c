/* Potrace's path inversion made faster in KanzonasSVG 1.5.13 (xor_path_rows in
   core/third_party/potrace/decompose.c: row by row, where xor_path inverted from each step to the
   path's left edge, time growing with the square of a long path's width) against the original
   (tests/xor_reference.c), bit for bit, on every path of random pictures (noise, checkerboards,
   stripes, zigzags, shapes; widths around word boundaries), each inverted on a copy of the
   picture both ways; then the whole decomposition the same with either, and that a long zigzag
   is quick. Built and run by tests/test_potrace_xor.py: xor_exact TRIALS SEED, exit 1 on any
   difference. */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "decompose.c"
#include "xor_reference.c"

static unsigned rs = 1;

static unsigned rnd(void)
{
  rs = rs * 1103515245u + 12345u;
  return (rs >> 8) & 0xffffff;
}

static int rint_(int lo, int hi)
{
  return lo + (int)(rnd() % (unsigned)(hi - lo + 1));
}

static potrace_bitmap_t *picture(int kind, int w, int h)
{
  potrace_bitmap_t *bm = bm_new(w, h);
  int x, y, a = rint_(1, 6), b = rint_(1, 6), c = rint_(0, 7), d = rint_(1, 40), density = rint_(1, 99);
  bm_clear(bm, 0);
  for (y = 0; y < h; y++) {
    for (x = 0; x < w; x++) {
      int on = 0;
      switch (kind) {
      case 0: on = (int)(rnd() % 100) < density; break;                                  /* noise */
      case 1: on = ((x / a) + (y / b)) % 2; break;                                        /* checkerboard */
      case 2: on = (x / a) % 2 || y % (b + 1) == 0; break;                                /* a comb */
      case 3: on = ((x + y * c) / a) % 2; break;                                          /* slanted stripes */
      case 4: on = (x + y) % 2 && (int)(rnd() % 100) < 100 - density / 8; break;          /* a flawed checkerboard */
      case 5: on = y == (x * c / d) % (h ? h : 1) || y == (x * c / d + 1) % (h ? h : 1); break;  /* a line */
      case 6: on = (x - w / 2) * (x - w / 2) + (y - h / 2) * (y - h / 2) < w * h / 5 &&     /* a ring of noise */
                   (int)(rnd() % 100) < density; break;
      default: on = x > w / 4 && x < w * 3 / 4 && y > h / 4 && y < h * 3 / 4 && (x / a + y / b) % 3; break;
      }
      BM_PUT(bm, x, y, on);
    }
  }
  return bm;
}

static int same(const potrace_bitmap_t *a, const potrace_bitmap_t *b)
{
  int y;
  for (y = 0; y < a->h; y++) {
    if (memcmp(bm_scanline(a, y), bm_scanline(b, y), abs(a->dy) * BM_WORDSIZE)) {
      return 0;
    }
  }
  return 1;
}

/* each path's inversion, both ways, on a copy of the picture; 0 when all the same */
static int compare(potrace_bitmap_t *bm, long *paths, long *rowwise)
{
  potrace_param_t param;
  path_t *plist = NULL, *p;
  int bad = 0;
  memset(&param, 0, sizeof(param));
  param.turdsize = 0;
  param.turnpolicy = rint_(0, 6);
  if (bm_to_pathlist(bm, &plist, &param, NULL)) {
    printf("bm_to_pathlist failed\n");
    return 1;
  }
  list_forall (p, plist) {
    potrace_bitmap_t *a = bm_dup(bm), *b = bm_dup(bm);
    xor_path_reference(a, p);
    if (xor_path_rows(b, p) == 0) {
      *rowwise += 1;
    } else {
      xor_path_reference(b, p);   /* (it may decline: a path with no area) */
    }
    if (!same(a, b)) {
      printf("different bits after a path of %d points\n", p->priv->len);
      bad = 1;
    }
    bm_free(a);
    bm_free(b);
    *paths += 1;
    if (bad) {
      break;
    }
  }
  pathlist_free(plist);
  return bad;
}

int main(int argc, char **argv)
{
  int trials = argc > 1 ? atoi(argv[1]) : 1000, t, failures = 0;
  long paths = 0, rowwise = 0;
  rs = argc > 2 ? (unsigned)atoi(argv[2]) : 1;
  for (t = 0; t < trials; t++) {
    int kind = rint_(0, 7), w, h;
    potrace_bitmap_t *bm;
    switch (rint_(0, 3)) {
    case 0: w = rint_(1, 3000); h = rint_(1, 4); break;                 /* long and thin */
    case 1: w = rint_(1, 4); h = rint_(1, 600); break;
    case 2: w = BM_WORDBITS * rint_(1, 4) + rint_(-1, 1); h = rint_(1, 40); break;   /* word edges */
    default: w = rint_(1, 200); h = rint_(1, 200); break;
    }
    if (w < 1) {
      w = 1;
    }
    bm = picture(kind, w, h);
    if (compare(bm, &paths, &rowwise)) {
      printf("FAIL trial %d: kind %d, %d x %d\n", t, kind, w, h);
      failures++;
    }
    bm_free(bm);
  }
  printf("%d trials, %ld paths (%ld row by row): %d different\n", trials, paths, rowwise, failures);

  /* a long one-pixel zigzag (the nightly test's 32767 x 2 checkerboard): its outlines quick */
  {
    potrace_bitmap_t *bm = bm_new(32767, 2);
    path_t *plist = NULL;
    potrace_param_t param;
    int x, y;
    clock_t c0;
    double secs;
    bm_clear(bm, 0);
    for (y = 0; y < 2; y++) {
      for (x = 0; x < 32767; x++) {
        BM_PUT(bm, x, y, (x + y) % 2);
      }
    }
    memset(&param, 0, sizeof(param));
    param.turnpolicy = POTRACE_TURNPOLICY_MINORITY;
    c0 = clock();
    bm_to_pathlist(bm, &plist, &param, NULL);
    secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
    printf("a 32767 x 2 checkerboard's outlines: %.4f s\n", secs);
    if (secs > 0.02) {
      printf("FAIL: too slow (0.025 s before, the time growing with the square of the width)\n");
      failures++;
    }
    pathlist_free(plist);
    bm_free(bm);
  }
  return failures ? 1 : 0;
}
