// Snap shapes gives the same outlines as before the quick no in snap_ellipse (1.5.14).
//
//   c++ -O2 -std=c++17 -I core/src tests/snap_exact.cpp -o snap_exact && ./snap_exact SEED TRIALS
//
// snap_ellipse refined every outline (ten passes over all its points) before checking whether
// it was near an ellipse at all; now it says no first when a point is far off its first fit or
// the area is far from it. Random outlines, many of them near the tolerance on either side,
// through kzsnap::snap (core/src/snap.h) and the copy from before (tests/snap_reference.h): the
// same answer and the same numbers, bit for bit. Prints "N different" (0 when they agree) and
// how many became ellipses, so a run that never reaches the ellipse case shows.

#include "snap.h"
#include "snap_reference.h"

#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>

namespace {

using Rng = std::mt19937_64;

double uni(Rng &r, double lo, double hi) { return std::uniform_real_distribution<double>(lo, hi)(r); }
int pick(Rng &r, int lo, int hi) { return std::uniform_int_distribution<int>(lo, hi)(r); }

using kzsnap::Pt;
using kzsnap::Seg;

// A closed outline through the points: straight pieces, or curves through them (Catmull-Rom),
// or a mix, as Potrace gives corners and curves.
std::vector<Seg> outline(Rng &r, std::vector<Pt> const &p)
{
    std::vector<Seg> segs;
    size_t n = p.size();
    int style = pick(r, 0, 2);
    for (size_t i = 0; i < n; i++) {
        Pt a = p[i], b = p[(i + 1) % n];
        bool curve = style == 1 || (style == 2 && pick(r, 0, 1));
        if (!curve) {
            segs.push_back({false, a, a, b, b});
        } else {
            Pt pa = p[(i + n - 1) % n], pb = p[(i + 2) % n];
            Pt c1 = a + (b - pa) * (1.0 / 6), c2 = b - (pb - a) * (1.0 / 6);
            segs.push_back({true, a, c1, c2, b});
        }
    }
    return segs;
}

// Points round an ellipse, with noise of about <noise> pixels (smooth or not), going either way.
std::vector<Pt> ellipse_points(Rng &r, double cx, double cy, double a, double b, double noise, double from,
                               double to, int n)
{
    std::vector<Pt> p;
    double phase = uni(r, 0, 6.3), waves = pick(r, 1, 12);
    bool smooth = pick(r, 0, 1);
    bool back = pick(r, 0, 1);
    for (int i = 0; i < n; i++) {
        double t = from + (to - from) * i / n;
        if (back) t = -t;
        double wob = smooth ? noise * std::sin(waves * t + phase) : uni(r, -noise, noise);
        p.push_back({cx + (a + wob) * std::cos(t), cy + (b + wob) * std::sin(t)});
    }
    return p;
}

std::vector<Seg> make(Rng &r)
{
    double cx = uni(r, -50, 500), cy = uni(r, -50, 500);
    switch (pick(r, 0, 9)) {
        default: {                      // an ellipse or circle, noise around the tolerance
            double a = std::exp(uni(r, std::log(1.5), std::log(400.0)));
            double b = pick(r, 0, 2) == 0 ? a * uni(r, 0.98, 1.02) : a / std::exp(uni(r, 0, std::log(60.0)));
            double tol = std::max(0.5, 0.004 * std::min(a, b));
            double noise = tol * uni(r, 0, 4) * (pick(r, 0, 3) ? 1 : 0.2);
            int n = pick(r, 4, std::max(5, std::min(400, (int)(a + b))));
            return outline(r, ellipse_points(r, cx, cy, a, b, noise, 0, 2 * kzsnap::PI, n));
        }
        case 1: {                       // part of one (a C), or round more than once
            double a = uni(r, 2, 200), b = a * uni(r, 0.5, 1.5);
            double to = pick(r, 0, 1) ? uni(r, 1, 2 * kzsnap::PI - 0.05) : uni(r, 2 * kzsnap::PI, 4 * kzsnap::PI + 0.1);
            return outline(r, ellipse_points(r, cx, cy, a, b, uni(r, 0, 0.6), 0, to, pick(r, 6, 300)));
        }
        case 2: {                       // a squarish circle (|x|^k + |y|^k = 1)
            double a = uni(r, 3, 300), b = a * uni(r, 0.7, 1.3), k = uni(r, 1.5, 3);
            std::vector<Pt> p;
            int n = pick(r, 8, 300);
            for (int i = 0; i < n; i++) {
                double t = 2 * kzsnap::PI * i / n, c = std::cos(t), s = std::sin(t);
                p.push_back({cx + a * std::copysign(std::pow(std::fabs(c), 2 / k), c),
                             cy + b * std::copysign(std::pow(std::fabs(s), 2 / k), s)});
            }
            return outline(r, p);
        }
        case 3: {                       // a polygon, a rectangle among them
            int n = pick(r, 3, 12);
            double rad = uni(r, 2, 200);
            std::vector<Pt> p;
            for (int i = 0; i < n; i++) {
                double t = 2 * kzsnap::PI * i / n + uni(r, -0.2, 0.2);
                double rr = rad * uni(r, 0.7, 1.3);
                p.push_back({cx + rr * std::cos(t), cy + rr * std::sin(t)});
            }
            return outline(r, p);
        }
        case 4: {                       // a noise blob: a walk on the pixel grid, as Potrace finds in noise
            std::vector<Pt> p;
            int n = pick(r, 4, 3000);
            double x = std::floor(cx), y = std::floor(cy), rad = uni(r, 2, 120);
            for (int i = 0; i < n; i++) {
                double t = 2 * kzsnap::PI * i / n;
                double tx = cx + rad * std::cos(t) + uni(r, -3, 3), ty = cy + rad * std::sin(t) + uni(r, -3, 3);
                x += (tx > x) - (tx < x);
                y += (ty > y) - (ty < y);
                p.push_back({x + uni(r, -0.3, 0.3), y + uni(r, -0.3, 0.3)});
            }
            return outline(r, p);
        }
        case 5: {                       // tiny, degenerate: a dot, points on top of each other, a line
            int n = pick(r, 2, 6);
            std::vector<Pt> p;
            for (int i = 0; i < n; i++) {
                p.push_back(pick(r, 0, 1) ? Pt{cx, cy} : Pt{cx + uni(r, -3, 3), cy + (pick(r, 0, 1) ? 0 : uni(r, -3, 3))});
            }
            return outline(r, p);
        }
    }
}

bool same(std::vector<Seg> const &a, std::vector<Seg> const &b)
{
    if (a.size() != b.size()) return false;
    for (size_t i = 0; i < a.size(); i++) {
        if (a[i].curve != b[i].curve) return false;
        double const *x = &a[i].p0.x, *y = &b[i].p0.x;
        if (std::memcmp(x, y, 8 * sizeof(double)) != 0) return false;
    }
    return true;
}

} // namespace

