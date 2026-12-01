// SPDX-License-Identifier: GPL-2.0-or-later
/*
 * A battery of random pictures and settings through the engine's C interface, to break it.
 *
 *   tests/engine_battery.sh [iterations] [seed]     (builds it with AddressSanitizer,
 *                                                    UndefinedBehaviorSanitizer, leak checks)
 *
 * Each step makes a picture (flat shapes with or without soft edges, noise, gradients, random
 * pixels, one-pixel patterns, transparency; from 1x1 to strips and a few hundred pixels) and
 * settings (any mode, extremes and nonsense values, an older or newer struct size), then
 * traces it, maybe cancelling partway, and checks:
 * - no crash, memory error, undefined behavior or leak (the sanitizers);
 * - the result: an SVG with the picture's size, as many <path> elements as it says, path data
 *   of M/L/C/Z and finite numbers within a margin of the picture, nothing else in it;
 * - fill colors: a picture of exact flat colors gives only colors it has;
 * - cancelling gives KZ_CANCELLED and no SVG; bad input gives KZ_ERROR, never a crash;
 * - the same input twice gives the same SVG (nothing read from uninitialized memory);
 * - preview writes exactly width*height*3 bytes; auto picks settings in range;
 * - no step takes longer than a limit.
 * Exits 1 and prints the seed and step of each failure (rerun with that seed to see it).
 */
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstddef>
#include <cstring>
#include <random>
#include <set>
#include <algorithm>
#include <string>
#include <vector>

#include "kzsvg.h"

