// SPDX-License-Identifier: GPL-2.0-or-later
/*
 * KanzonasSVG engine: trace a bitmap into an SVG.
 *
 * A plain C interface, so that the app (Python, through ctypes) and anything else
 * can call it. The tracing is Inkscape's Trace Bitmap (Potrace and Autotrace), with
 * the quality and speed fixes made for KanzonasSVG; see README.md.
 */
#ifndef KANZONASSVG_KZSVG_H
#define KANZONASSVG_KZSVG_H

#ifdef _WIN32
#define KZ_API __declspec(dllexport)
#else
#define KZ_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* What to trace (Inkscape's Trace Bitmap modes). */
enum kz_mode {
    KZ_COLORS = 0,           /* Potrace, multiple scans: colors */
    KZ_GRAYS = 1,            /* Potrace, multiple scans: grays */
    KZ_BRIGHTNESS_STEPS = 2, /* Potrace, multiple scans: brightness steps */
    KZ_BRIGHTNESS = 3,       /* Potrace, single scan: brightness cutoff */
    KZ_EDGES = 4,            /* Potrace, single scan: edge detection */
    KZ_AUTOTRACE = 5,        /* Autotrace, colors */
    KZ_CENTERLINE = 6        /* Autotrace, centerline (strokes along the middle of lines) */
};

/* Background (kz_options.remove_background) */
enum kz_background {
    KZ_BG_KEEP = 0,       /* traced like any color */
    KZ_BG_REMOVE = 1,     /* left out around the picture; that color inside shapes stays */
    KZ_BG_REMOVE_ALL = 2  /* that color left out everywhere (gaps inside shapes see through too) */
};

/* Version of this struct: set kz_options.size to sizeof(kz_options). */
/*
 * A color edit (kz_options.edits): the trace's palette color nearest to <from> (within
 * KZ_EDIT_MATCH levels in each channel) is traced as <to> instead, or left out (see-through)
 * when <leave_out> is 1. Palette colors that end up the same are one layer (merged).
 * <where> says which areas: the background (the background color's area reaching the picture's
 * edge, or its transparent part: what Background: Remove leaves out), the rest, or both. Of the
 * edits that apply to a color there, the nearest wins (one for that area over one for both).
 */
#define KZ_EDIT_MATCH 24
enum kz_edit_where { KZ_EDIT_EVERYWHERE = 0, KZ_EDIT_INSIDE = 1, KZ_EDIT_BACKGROUND = 2 };
typedef struct kz_color_edit {
    unsigned char from[3];  /* the palette color, as kz_palette gave it (R, G, B) */
    unsigned char to[3];    /* the color to trace it as */
    int leave_out;          /* 1: leave its areas out */
    int where;              /* enum kz_edit_where (since 1.2.2; 0 is what the edits did before) */
} kz_color_edit;

typedef struct kz_options {
    int size;               /* sizeof(kz_options) */
    int mode;               /* enum kz_mode */
    int scans;              /* colors / grays / steps (multiple scans and Autotrace), 2..256 */
    int smooth;             /* multiple scans: edge-preserving smoothing first (1/0) */
    int stack;              /* multiple scans: stack scans (1) or tile them (0) */
    int remove_background;  /* enum kz_background: leave out the picture's background (the color most
                               of its edge has; brightness steps: the bottom layer) */
    double threshold;       /* brightness cutoff (0..1), edge detection threshold (0..1) */
    int invert;             /* single scan: trace the light parts instead */
    int speckles;           /* Potrace: drop shapes of up to this many pixels */
    double smooth_corners;  /* Potrace: corner threshold, 0 (sharp) .. 1.34 */
    int optimize;           /* Potrace: join curve segments (1/0) */
    double optimize_tolerance; /* Potrace: how far joining may move the curve, 0..5 */
    double error_threshold; /* Autotrace: fitting error, in pixels */
    int filter_iterations;  /* Autotrace: smoothing passes on outlines */
    int preserve_width;     /* Autotrace centerline: keep line widths (1/0) */
    int nedits;             /* colors, grays, Autotrace colors: how many color edits in <edits> */
    const kz_color_edit *edits;
    int snap;               /* Potrace: snap outlines to what they were drawn as (since 1.4): 1 straight
                               lines, 2 level and upright lines, 4 ellipses and circles; 7 all; 0 off */
} kz_options;

/* Fill <o> with the defaults (Inkscape's Trace Bitmap dialog defaults). */
KZ_API void kz_default_options(kz_options *o);

/* Called now and then with the fraction done (0..1). Return 0 to go on, anything else to stop. */
typedef int (*kz_progress_func)(double fraction, void *data);