int main(int argc, char **argv)
{
    unsigned long long seed = argc > 1 ? std::strtoull(argv[1], nullptr, 10) : 1;
    long trials = argc > 2 ? std::atol(argv[2]) : 20000;
    long different = 0, ellipses = 0, near = 0;
    for (long t = 0; t < trials; t++) {
        Rng r(seed * 1000003ULL + t);
        std::vector<Seg> segs = make(r);
        int what = pick(r, 0, 3) ? kzsnap::ALL : pick(r, 0, 7);
        std::vector<kzsnap_ref::Seg> ref;
        for (auto const &s : segs) ref.push_back({s.curve, {s.p0.x, s.p0.y}, {s.c1.x, s.c1.y}, {s.c2.x, s.c2.y}, {s.p1.x, s.p1.y}});
        std::vector<Seg> mine = segs;
        kzsnap::snap(mine, what);
        kzsnap_ref::snap(ref, what);
        std::vector<Seg> back;
        for (auto const &s : ref) back.push_back({s.curve, {s.p0.x, s.p0.y}, {s.c1.x, s.c1.y}, {s.c2.x, s.c2.y}, {s.p1.x, s.p1.y}});
        if (!same(mine, back)) {
            if (different < 10) std::printf("different: seed %llu trial %ld (%zu pieces)\n", seed, t, segs.size());
            different++;
        }
        // (an ellipse: four curves; counted to show the runs reach that case)
        if ((what & kzsnap::CIRCLES) && back.size() == 4 && segs.size() != 4) ellipses++;
        else if ((what & kzsnap::CIRCLES) && back.size() != 4) near++;
    }
    std::printf("%ld trials, %ld became ellipses, %ld didn't; %ld different\n", trials, ellipses, near, different);
    return different ? 1 : 0;
}