namespace {

struct Pic
{
    int w, h, stride;
    std::vector<unsigned char> px; // RGBA, stride bytes per row
    bool exact = false;            // only flat colors, no soft edges, opaque
    std::set<uint32_t> colors;     // the colors of an exact picture
    std::string kind;
};

using Rng = std::mt19937_64;

int rnd(Rng &r, int lo, int hi) // lo..hi inclusive
{
    return std::uniform_int_distribution<int>(lo, hi)(r);
}

double rndf(Rng &r, double lo, double hi)
{
    return std::uniform_real_distribution<double>(lo, hi)(r);
}

uint32_t pack(int r, int g, int b) { return (uint32_t)r << 16 | (uint32_t)g << 8 | (uint32_t)b; }

Pic make_picture(Rng &r)
{
    Pic p;
    // sizes: mostly modest, sometimes degenerate
    switch (rnd(r, 0, 9)) {
        case 0: p.w = 1; p.h = 1; break;
        case 1: p.w = rnd(r, 1, 3); p.h = rnd(r, 1, 600); break;
        case 2: p.w = rnd(r, 1, 600); p.h = rnd(r, 1, 3); break;
        case 3: p.w = rnd(r, 2, 8); p.h = rnd(r, 2, 8); break;
        default: p.w = rnd(r, 8, 360); p.h = rnd(r, 8, 260); break;
    }
    // now and then very long and thin (1.5.2): past 32,767 Autotrace's centerline read outside
    // the picture, and past 65,535 its 16-bit size wrapped round
    if (rnd(r, 0, 59) == 0) {
        bool past_16_bits = rnd(r, 0, 1);  // (no more pixels than the biggest usual picture: a checkerboard
        int len = past_16_bits ? rnd(r, 65400, 70000) : rnd(r, 32700, 33000);  // is a shape for each)
        int thin = past_16_bits ? 1 : rnd(r, 1, 2);
        if (rnd(r, 0, 1)) { p.w = len; p.h = thin; } else { p.w = thin; p.h = len; }
    }
    p.stride = p.w * 4 + (rnd(r, 0, 3) == 0 ? rnd(r, 1, 64) : 0);
    p.px.assign((size_t)p.stride * p.h, 0xA5); // padding with junk: must never be read as pixels
    int ncol = rnd(r, 1, 12);
    std::vector<uint32_t> pal;
    for (int i = 0; i < ncol; i++) {
        pal.push_back(rnd(r, 0, 3) == 0 ? pack(rnd(r, 0, 1) * 255, rnd(r, 0, 1) * 255, rnd(r, 0, 1) * 255)
                                        : pack(rnd(r, 0, 255), rnd(r, 0, 255), rnd(r, 0, 255)));
    }
    auto put = [&](int x, int y, uint32_t c, int a = 255) {
        auto q = &p.px[(size_t)y * p.stride + x * 4];
        q[0] = c >> 16;
        q[1] = c >> 8 & 255;
        q[2] = c & 255;
        q[3] = a;
    };
    int kind = rnd(r, 0, 9);
    if (kind <= 3) {
        // flat shapes: rectangles, ellipses and rings, maybe anti-aliased (supersampled)
        p.kind = "shapes";
        int ss = rnd(r, 0, 1) ? 1 : 4;
        p.exact = ss == 1;
        struct Shape { int type; double cx, cy, rx, ry, t; uint32_t c; };
        std::vector<Shape> shapes;
        int n = rnd(r, 0, 12);
        for (int i = 0; i < n; i++) {
            shapes.push_back({rnd(r, 0, 2), rndf(r, 0, p.w), rndf(r, 0, p.h), rndf(r, 0.5, p.w / 2.0 + 1),
                              rndf(r, 0.5, p.h / 2.0 + 1), rndf(r, 0.5, 8), pal[rnd(r, 0, ncol - 1)]});
        }
        uint32_t bg = pal[0];
        for (int y = 0; y < p.h; y++) {
            for (int x = 0; x < p.w; x++) {
                double acc[3] = {0, 0, 0};
                uint32_t last = bg;
                for (int sy = 0; sy < ss; sy++) {
                    for (int sx = 0; sx < ss; sx++) {
                        double fx = x + (sx + 0.5) / ss, fy = y + (sy + 0.5) / ss;
                        uint32_t c = bg;
                        for (auto const &s : shapes) {
                            double dx = (fx - s.cx) / s.rx, dy = (fy - s.cy) / s.ry;
                            double d = dx * dx + dy * dy;
                            bool in = s.type == 0 ? std::fabs(fx - s.cx) < s.rx && std::fabs(fy - s.cy) < s.ry
                                    : s.type == 1 ? d < 1
                                                  : d < 1 && std::sqrt(d) > 1 - s.t / std::max(s.rx, s.ry);
                            if (in) {
                                c = s.c;
                            }
                        }
                        acc[0] += c >> 16;
                        acc[1] += c >> 8 & 255;
                        acc[2] += c & 255;
                        last = c;
                    }
                }
                int n2 = ss * ss;
                uint32_t c = ss == 1 ? last
                                     : pack((int)(acc[0] / n2 + 0.5), (int)(acc[1] / n2 + 0.5), (int)(acc[2] / n2 + 0.5));
                put(x, y, c);
                if (p.exact) {
                    p.colors.insert(c);
                }
            }
        }
    } else if (kind == 4) {
        p.kind = "noise";
        for (int y = 0; y < p.h; y++)
            for (int x = 0; x < p.w; x++)
                put(x, y, pack(rnd(r, 0, 255), rnd(r, 0, 255), rnd(r, 0, 255)), rnd(r, 0, 3) ? 255 : rnd(r, 0, 255));
    } else if (kind == 5) {
        p.kind = "gradient";
        for (int y = 0; y < p.h; y++)
            for (int x = 0; x < p.w; x++)
                put(x, y, pack(x * 255 / std::max(1, p.w - 1), y * 255 / std::max(1, p.h - 1), (x + y) & 255));
    } else if (kind == 6) {
        p.kind = "checker";
        int cell = rnd(r, 1, 3);
        p.exact = true;
        for (int y = 0; y < p.h; y++)
            for (int x = 0; x < p.w; x++) {
                uint32_t c = pal[((x / cell) + (y / cell)) % std::min(2, ncol)];
                put(x, y, c);
                p.colors.insert(c);
            }
    } else if (kind == 7) {
        p.kind = "transparent";
        int mode = rnd(r, 0, 2); // all clear, half clear, partial alpha
        for (int y = 0; y < p.h; y++)
            for (int x = 0; x < p.w; x++)
                put(x, y, pal[(x * 7 / std::max(1, p.w)) % ncol],
                    mode == 0 ? 0 : mode == 1 ? (x < p.w / 2 ? 0 : 255) : rnd(r, 0, 255));
    } else if (kind == 8) {
        p.kind = "solid";
        p.exact = true;
        for (int y = 0; y < p.h; y++)
            for (int x = 0; x < p.w; x++)
                put(x, y, pal[0]);
        p.colors.insert(pal[0]);
    } else {
        p.kind = "noisy-shapes";
        for (int y = 0; y < p.h; y++)
            for (int x = 0; x < p.w; x++) {
                uint32_t c = pal[((x * 3 / std::max(1, p.w)) + (y * 2 / std::max(1, p.h)) * 3) % ncol];
                int d = rnd(r, -20, 20);
                auto cl = [&](int v) { return std::max(0, std::min(255, v + d)); };
                put(x, y, pack(cl(c >> 16), cl(c >> 8 & 255), cl(c & 255)));
            }
    }
    return p;
}

std::vector<kz_color_edit> edits_storage; // (the edits make_options hands over live here)

kz_options make_options(Rng &r)
{
    kz_options o;
    kz_default_options(&o);
    o.mode = rnd(r, 0, 20) == 0 ? rnd(r, -3, 50) : rnd(r, 0, 6);
    switch (rnd(r, 0, 5)) {
        case 0: o.scans = rnd(r, -10, 1); break;
        case 1: o.scans = rnd(r, 200, 100000); break;
        default: o.scans = rnd(r, 2, 32); break;
    }
    o.smooth = rnd(r, 0, 1);
    o.stack = rnd(r, 0, 1);
    o.remove_background = rnd(r, 0, 12) == 0 ? rnd(r, -5, 9) : rnd(r, 0, 2);
    o.threshold = rnd(r, 0, 9) == 0 ? rndf(r, -5, 5) : rndf(r, 0, 1);
    o.invert = rnd(r, 0, 1);
    o.speckles = rnd(r, 0, 9) == 0 ? rnd(r, -100, 1000000) : rnd(r, 0, 20);
    o.smooth_corners = rnd(r, 0, 9) == 0 ? rndf(r, -10, 10) : rndf(r, 0, 1.34);
    o.optimize = rnd(r, 0, 1);
    o.optimize_tolerance = rnd(r, 0, 9) == 0 ? rndf(r, -10, 100) : rndf(r, 0, 1);
    o.error_threshold = rnd(r, 0, 9) == 0 ? rndf(r, -10, 1e9) : rndf(r, 0.5, 4);
    o.filter_iterations = rnd(r, 0, 9) == 0 ? rnd(r, -10, 1000) : rnd(r, 0, 8);
    o.preserve_width = rnd(r, 0, 1);
    // snap shapes (1.4): all, any of them, off, or a wrong value (a caller's mistake)
    o.snap = rnd(r, 0, 9) == 0 ? rnd(r, -5, 300) : rnd(r, 0, 1) ? 7 : rnd(r, 0, 7);
    if (rnd(r, 0, 9) == 0) {
        o.threshold = NAN;
        o.smooth_corners = INFINITY;
    }
    // color edits: random ones, sometimes a count with no list (a caller's mistake)
    edits_storage.clear();
    if (rnd(r, 0, 3) == 0) {
        int n = rnd(r, 1, 12);
        for (int k = 0; k < n; k++) {
            kz_color_edit e;
            for (int c = 0; c < 3; c++) {
                e.from[c] = (unsigned char)rnd(r, 0, 255);
                e.to[c] = (unsigned char)rnd(r, 0, 255);
            }
            e.leave_out = rnd(r, 0, 3) == 0 ? 1 : rnd(r, 0, 20) == 0 ? rnd(r, -5, 5) : 0;
            e.where = rnd(r, 0, 15) == 0 ? rnd(r, -20, 20) : rnd(r, 0, 2);   // (and nonsense)
            edits_storage.push_back(e);
        }
        o.nedits = n;
        o.edits = edits_storage.data();
        if (rnd(r, 0, 15) == 0) {
            o.edits = nullptr;
            o.nedits = rnd(r, -10, 100);
        }
    }
    return o;
}

struct Failure
{
    std::string what;
};

// The checks on a traced SVG.
void check_svg(std::string const &svg, Pic const &p, int nshapes, kz_options const &o, std::vector<std::string> &errs)
{
    auto fail = [&](std::string const &m) { errs.push_back(m); };
    std::string head = "viewBox=\"0 0 " + std::to_string(p.w) + " " + std::to_string(p.h) + "\"";
    if (svg.rfind("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n", 0) != 0) fail("no XML declaration");
    if (svg.find(head) == std::string::npos) fail("no " + head);
    if (svg.size() < 7 || svg.compare(svg.size() - 7, 7, "</svg>\n") != 0) fail("doesn't end with </svg>");
    int paths = 0;
    size_t pos = 0;
    std::set<uint32_t> fills;
    while ((pos = svg.find("<path ", pos)) != std::string::npos) {
        paths++;
        size_t end = svg.find("/>", pos);
        if (end == std::string::npos) { fail("unterminated <path"); break; }
        std::string el = svg.substr(pos, end - pos);
        size_t f = el.find("fill:#");
        if (f != std::string::npos) {
            fills.insert((uint32_t)std::strtoul(el.substr(f + 6, 6).c_str(), nullptr, 16));
        }
        size_t d = el.find(" d=\"");
        if (d == std::string::npos) { fail("<path without d"); pos = end; continue; }
        std::string data = el.substr(d + 4, el.find('"', d + 4) - d - 4);
        if (data.empty()) fail("empty path data");
        // M/L/C/Z, numbers, commas and spaces only; numbers finite and near the picture
        const char *c = data.c_str();
        double margin = 2.0 * std::max(p.w, p.h) + 10;
        while (*c) {
            if (strchr("MLCZ ,", *c)) { c++; continue; }
            char *e;
            double v = std::strtod(c, &e);
            if (e == c) { fail(std::string("bad character in path data: '") + *c + "'"); break; }
            if (!std::isfinite(v) || v < -margin || v > margin) {
                fail("coordinate out of range: " + std::to_string(v));
                break;
            }
            c = e;
        }
        if (data[0] != 'M') fail("path data doesn't start with M");
        pos = end;
    }
    if (paths != nshapes) fail("nshapes " + std::to_string(nshapes) + " but " + std::to_string(paths) + " <path>");
    // one group for each run of a color (1.3): every <path> in one, groups closed, not nested,
    // ids unique, and each group's paths in its color
    {
        std::set<std::string> ids;
        size_t at = 0;
        std::string open_hex;
        bool inside = false;
        while (true) {
            size_t g = svg.find("<g ", at), ge = svg.find("</g>", at), pa = svg.find("<path ", at);
            size_t next = std::min({g, ge, pa});
            if (next == std::string::npos) break;
            if (next == g) {
                if (inside) fail("a group inside a group");
                size_t q = svg.find('"', g + 7);
                std::string id = svg.substr(g + 7, q - g - 7);
                if (id.rfind("color-", 0) != 0 || id.size() < 12) fail("bad group id " + id);
                if (!ids.insert(id).second) fail("group id twice: " + id);
                open_hex = id.substr(6, 6);
                if (svg.find("inkscape:label=\"#" + open_hex, g) > svg.find('>', g)) fail("group label isn't its color");
                inside = true;
                at = g + 3;
            } else if (next == ge) {
                if (!inside) fail("</g> without <g>");
                inside = false;
                at = ge + 4;
            } else {
                if (!inside) fail("a <path> outside the groups");
                size_t end = svg.find("/>", pa);
                std::string el = svg.substr(pa, end - pa);
                size_t h = el.find(":#");
                if (h == std::string::npos || el.substr(h + 2, 6) != open_hex) fail("a path not in its color's group");
                at = pa + 6;
            }
        }
        if (inside) fail("a group never closed");
        if (paths > 0 && ids.empty()) fail("paths but no groups");
        if (svg.find("xmlns:inkscape=\"http://www.inkscape.org/namespaces/inkscape\"") == std::string::npos)
            fail("no inkscape namespace for the groups' labels");
    }
    // exact colors (Potrace color modes: the palette colors come from the picture; Grays makes grays of them)
    // (Smooth off: smoothing a clean picture softens hard edges, and a thin rim of the mix of two
    // colors can stay where a shape is too small to tell it from a color of its own.)
    // (and no more colors in the picture than asked for: more are merged, into a color between them)
    if (p.exact && o.mode == KZ_COLORS && !o.smooth && o.scans >= 2 && o.scans <= 256 &&
        (int)p.colors.size() <= o.scans) {
        std::set<uint32_t> targets;     // (an edit's new color is a fill too)
        for (int e = 0; o.edits && e < o.nedits; e++) {
            targets.insert((uint32_t)o.edits[e].to[0] << 16 | (uint32_t)o.edits[e].to[1] << 8 | o.edits[e].to[2]);
        }
        for (auto f : fills) {
            if (!p.colors.count(f) && !targets.count(f)) {
                char buf[64];
                std::snprintf(buf, sizeof buf, "fill #%06x isn't a color of the picture", f);
                fail(buf);
                break;
            }
        }
    }
}

struct Cancel
{
    int after; // calls before stopping (-1: never)
    int calls = 0;
    double last = -1;
    bool backwards = false;
};

int progress(double f, void *data)
{
    auto c = static_cast<Cancel *>(data);
    if (f < c->last - 1e-9 || f < 0 || f > 1 + 1e-9) c->backwards = true;
    c->last = f;
    c->calls++;
    return c->after >= 0 && c->calls > c->after;
}

} // namespace