/* Results of kz_trace. */
enum kz_status { KZ_OK = 0, KZ_CANCELLED = 1, KZ_ERROR = 2 };

/*
 * Trace an 8-bit RGBA image (non-premultiplied; transparent parts count as white),
 * <stride> bytes from one row to the next. On KZ_OK, *svg is a complete SVG document
 * (UTF-8, NUL-terminated): free it with kz_free. *nshapes, if given, gets the number
 * of <path> elements. On other results *svg is NULL and *error (if given) a message,
 * also freed with kz_free.
 */
KZ_API int kz_trace(const unsigned char *rgba, int width, int height, int stride, const kz_options *o,
                    kz_progress_func progress, void *progress_data, char **svg, int *nshapes, char **error);

/*
 * The image as it will be traced (colors reduced, or the black-and-white scan),
 * written to <rgb_out>: width*height*3 bytes, packed RGB. Returns KZ_OK or KZ_ERROR.
 */
KZ_API int kz_preview(const unsigned char *rgba, int width, int height, int stride, const kz_options *o,
                      unsigned char *rgb_out);

/*
 * The colors a trace with <o> uses (colors, grays and Autotrace colors; before any color
 * edits), darkest-first as the layers are, and how many pixels each has: up to <max> of them
 * into <rgb_out> (3 bytes each) and <counts> (may be NULL); *n is how many. The background
 * (see kz_color_edit) is one more, last, with <background> 1 for it (may be NULL); the count of
 * its color is then of the areas inside. <mask_out> (may be NULL; width x height bytes) gets 1
 * for the background's pixels, 0 for the rest. Fast after a trace of the same picture (the colors
 * are kept). Other modes: *n = 0 (and the mask all 0).
 */
KZ_API int kz_palette(const unsigned char *rgba, int width, int height, int stride, const kz_options *o,
                      unsigned char *rgb_out, long long *counts, int *background, unsigned char *mask_out,
                      int max, int *n);

/* What kz_auto found out about a picture (besides the settings it picked). */
typedef struct kz_auto_info {
    int size;               /* sizeof(kz_auto_info) */
    int colors;             /* colors chosen (or 2 for black and white) */
    int transparent;        /* the picture has transparent parts (1/0) */
    int noisy;              /* JPEG blotches, scan noise or texture found (1/0) */
    int photo;              /* too many colors to trace exactly: a photo or painting (1/0) */
    double wrong;           /* fraction of the picture's flat areas still off at that many colors */
    int line_art;           /* thin lines on a plain background (a drawing, a plan) (1/0) */
    int enlarge;            /* how much to enlarge it first: 4 for line art, 0 the usual (small pictures 2) */
} kz_auto_info;

/*
 * Recommended settings for a picture: fills <o> (mode, colors, smoothing, background,
 * threshold; the rest stays at the defaults) and, if given, <info>. Returns KZ_OK or KZ_ERROR.
 */
KZ_API int kz_auto(const unsigned char *rgba, int width, int height, int stride, kz_options *o,
                   kz_auto_info *info);

/*
 * The same for the given mode (enum kz_mode; -1: any, as kz_auto): the settings that suit the
 * picture traced that way (since 1.5.7): its number of colors (grays, steps), or for black and
 * white and centerline the threshold and invert.
 */
KZ_API int kz_auto_for(const unsigned char *rgba, int width, int height, int stride, int mode,
                       kz_options *o, kz_auto_info *info);

/*
 * Drawing an SVG this engine wrote, for showing it (fast, on several cores; through ctypes it
 * doesn't hold Python's lock, which Qt's SVG renderer does). kz_drawing_open parses it once
 * (NULL if it can't); kz_drawing_render draws its viewBox into the rectangle at (left, top),
 * target_width x target_height pixels, over what <out> already holds: width x height pixels,
 * <stride> bytes a row, premultiplied ARGB32 as Qt's QImage keeps it (B, G, R, A in memory).
 */
KZ_API void *kz_drawing_open(const char *svg);
KZ_API int kz_drawing_render(void *drawing, unsigned char *out, int width, int height, int stride, double left,
                             double top, double target_width, double target_height);
/* The same place drawn as outlines (View > Show outlines, since 1.4): each shape's outline one
 * pixel wide in dark gray over what's in <out>, and with <nodes> the points the paths go
 * through as small blue squares. */
KZ_API int kz_drawing_render_outlines(void *drawing, unsigned char *out, int width, int height, int stride,
                                      double left, double top, double target_width, double target_height, int nodes);
KZ_API void kz_drawing_close(void *drawing);

KZ_API void kz_free(void *p);

/* The engine's version, for example "1.0". */
KZ_API const char *kz_version(void);

#ifdef __cplusplus
}
#endif

#endif
