"""The command line: trace one or many pictures into SVG (or PDF, EPS, DXF) files."""

import argparse
import glob
import os
import sys

from kanzonassvg import APP_NAME, __version__, engine, export, image, tracing

MODE_HELP = (
    "colors (default), grays, steps (brightness steps), bw (black and white), edges, "
    "autotrace (colors with Autotrace), centerline (lines along the middle of strokes)"
)


def parser():
    p = argparse.ArgumentParser(
        prog="kanzonassvg-cli" if sys.platform == "win32" else "kanzonassvg",
        description="Turn pictures (PNG, JPEG, BMP, GIF, WebP, TIFF...) into SVG files (or PDF, EPS, DXF).",
        epilog="Examples:\n"
        "  kanzonassvg logo.png                  -> logo.svg, settings picked for it\n"
        "  kanzonassvg --colors 4 *.png -o out   -> out/<name>.svg for each\n"
        "  kanzonassvg --mode bw scan.jpg -o scan.svg\n"
        "  kanzonassvg logo.png -o logo.dxf --width 100mm   -> a DXF 100 mm wide\n"
        "  kanzonassvg --format pdf *.png -o pdfs\n"
        "  kanzonassvg logo.jpg -o logo.png --background remove --width 4in\n"
        "                                        -> a PNG 1200 pixels wide, transparent around it",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("inputs", nargs="+", metavar="PICTURE", help="pictures to trace (wildcards work)")
    p.add_argument("-o", "--output", metavar="PATH",
                   help="the file (one picture: its extension, .svg, .pdf, .eps, .dxf, .png or .jpg, picks the format), "
                   "or a folder for them (default: next to each picture)")
    p.add_argument("--format", choices=export.FORMATS, default=None,
                   help="save as this (default: the -o file's extension, or svg)")
    p.add_argument("--width", default=None, metavar="SIZE", type=width_size,
                   help="the saved width, like 4in or 100mm (the height follows; default: the picture's "
                   "pixels, 96 to the inch). A DXF is in mm, or in inches with an in width. A PNG or JPG is "
                   "the trace drawn at 300 pixels to the inch (at the picture's pixels without --width)")
    p.add_argument("-f", "--force", action="store_true", help="replace files that are already there")
    p.add_argument("--no-auto", action="store_true",
                   help="don't pick settings for each picture: use the defaults (8 colors, smoothed) and "
                   "the options given. Without it, each picture gets the settings that suit it (mode, "
                   "colors, smoothing, background, threshold, and for a drawing of thin lines, enlarging "
                   "4 times), and the options given replace them")
    p.add_argument("--mode", default=None, choices=sorted(engine.MODES_BY_NAME), help=MODE_HELP)
    p.add_argument("--colors", "--scans", type=int, default=None, metavar="N",
                   help="colors, grays or steps (2-256)")
    p.add_argument("--smooth", action=argparse.BooleanOptionalAction, default=None,
                   help="smooth noise before reducing colors (--no-smooth: don't)")
    p.add_argument("--tile", action="store_true", help="tile the color layers instead of stacking them")
    p.add_argument("--background", default=None, choices=["keep", "remove", "remove-all"],
                   help="the picture's background (the color around its edge): keep it, remove it around "
                   "the picture (that color inside shapes stays), or remove that color everywhere")
    p.add_argument("--remove-background", action="store_const", const="remove", dest="background",
                   help="the same as --background remove")
    p.add_argument("--threshold", type=float, default=None, metavar="0-1",
                   help="black and white, centerline: brightness cutoff (default 0.45; Auto picks one); edges: edge threshold (default 0.65)")
    p.add_argument("--invert", action="store_true", help="black and white, edges, centerline: trace the light parts")
    p.add_argument("--speckles", type=int, default=2, metavar="PX",
                   help="drop spots of up to this many pixels (default 2)")
    p.add_argument("--smooth-corners", type=float, default=1.0, metavar="0-1.34",
                   help="0 keeps every corner sharp, 1.34 rounds them (default 1)")
    p.add_argument("--no-optimize", action="store_true", help="don't join curve segments (bigger files)")
    p.add_argument("--tolerance", type=float, default=0.2, metavar="0-5",
                   help="how far joining segments may move the curve (default 0.2)")
    p.add_argument("--list-colors", action="store_true",
                   help="print the colors each picture would be traced with (and how much of it each covers), "
                   "to use with --recolor and --leave-out; writes no SVG")
    p.add_argument("--recolor", action="append", default=[], metavar="FROM=TO", type=recolor_pair,
                   help="trace the color nearest FROM (within %d levels) as TO, both #rrggbb; give it again for "
                   "more colors (colors recolored the same are merged into one)" % engine.EDIT_MATCH)
    p.add_argument("--leave-out", action="append", default=[], metavar="COLOR", type=rgb_color,
                   help="leave out the color nearest COLOR (#rrggbb): the SVG is see-through there")
    p.add_argument("--crop", default=None, metavar="X,Y,W,H", type=crop_box,
                   help="trace only this part of the picture: W x H pixels from X across and Y down "
                   "(the SVG is that size)")
    p.add_argument("--enlarge", default="auto", choices=["auto", "1", "2", "4"],
                   help="trace at this many times the size (auto: 2 for pictures under %d pixels)"
                   % tracing.AUTO_BELOW)
    p.add_argument("--error-threshold", type=float, default=2.0, metavar="PX",
                   help="Autotrace: how far a curve may be from the outline (default 2)")
    p.add_argument("--filter-iterations", type=int, default=4, metavar="N",
                   help="Autotrace: smoothing passes on outlines (default 4)")
    p.add_argument("--no-preserve-width", action="store_true", help="centerline: don't keep line widths")
    p.add_argument("--snap", action="store_true",
                   help="snap shapes: (all but) straight edges straight, level and upright ones exactly so, "
                   "round shapes perfect circles and ellipses (not in the Autotrace modes)")
    p.add_argument("-q", "--quiet", action="store_true", help="print only errors")
    p.add_argument("--version", action="version", version="%s %s" % (APP_NAME, __version__))
    return p


def options_from(args, picked=None):
    """The options for one picture: <picked> (Auto's, or the defaults) with the ones given."""
    base = picked or engine.Options()
    mode = engine.MODES_BY_NAME[args.mode] if args.mode else base.mode
    threshold = args.threshold
    if threshold is None:
        if mode == engine.EDGES:
            threshold = 0.65
        elif mode == base.mode:
            threshold = base.threshold
        else:
            threshold = 0.45
    return engine.Options(
        mode=mode,
        scans=args.colors if args.colors is not None else base.scans,
        smooth=args.smooth if args.smooth is not None else base.smooth,
        stack=not args.tile,
        remove_background={"keep": engine.BG_KEEP, "remove": engine.BG_REMOVE,
                           "remove-all": engine.BG_REMOVE_ALL}[args.background] if args.background
        else base.remove_background if mode in (engine.COLORS, engine.GRAYS, engine.BRIGHTNESS_STEPS) else 0,
        threshold=threshold,
        invert=args.invert or (base.invert and mode == base.mode and mode in (engine.BRIGHTNESS, engine.CENTERLINE)),
        speckles=args.speckles,
        smooth_corners=args.smooth_corners,
        optimize=not args.no_optimize,
        optimize_tolerance=args.tolerance,
        error_threshold=args.error_threshold,
        filter_iterations=args.filter_iterations,
        preserve_width=not args.no_preserve_width,
        edits=tuple(args.recolor) + tuple((c, None) for c in args.leave_out),
        snap=engine.SNAP_ALL if args.snap else 0,
    )


def expand(inputs):
    files = []
    for item in inputs:
        matches = [m for m in sorted(glob.glob(item)) if os.path.isfile(m)] if any(c in item for c in "*?[") else [item]
        if not matches:
            print("No pictures match %s" % item, file=sys.stderr)
        files.extend(matches)
    return files


def output_path(src, output, many, fmt="svg"):
    """Where src's trace goes (never over src: a PNG next to a PNG is <name>-traced.png, as in
    the window's Convert many pictures)."""
    from kanzonassvg import batch
    if not output:
        return batch.output_path(src, None, fmt)
    if many or os.path.isdir(output) or output.endswith(("/", "\\")):
        return batch.output_path(src, output, fmt)
    return output


_APP = None


def qt_app():
    """Qt's picture readers want an application (no window is shown)."""
    global _APP
    from PySide6.QtGui import QGuiApplication

    if QGuiApplication.instance() is None:
        if not os.environ.get("QT_QPA_PLATFORM"):
            # no screen needed: never fail for want of one (a server, a script over SSH)
            os.environ["QT_QPA_PLATFORM"] = "offscreen"
        _APP = QGuiApplication(["kanzonassvg"])
    return QGuiApplication.instance()


def rgb_color(text):
    """'#b2002d' (or 'b2002d') -> (178, 0, 45)."""
    t = text.strip().lstrip("#")
    if len(t) != 6 or any(c not in "0123456789abcdefABCDEF" for c in t):
        raise argparse.ArgumentTypeError("%r isn't a color: use #rrggbb, like #b2002d" % text)
    return tuple(int(t[i:i + 2], 16) for i in (0, 2, 4))


def recolor_pair(text):
    """'#b2002d=#00a000' -> ((178, 0, 45), (0, 160, 0))."""
    if "=" not in text:
        raise argparse.ArgumentTypeError("--recolor takes FROM=TO, like #b2002d=#00a000")
    a, b = text.split("=", 1)
    return rgb_color(a), rgb_color(b)


def width_size(text):
    """'4in', '100mm', '2.5 in' -> export.Size."""
    t = text.strip().lower().replace(" ", "")
    for unit in (export.IN, export.MM):
        if t.endswith(unit):
            try:
                return export.Size(unit, float(t[:-len(unit)]))
            except ValueError:
                break
    raise argparse.ArgumentTypeError("--width takes a width with in or mm, like 4in or 100mm")


def crop_box(text):
    """'X,Y,W,H' -> (x, y, w, h), whole pixels, W and H at least 1."""
    try:
        x, y, w, h = (int(v) for v in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError("--crop takes X,Y,W,H in whole pixels, like 10,20,300,200")
    if x < 0 or y < 0 or w < 1 or h < 1:
        raise argparse.ArgumentTypeError("--crop: X and Y can't be negative, W and H must be at least 1")
    return x, y, w, h


def cropped(img, box):
    """The part of img box names (cut to the picture); ImageError if none of it is in it."""
    from PySide6.QtCore import QRect

    r = QRect(*box).intersected(QRect(0, 0, img.width(), img.height()))
    if r.isEmpty():
        raise image.ImageError("--crop %d,%d,%d,%d is outside the picture (%d x %d)" % (box + (img.width(), img.height())))
    return img.copy(r)


def list_colors(src, img, options, enlarge):
    """--list-colors: the colors a trace of img with options uses, biggest first."""
    work = image.scaled(img, tracing.enlarge_factor(enlarge, img.width(), img.height()))
    colors = engine.palette(*image.pixels(work), options=options)
    if not colors:
        print("%s: %s mode traces no colors to list" % (src, engine.MODE_NAMES[options.mode]))
        return
    total = sum(n for _c, n, _bg in colors) or 1
    print("%s: %d colors" % (src, len([1 for _c, n, bg in colors if n > 0 and not bg])))
    for c, n, bg in sorted(colors, key=lambda x: -x[1]):
        if n <= 0:
            continue
        e = engine.edit_for(c, options.edits, engine.BACKGROUND if bg else engine.INSIDE)
        what = "" if e is None else ("  -> left out" if e[1] is None else "  -> #%02x%02x%02x" % tuple(e[1]))
        print("  #%02x%02x%02x  %5.1f%%%s%s" % (c + (100.0 * n / total, "  (the background)" if bg else "", what)))


def run(argv):
    from kanzonassvg import i18n
    i18n.use("en")          # (the command line is in English, whatever the window's language)
    args = parser().parse_args(argv)
    qt_app()
    enlarge = tracing.AUTO if args.enlarge == "auto" else int(args.enlarge)
    files = expand(args.inputs)
    if not files:
        return 2
    many = len(files) > 1
    fmt = args.format
    if fmt is None:
        one_file = args.output and not many and not os.path.isdir(args.output) and not args.output.endswith(("/", "\\"))
        fmt = export.format_of(args.output) if one_file else "svg"
    size = args.width or export.PIXELS
    if many and args.output and not os.path.isdir(args.output):
        if os.path.exists(args.output):
            print("%s isn't a folder: with several pictures, -o names a folder." % args.output, file=sys.stderr)
            return 2
        os.makedirs(args.output)
    failed = 0
    for src in files:
        dst = output_path(src, args.output, many, fmt)
        try:
            if os.path.exists(dst) and not args.force:
                raise image.ImageError("%s is already there (use -f to replace it)" % dst)
            img = image.load(src)
            if args.crop:
                img = cropped(img, args.crop)
            note = ""
            enlarge_this = enlarge
            if args.no_auto:
                options = options_from(args)
            else:
                # (with --mode: the settings that suit the picture in that mode, as the window's
                # Auto settings command)
                picked, info = engine.auto(*image.pixels(img),
                                           mode=engine.MODES_BY_NAME[args.mode] if args.mode else None)
                options = options_from(args, tracing.as_panel_shows(picked))   # (as the window's)
                if args.enlarge == "auto" and info.enlarge:
                    enlarge_this = info.enlarge     # (line art: enlarged 4 times)
                note = ", %s" % ("black and white" if options.mode == engine.BRIGHTNESS
                                 else "%d %s" % (options.scans, engine.MODE_NAMES[options.mode]))
            if args.list_colors:
                list_colors(src, img, options, enlarge_this)
                continue
            res = tracing.trace_image(img, options, enlarge_this)
            export.write(dst, res.svg, fmt, size)
            if not args.quiet:
                print("%s -> %s (%d shapes, %d nodes, %.0f KB, %s, %.2f s%s%s)" % (
                    src, dst, res.shapes, res.nodes, os.path.getsize(dst) / 1024,
                    export.size_text(res.svg, size), res.seconds, note,
                    ", traced at %dx" % res.factor if res.factor != 1 else ""))
        except (image.ImageError, engine.TraceError, OSError) as e:
            failed += 1
            print("%s: %s" % (src, e), file=sys.stderr)
    return 1 if failed else 0
