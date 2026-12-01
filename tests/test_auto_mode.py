"""1.5.7 (the owner, on a drawing of white, gray areas and thin black lines traced in Black and
white: lines broken, and the DXF wasn't just lines): Auto settings in the mode shown, its
Black and white and Centerline threshold under the gray, Centerline tracing what's darker than
Threshold (gray left out) with each line's width, strokes drawn as wide as they are (window,
PDF, EPS), and the ranges of the number boxes beside them."""

import os
import re
import tempfile
import unittest

from tests import helpers  # noqa: F401 (Qt first)
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QImage, QPainter, QPen
from PySide6.QtWidgets import QApplication

from kanzonassvg import app, engine, export, image, tracing
from tests.helpers import render

LIGHT_GRAY, MID_GRAY = QColor(214, 214, 214), QColor(180, 180, 180)


def drawing(ink=QColor(25, 25, 25), paper=QColor("white"), font="DejaVu Sans"):
    """A wiring diagram's kind of drawing: paper, two gray areas, thin anti-aliased lines (1 and
    0.8 pixels), boxes, a circle, dashes and text (in <font>, or what the system has instead)."""
    img = QImage(400, 300, QImage.Format.Format_RGB32)
    img.fill(paper)
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    p.fillRect(QRectF(20, 10, 24, 280), LIGHT_GRAY)
    p.fillRect(QRectF(80, 200, 200, 18), MID_GRAY)
    for width, y in ((1.0, 40), (0.8, 70), (1.0, 100)):
        p.setPen(QPen(ink, width))
        p.drawLine(QPointF(60, y), QPointF(380, y))
    p.setPen(QPen(ink, 1.0))
    p.drawLine(QPointF(32, 5), QPointF(32, 295))          # a line across the light gray
    for k in range(5):
        p.drawRect(QRectF(300, 120 + k * 30, 24, 22))
    p.drawEllipse(QPointF(150, 150), 30, 30)
    dash = QPen(ink, 1.0)
    dash.setStyle(Qt.PenStyle.DashLine)
    p.setPen(dash)
    p.drawRect(QRectF(80, 120, 120, 60))
    p.setPen(QPen(ink, 1.0))
    p.setFont(QFont(font, 9))
    p.drawText(QPointF(210, 140), "Opto Output 1")
    p.end()
    return image.to_rgba(img)


def lum(c):
    return (c.red() + c.green() + c.blue()) / 3


def line_and_gray(img):
    """The drawing's line pixels (clearly dark) and its flat gray pixels."""
    w, h = img.width(), img.height()
    lines, gray = [], []
    for y in range(2, h - 2):
        for x in range(2, w - 2):
            v = lum(img.pixelColor(x, y))
            if v < 140:
                lines.append((x, y))
            elif 170 <= v <= 220 and all(abs(lum(img.pixelColor(x + dx, y + dy)) - v) < 1
                                         for dx in (-2, 0, 2) for dy in (-2, 0, 2)):
                gray.append((x, y))
    return lines, gray


def coverage(pic, points, near=0):
    """The share of points the drawn picture is dark at (or within <near> pixels of)."""
    w, h = pic.width(), pic.height()
    hit = 0
    for x, y in points:
        if any(lum(pic.pixelColor(xx, yy)) < 160
               for yy in range(max(0, y - near), min(h, y + near + 1))
               for xx in range(max(0, x - near), min(w, x + near + 1))):
            hit += 1
    return hit / max(1, len(points))