int main(int argc, char **argv)
{
    long iterations = argc > 1 ? std::atol(argv[1]) : 2000;
    uint64_t seed = argc > 2 ? std::strtoull(argv[2], nullptr, 10) : 1;
    long first = std::getenv("KZ_STEP") ? std::atol(std::getenv("KZ_STEP")) : 0; // rerun one step
    double limit = argc > 3 ? std::atof(argv[3]) : 20.0; // seconds per step (sanitizers are slow)
    int failures = 0;
    double slowest = 0;
    std::printf("engine battery: %ld steps, seed %llu\n", iterations, (unsigned long long)seed);

    // bad input never crashes
    {
        kz_options o;
        kz_default_options(&o);
        char *svg = (char *)1, *err = nullptr;
        unsigned char px[16] = {0};
        struct { const unsigned char *p; int w, h, s; } bad[] = {
            {nullptr, 1, 1, 4}, {px, 0, 1, 4}, {px, 1, 0, 4}, {px, -1, 1, 4}, {px, 2, 2, 4}, {px, 100000, 100000, 400000},
        };
        for (auto const &b : bad) {
            int st = kz_trace(b.p, b.w, b.h, b.s, &o, nullptr, nullptr, &svg, nullptr, &err);
            if (st != KZ_ERROR || svg) { std::printf("FAIL bad input %dx%d: status %d\n", b.w, b.h, st); failures++; }
            kz_free(err);
            err = nullptr;
            if (kz_preview(b.p, b.w, b.h, b.s, &o, px) != KZ_ERROR) { std::printf("FAIL bad preview\n"); failures++; }
            kz_options a;
            if (kz_auto(b.p, b.w, b.h, b.s, &a, nullptr) != KZ_ERROR) { std::printf("FAIL bad auto\n"); failures++; }
        }
        if (kz_trace(px, 1, 1, 4, &o, nullptr, nullptr, nullptr, nullptr, nullptr) != KZ_ERROR) {
            std::printf("FAIL no place for the result\n");
            failures++;
        }
    }

    for (long step = first; step < (std::getenv("KZ_STEP") ? first + 1 : iterations); step++) {
        Rng r(seed * 1000003ULL + step);
        Pic p = make_picture(r);
        kz_options o = make_options(r);
        if (rnd(r, 0, 9) == 0) o.size = rnd(r, 0, (int)sizeof(o)); // an older caller's smaller struct
        Cancel cancel{rnd(r, 0, 5) == 0 ? rnd(r, 0, 30) : -1};
        std::vector<std::string> errs;

        auto t0 = std::chrono::steady_clock::now();
        char *svg = nullptr, *err = nullptr;
        int n = -1;
        int st = kz_trace(p.px.data(), p.w, p.h, p.stride, &o, rnd(r, 0, 3) ? progress : nullptr, &cancel, &svg, &n,
                          &err);
        if (st == KZ_OK) {
            if (!svg) errs.push_back("OK without an SVG");
            else {
                kz_options eff = o;
                if (o.size != (int)sizeof(o)) {
                    kz_options d;
                    kz_default_options(&d);
                    eff = d;
                    std::memcpy(&eff, &o, std::max(0, std::min(o.size, (int)sizeof(o))));
                    // (as the engine: the edits only from a struct that holds them whole)
                    if (o.size < (int)(offsetof(kz_options, edits) + sizeof(o.edits))) {
                        eff.nedits = 0;
                        eff.edits = nullptr;
                    }
                }
                if (!eff.edits) {
                    eff.nedits = 0;
                }
                eff.scans = std::max(2, std::min(256, eff.scans));
                check_svg(svg, p, n, eff, errs);
                // drawn as the window draws it, filled and as outlines (1.4), at any size and
                // place (off the buffer, zoomed far in): within the buffer, never past it
                if (rnd(r, 0, 2) == 0) {
                    void *d = kz_drawing_open(svg);
                    if (!d) errs.push_back("the engine's own SVG didn't open for drawing");
                    else {
                        int bw = rnd(r, 1, 300), bh = rnd(r, 1, 300), bs = bw * 4 + 4 * rnd(r, 0, 3);
                        std::vector<unsigned char> buf((size_t)bs * bh + 64, 0xAB);
                        double scale = rnd(r, 0, 4) == 0 ? rndf(r, 0.001, 64) : rndf(r, 0.2, 3);
                        double left = rndf(r, -400, 400), top = rndf(r, -400, 400);
                        int a = kz_drawing_render(d, buf.data(), bw, bh, bs, left, top, p.w * scale, p.h * scale);
                        int b = kz_drawing_render_outlines(d, buf.data(), bw, bh, bs, left, top, p.w * scale,
                                                           p.h * scale, rnd(r, 0, 1));
                        if (a != KZ_OK || b != KZ_OK) errs.push_back("drawing failed");
                        for (size_t i = (size_t)bs * bh; i < buf.size(); i++)
                            if (buf[i] != 0xAB) {
                                errs.push_back("drawing wrote past the buffer");
                                break;
                            }
                        // nonsense: refused, not drawn
                        if (kz_drawing_render_outlines(d, buf.data(), bw, bh, bw * 4 - 1, 0, 0, 10, 10, 1) !=
                                KZ_ERROR ||
                            kz_drawing_render_outlines(d, buf.data(), bw, bh, bs, 0, 0, -1, 10, 1) != KZ_ERROR ||
                            kz_drawing_render_outlines(nullptr, buf.data(), bw, bh, bs, 0, 0, 10, 10, 1) != KZ_ERROR)
                            errs.push_back("drawing took nonsense");
                        kz_drawing_close(d);
                    }
                }
                // the same again (only without cancelling): the same SVG
                if (cancel.after < 0 && rnd(r, 0, 3) == 0) {
                    char *svg2 = nullptr, *err2 = nullptr;
                    int n2 = 0;
                    if (kz_trace(p.px.data(), p.w, p.h, p.stride, &o, nullptr, nullptr, &svg2, &n2, &err2) != KZ_OK ||
                        std::strcmp(svg, svg2) != 0)
                        errs.push_back("a second trace gave another SVG");
                    kz_free(svg2);
                    kz_free(err2);
                }
            }
            if (err) errs.push_back("OK with an error message");
        } else if (st == KZ_CANCELLED) {
            if (cancel.after < 0) errs.push_back("cancelled without being asked");
            if (svg) errs.push_back("cancelled with an SVG");
        } else if (st == KZ_ERROR) {
            // (a size that reaches into the mode field, even partly, hands over a mode that may be none)
            bool nonsense_mode = o.size > (int)offsetof(kz_options, mode) &&
                                 (o.size < (int)(offsetof(kz_options, mode) + sizeof(int)) || o.mode < 0 || o.mode > 6);
            // (Autotrace refuses a picture over 65,535 pixels wide or high, saying so)
            bool too_big_for_autotrace = (o.mode == KZ_AUTOTRACE || o.mode == KZ_CENTERLINE) && (p.w > 65535 || p.h > 65535) &&
                                         err && std::strstr(err, "65,535");
            if ((!nonsense_mode && !too_big_for_autotrace) || !err)
                errs.push_back(std::string("error: ") + (err ? err : "(no message)"));
        } else {
            errs.push_back("unknown status " + std::to_string(st));
        }
        if (cancel.backwards) errs.push_back("progress went backwards or out of 0..1");
        kz_free(svg);
        kz_free(err);

        // preview: exactly w*h*3 bytes (an exactly sized buffer: AddressSanitizer catches more)
        if (rnd(r, 0, 2) == 0) {
            std::vector<unsigned char> out((size_t)p.w * p.h * 3);
            int ps = kz_preview(p.px.data(), p.w, p.h, p.stride, &o, out.data());
            if (ps != KZ_OK && o.mode >= 0 && o.mode <= 6) errs.push_back("preview failed");
        }
        // the palette: in range, with odd buffers; then edits on its own colors trace (recolored,
        // left out, merged) to an SVG whose fills are its colors or the new ones
        if (rnd(r, 0, 2) == 0 && o.size == (int)sizeof(o)) {
            int maxn = rnd(r, 0, 4) == 0 ? rnd(r, 0, 2) : 256;
            std::vector<unsigned char> rgb((size_t)std::max(1, maxn) * 3);
            std::vector<long long> counts((size_t)std::max(1, maxn));
            int n = -1;
            std::vector<int> isbg((size_t)std::max(1, maxn));
            std::vector<unsigned char> mask((size_t)p.w * p.h);
            int ps = kz_palette(p.px.data(), p.w, p.h, p.stride, &o, rgb.data(), rnd(r, 0, 3) ? counts.data() : nullptr,
                                rnd(r, 0, 1) ? isbg.data() : nullptr, rnd(r, 0, 1) ? mask.data() : nullptr, maxn, &n);
            if (ps == KZ_OK && (n < 0 || n > maxn)) errs.push_back("palette: a count out of range");
            if (ps == KZ_OK && n >= 2 && maxn == 256 && (o.mode == KZ_COLORS || o.mode == KZ_AUTOTRACE)) {
                kz_options e = o;
                std::vector<kz_color_edit> ed(3);
                for (int c = 0; c < 3; c++) {
                    ed[0].from[c] = rgb[c];                     // recolored
                    ed[0].to[c] = (unsigned char)rnd(r, 0, 255);
                    ed[1].from[c] = rgb[3 + c];                 // left out, or merged into the first
                    ed[1].to[c] = ed[0].to[c];
                    ed[2].from[c] = rgb[3 * (n - 1) + c];
                    ed[2].to[c] = rgb[3 * (n - 1) + c];
                }
                ed[0].leave_out = 0;
                ed[1].leave_out = rnd(r, 0, 1);
                ed[2].leave_out = 0;
                for (auto &x : ed) {
                    x.where = rnd(r, 0, 2);     // (everywhere, inside, or the background)
                }
                e.edits = ed.data();
                e.nedits = 3;
                char *svg3 = nullptr, *err3 = nullptr;
                int n3 = 0;
                bool refused = (e.mode == KZ_AUTOTRACE || e.mode == KZ_CENTERLINE) && (p.w > 65535 || p.h > 65535);
                if (kz_trace(p.px.data(), p.w, p.h, p.stride, &e, nullptr, nullptr, &svg3, &n3, &err3) !=
                    (refused ? KZ_ERROR : KZ_OK))
                    errs.push_back(std::string("trace with edits failed: ") + (err3 ? err3 : ""));
                else if (!refused) {
                    kz_options eff = e;
                    eff.scans = std::max(2, std::min(256, eff.scans));
                    check_svg(svg3, p, n3, eff, errs);
                }
                kz_free(svg3);
                kz_free(err3);
            }
        }
        // auto: settings in range
        if (rnd(r, 0, 2) == 0) {
            kz_options a;
            kz_auto_info info;
            info.size = rnd(r, 0, 1) ? (int)sizeof(info) : rnd(r, 0, (int)sizeof(info));
            if (kz_auto(p.px.data(), p.w, p.h, p.stride, &a, &info) != KZ_OK) errs.push_back("auto failed");
            else if (a.mode < 0 || a.mode > 6 || a.scans < 2 || a.scans > 64 || a.remove_background < 0 ||
                     a.remove_background > 2 || !(a.threshold >= 0 && a.threshold <= 1))
                errs.push_back("auto picked settings out of range");
            // (1.5.7) Auto in a given mode: keeps it, settings in range; a mode that isn't one: refused
            int want = rnd(r, -1, 6);
            kz_options am;
            kz_default_options(&am);
            if (kz_auto_for(p.px.data(), p.w, p.h, p.stride, want, &am, &info) != KZ_OK)
                errs.push_back("auto in a mode failed");
            else if ((want >= 0 && am.mode != want) || am.scans < 2 || am.scans > 64 ||
                     !(am.threshold >= 0 && am.threshold <= 1))
                errs.push_back("auto in mode " + std::to_string(want) + " picked " + std::to_string(am.mode) +
                               " or settings out of range");
            if (kz_auto_for(p.px.data(), p.w, p.h, p.stride, rnd(r, 0, 1) ? 7 : -2, &am, &info) != KZ_ERROR)
                errs.push_back("auto took a mode that isn't one");
        }

        double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        slowest = std::max(slowest, secs);
        if (secs > limit) errs.push_back("took " + std::to_string(secs) + " s");
        else if (secs > limit / 4)  // (named, to see what's slow before it's too slow)
            std::printf("  slow: step %ld (%s %dx%d, mode %d, scans %d) %.1f s\n", step, p.kind.c_str(), p.w, p.h,
                        o.mode, o.scans, secs);

        if (!errs.empty() && std::getenv("KZ_DUMP")) {
            // the picture as a PAM file (RGBA), to look at the failure
            FILE *f = std::fopen(std::getenv("KZ_DUMP"), "wb");
            std::fprintf(f, "P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n", p.w, p.h);
            for (int y = 0; y < p.h; y++) std::fwrite(&p.px[(size_t)y * p.stride], 4, p.w, f);
            std::fclose(f);
        }
        for (auto const &e : errs) {
            std::printf("FAIL seed %llu step %ld (%s %dx%d stride %d, mode %d, scans %d, bg %d): %s\n",
                        (unsigned long long)seed, step, p.kind.c_str(), p.w, p.h, p.stride, o.mode, o.scans,
                        o.remove_background, e.c_str());
        }
        failures += !errs.empty();
        if ((step + 1) % 500 == 0) {
            std::printf("  %ld steps, %d failed, slowest %.2f s\n", step + 1, failures, slowest);
            std::fflush(stdout);
        }
    }
    std::printf("%s: %d failed steps, slowest %.2f s\n", failures ? "FAILED" : "PASSED", failures, slowest);
    return failures ? 1 : 0;
}
