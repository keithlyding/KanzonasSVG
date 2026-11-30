/* Potrace's straight-path search made faster in KanzonasSVG 1.5.5 (calc_lon in
   core/third_party/potrace/trace.c reuses the search along a pattern that repeats: a long
   one-pixel zigzag took time growing with the square of its length) against the original one
   (tests/lon_reference.c), lon for lon, on the outlines of random pictures: noise, checkerboards,
   stripes, dashes, dithering, zigzags at any slope, long thin strips, shapes, with every turn
   policy. Then that a long zigzag is quick. Built and run by tests/test_potrace_lon.py:
   lon_exact TRIALS SEED, exit 1 on any difference. */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "trace.c"
#include "lon_reference.c"
#include "bitmap.h"
#include "decompose.h"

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

/* a random picture of one of the kinds that make long straight outlines with many corners */
static potrace_bitmap_t *picture(int kind, int w, int h)
{
  potrace_bitmap_t *bm = bm_new(w, h);
  int x, y, a = rint_(1, 6), b = rint_(1, 6), c = rint_(0, 7), d = rint_(1, 40), density = rint_(1, 99);
  static const int bayer[4][4] = {{0, 8, 2, 10}, {12, 4, 14, 6}, {3, 11, 1, 9}, {15, 7, 13, 5}};
  bm_clear(bm, 0);
  for (y = 0; y < h; y++) {
    for (x = 0; x < w; x++) {
      int on = 0;
      switch (kind) {
      case 0: on = (int)(rnd() % 100) < density; break;                          /* noise */
      case 1: on = ((x / a) + (y / b)) % 2; break;                                /* checkerboard */
      case 2: on = (x / a) % 2; break;                                            /* stripes */
      case 3: on = ((x + y * c) / a) % 2; break;                                  /* slanted stripes */
      case 4: on = bayer[y % 4][x % 4] * 100 / 16 < (x * 100 / (w ? w : 1));      /* dithered ramp */
        break;
      case 5: on = (x + y) % 2 && (int)(rnd() % 100) < 100 - density / 8; break;  /* a checkerboard, flawed */
      case 6: on = y == (x * c / d) % (h ? h : 1) || y == (x * c / d + 1) % (h ? h : 1); break;  /* a line */
      case 7: on = (x / a + y) % 2 == 0 && (x % (a + b)) < a; break;              /* dashes */
      default: on = x > w / 4 && x < w * 3 / 4 && y > h / 4 && y < h * 3 / 4; break;  /* a block */
      }
      BM_PUT(bm, x, y, on);
    }
  }
  return bm;
}

/* every path's lon from both, the same? 0: yes */
static int compare(potrace_bitmap_t *bm, int turnpolicy, long *paths, long *points)
{
  potrace_param_t param;
  path_t *plist = NULL, *p;
  int bad = 0;
  memset(&param, 0, sizeof(param));
  param.turdsize = 0;
  param.turnpolicy = turnpolicy;
  if (bm_to_pathlist(bm, &plist, &param, NULL)) {
    printf("bm_to_pathlist failed\n");
    return 1;
  }
  list_forall (p, plist) {
    privpath_t *pp = p->priv;
    int n = pp->len, i, *mine;
    if (calc_lon(pp, NULL)) {
      printf("calc_lon failed\n");
      bad = 1;
      break;
    }
    mine = pp->lon;
    pp->lon = NULL;
    if (calc_lon_reference(pp)) {
      printf("calc_lon_reference failed\n");
      free(mine);
      bad = 1;
      break;
    }
    for (i = 0; i < n; i++) {
      if (mine[i] != pp->lon[i]) {
        printf("different lon at point %d of %d: %d, the original %d\n", i, n, mine[i], pp->lon[i]);
        bad = 1;
        break;
      }
    }
    free(mine);
    *paths += 1;
    *points += n;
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
  long paths = 0, points = 0;
  static const int policies[] = {POTRACE_TURNPOLICY_BLACK, POTRACE_TURNPOLICY_WHITE, POTRACE_TURNPOLICY_LEFT,
                                 POTRACE_TURNPOLICY_RIGHT, POTRACE_TURNPOLICY_MINORITY,
                                 POTRACE_TURNPOLICY_MAJORITY, POTRACE_TURNPOLICY_RANDOM};
  rs = argc > 2 ? (unsigned)atoi(argv[2]) : 1;
  for (t = 0; t < trials; t++) {
    int kind = rint_(0, 8), w, h, policy = policies[rint_(0, 6)];
    potrace_bitmap_t *bm;
    switch (rint_(0, 2)) {
    case 0: w = rint_(1, 3000); h = rint_(1, 4); break;   /* long and thin */
    case 1: w = rint_(1, 4); h = rint_(1, 3000); break;
    default: w = rint_(1, 90); h = rint_(1, 90); break;
    }
    bm = picture(kind, w, h);
    if (compare(bm, policy, &paths, &points)) {
      printf("FAIL trial %d: kind %d, %d x %d, turn policy %d\n", t, kind, w, h, policy);
      failures++;
    }
    bm_free(bm);
  }
  printf("%d trials, %ld paths, %ld points: %d different\n", trials, paths, points, failures);

  /* a long one-pixel zigzag (the nightly battery's 32767 x 2 checkerboard): linear now */
  {
    potrace_bitmap_t *bm = bm_new(32767, 2);
    path_t *plist = NULL, *p;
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
    bm_to_pathlist(bm, &plist, &param, NULL);
    c0 = clock();
    list_forall (p, plist) {
      if (calc_lon(p->priv, NULL)) {
        failures++;
      }
    }
    secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
    printf("a 32767 x 2 checkerboard's outline: %.3f s\n", secs);
    if (secs > 2.0) {
      printf("FAIL: too slow (it took about 10 s a layer before)\n");
      failures++;
    }
    pathlist_free(plist);
    bm_free(bm);
  }
  return failures ? 1 : 0;
}