class TestAutoInTheModeShown(unittest.TestCase):
    def test_keeps_the_mode(self):
        img = drawing()
        anymode, _ = engine.auto(*image.pixels(img))
        self.assertEqual(anymode.mode, engine.COLORS)       # (Auto for new pictures still picks one)
        for mode in sorted(engine.MODE_NAMES):
            o, info = engine.auto(*image.pixels(img), mode=mode)
            self.assertEqual(o.mode, mode, engine.MODE_NAMES[mode])
            self.assertGreaterEqual(o.scans, 2)
            self.assertEqual(info.enlarge, 4)               # (line art: enlarged 4 times, any mode)

    def test_black_and_white_keeps_the_lines_and_leaves_out_the_gray(self):
        img = drawing()
        lines, gray = line_and_gray(img)
        o, info = engine.auto(*image.pixels(img), mode=engine.BRIGHTNESS)
        # just under the darker gray (180 of 255: 0.70), well over 0.45
        self.assertTrue(0.6 <= o.threshold < 180 / 256, o.threshold)
        self.assertFalse(o.invert)
        res = tracing.trace_image(img, tracing.as_panel_shows(o), info.enlarge)
        pic = render(res.svg, img.width(), img.height())
        self.assertGreater(coverage(pic, lines), 0.95)
        self.assertEqual(coverage(pic, gray), 0)
        # the default the owner had (0.45) lost most of the lines
        res = tracing.trace_image(img, engine.Options(mode=engine.BRIGHTNESS, threshold=0.45), 4)
        self.assertLess(coverage(render(res.svg, img.width(), img.height()), lines), 0.6)

    def test_light_lines_on_dark_paper_invert(self):
        img = drawing(ink=QColor(235, 235, 235), paper=QColor(20, 20, 30))
        o, _ = engine.auto(*image.pixels(img), mode=engine.CENTERLINE)
        self.assertTrue(o.invert)
        self.assertTrue(0.2 < o.threshold < 0.9, o.threshold)

    def test_a_photo_splits_its_brightness(self):
        img = image.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reference", "starry-night.jpg"))
        o, _ = engine.auto(*image.pixels(img), mode=engine.BRIGHTNESS)
        self.assertTrue(0.2 < o.threshold < 0.8, o.threshold)

    def test_window_auto_settings_keeps_the_mode(self):
        w = app.MainWindow()
        folder = tempfile.mkdtemp()
        from PySide6.QtCore import QSettings
        w.qs = QSettings(os.path.join(folder, "s.ini"), QSettings.Format.IniFormat)
        try:
            w.set_image(drawing(), None)
            self.settle(w)
            self.assertEqual(w.job.options.mode, engine.COLORS)     # a new picture: Auto picks the mode
            s = w.settings
            for mode in (engine.BRIGHTNESS, engine.CENTERLINE, engine.GRAYS):
                s.mode.setCurrentIndex(s.mode.findData(mode))
                self.settle(w)
                w.auto_settings()
                self.settle(w)
                self.assertEqual(s.current_mode(), mode, engine.MODE_NAMES[mode])
                self.assertEqual(w.job.options.mode, mode)
                self.assertEqual(w.job.options, s.options())          # (the SVG shown is the panel's)
                if mode in app.DARK_MODES:
                    self.assertTrue(0.6 <= s.threshold.value() <= 0.7, s.threshold.value())
                    self.assertIn("darker than" if mode == engine.CENTERLINE else "threshold", w.status.text())
        finally:
            w.close()

    def settle(self, w, limit=60):
        import time
        end = time.time() + limit
        while time.time() < end:
            QApplication.processEvents()
            if not w.loading() and w.worker is None and not w.timer.isActive() and w.result is not None:
                return
            time.sleep(0.01)
        self.fail("tracing didn't settle")


class TestCenterline(unittest.TestCase):
    def test_lines_darker_than_threshold_gray_left_out(self):
        # (in three kinds of font: the first Windows build had another font for "DejaVu Sans", whose
        # thin strokes made the lines' color lighter, and lines drawn in it at their own width
        # weren't dark enough to count: where the strokes are is measured on them drawn black and
        # 2 pixels wide, their color on its own)
        for font in ("DejaVu Sans", "serif", "monospace"):
            with self.subTest(font=font):
                img = drawing(font=font)
                lines, gray = line_and_gray(img)
                o, info = engine.auto(*image.pixels(img), mode=engine.CENTERLINE)
                res = tracing.trace_image(img, tracing.as_panel_shows(o), info.enlarge)
                self.assertNotIn("fill:#", res.svg)          # only strokes: lines, for CAD
                bold = re.sub(r"stroke:#[0-9a-f]{6}(;stroke-width:[0-9.]+)?", "stroke:#000000;stroke-width:%d" % (2 * res.factor),
                              res.svg)
                pic = render(bold, img.width(), img.height())
                widths = [float(v) for v in re.findall(r"stroke-width:([0-9.]+)", res.svg)]
                about = ("threshold %.3f, enlarged %d, %d strokes, widths %s, colors %s, %d nodes"
                         % (o.threshold, res.factor, res.shapes, sorted(widths)[:3] + sorted(widths)[-3:],
                            sorted(set(re.findall(r"stroke:#([0-9a-f]{6})", res.svg))), res.nodes))
                self.assertGreater(coverage(pic, lines, near=1), 0.95, about)
                self.assertEqual(coverage(pic, gray), 0, about)   # (two colors picked put the mid gray in)
                # each line its own width, round ends, and the lines' own color (near the ink, not gray)
                self.assertTrue(widths, about)
                self.assertIn("stroke-linecap:round", res.svg)
                for c in re.findall(r"stroke:#([0-9a-f]{6})", res.svg):
                    self.assertLess(max(int(c[i:i + 2], 16) for i in (0, 2, 4)), 0x50, about)

    def test_without_line_widths_one_unit(self):
        img = drawing()
        res = tracing.trace_image(img, engine.Options(mode=engine.CENTERLINE, threshold=0.67, preserve_width=False), 1)
        self.assertNotIn("stroke-width", res.svg)

    def test_dxf_is_open_lines(self):
        import ezdxf
        img = drawing()
        o, info = engine.auto(*image.pixels(img), mode=engine.CENTERLINE)
        res = tracing.trace_image(img, tracing.as_panel_shows(o), info.enlarge)
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "out.dxf")
            data = export.to_dxf(res.svg)
            with open(path, "wb") as f:
                f.write(data if isinstance(data, bytes) else data.encode("ascii"))
            doc = ezdxf.readfile(path)
            ents = list(doc.modelspace())
            self.assertTrue(ents)
            for e in ents:
                self.assertEqual(e.dxftype(), "POLYLINE")
                self.assertFalse(e.is_closed)


class TestStrokeWidths(unittest.TestCase):
    SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="40" viewBox="0 0 100 40">'
           '<path style="fill:none;stroke:#000000%s" d="M10,20L90,20"/></svg>')

    def drawn_rows(self, svg):
        out = QImage(100, 40, QImage.Format.Format_ARGB32_Premultiplied)
        out.fill(Qt.GlobalColor.white)
        engine.Drawing(svg).render_image(out, 0, 0, 100, 40)
        return [y for y in range(40) if lum(out.pixelColor(50, y)) < 128]

    def test_the_window_draws_the_width(self):
        self.assertLessEqual(len(self.drawn_rows(self.SVG % "")), 1)
        rows = self.drawn_rows(self.SVG % ";stroke-width:8;stroke-linecap:round")
        self.assertTrue(7 <= len(rows) <= 9, rows)

    def test_round_ends_and_no_gaps_on_curves(self):
        # a thick curve, drawn as many short pieces: the same as Qt draws it (with round joins)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">'
               '<path style="fill:none;stroke:#000000;stroke-width:24;stroke-linecap:round;stroke-linejoin:round" '
               'd="M40,100C40,30 160,30 160,100C160,170 60,170 60,120"/></svg>')
        mine = QImage(200, 200, QImage.Format.Format_ARGB32_Premultiplied)
        mine.fill(Qt.GlobalColor.white)
        engine.Drawing(svg).render_image(mine, 0, 0, 200, 200)
        qt = render(svg, 200, 200)
        off = sum(1 for y in range(200) for x in range(200)
                  if abs(lum(mine.pixelColor(x, y)) - lum(qt.pixelColor(x, y))) > 64)
        self.assertLess(off / 40000, 0.004, "%d pixels off" % off)

    def test_pdf_and_eps_keep_the_width(self):
        import zlib
        svg = self.SVG % ";stroke-width:8.5"
        pdf = export.to_pdf(svg)
        stream = zlib.decompress(pdf.split(b"stream\n")[1].split(b"\nendstream")[0]).decode()
        self.assertIn(" RG 8.5 w", stream)
        self.assertIn("8.5 setlinewidth", export.to_eps(svg).decode())


class TestRanges(unittest.TestCase):
    def test_beside_each_box(self):
        s = app.Settings()
        try:
            want = {s.scans: "2–64", s.threshold: "0–1", s.speckles: "0–1000",
                    s.corners: "0–1.34", s.tolerance: "0–5", s.error: "0.1–10",
                    s.filters: "0–20", s.size_width: "0.01–100000"}
            for box, text in want.items():
                self.assertEqual(s.ranges[box].text(), text)
                self.assertIn("From %s to %s" % tuple(text.split("–")), box.toolTip())
            # (the saved width's range comes and goes with its box)
            s.size_unit.setCurrentIndex(s.size_unit.findData(export.IN))
            self.assertFalse(s.ranges[s.size_width].isHidden())
            s.size_unit.setCurrentIndex(s.size_unit.findData(export.PX))
            self.assertTrue(s.ranges[s.size_width].isHidden())
        finally:
            s.deleteLater()


if __name__ == "__main__":
    unittest.main()
