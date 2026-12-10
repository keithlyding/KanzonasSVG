"""Help > User manual (F1): the Kanzonas help window (help_window.py, copied in from
Kanzonas-Site) with KanzonasSVG's manual written as its SPEC.md says, in English and Spanish,
and the All commands chapter made from the menus."""

import re
import unittest

from tests import helpers  # noqa: F401 (Qt first)
from PySide6.QtCore import QSettings
from PySide6.QtGui import QColor, QPalette

from kanzonassvg import app, help_window, i18n, manual
from kanzonassvg.help_es import HELP_HTML_ES

ID = re.compile(r"^[a-z]+(-[a-z]+)*$")


def heads(html):
    """[(level, id, name)] of the manual's chapters and topics."""
    return [(int(m.group(1)), m.group(2), m.group(3))
            for m in re.finditer(r'<h([23]) id="([^"]*)">(.*?)</h\1>', html, re.S)]


class TestManualText(unittest.TestCase):
    """The manual's HTML, as SPEC.md says it's written."""

    def check_manual(self, html, title):
        self.assertEqual(re.findall(r"<h1>(.*?)</h1>", html), [title])
        self.assertLess(html.index("<h1>"), html.index("<h2 "))
        # every chapter and topic has an id, and nothing else is a heading
        self.assertEqual(len(re.findall(r"<h[23][ >]", html)), len(heads(html)))
        self.assertNotRegex(html, r"<h[4-6]")
        ids = [i for _l, i, _n in heads(html)]
        self.assertEqual(len(ids), len(set(ids)), "an id used twice")
        for level, i, name in heads(html):
            self.assertRegex(i, ID)
            self.assertNotRegex(name, r"\d", "a number written in a heading: %s" % name)
        # no style sheets, scripts or inline styles: the look is the window's
        self.assertNotRegex(html, r"(?i)<style|<script|style=|<font")
        # links to topics go to topics that are there
        for target in re.findall(r'href="#([^"]+)"', html):
            self.assertIn(target, ids)
        # the keyboard shortcuts last (All commands is added after them), a two-column table
        self.assertEqual(heads(html)[-1][:2], (2, "shortcuts"))
        table = html[html.index('<h2 id="shortcuts">'):]
        self.assertTrue(all(len(re.findall("<t[dh]", row)) == 2 for row in re.findall(r"<tr>.*?</tr>", table)))
        # a tip, a where line and a shortcut are single paragraphs
        for cls in ("tip", "where", "shortcut"):
            for body in re.findall(r'<p class="%s">(.*?)</p>' % cls, html, re.S):
                self.assertNotIn("<p", body)

    def test_english(self):
        self.check_manual(manual.HELP_HTML, "KanzonasSVG user manual")

    def test_spanish(self):
        self.check_manual(HELP_HTML_ES, "Manual del usuario de KanzonasSVG")

    def test_the_same_ids_in_the_same_order(self):
        en = [(level, i) for level, i, _n in heads(manual.HELP_HTML)]
        es = [(level, i) for level, i, _n in heads(HELP_HTML_ES)]
        self.assertEqual(en, es)
        self.assertGreater(len(en), 40)

    def test_commands_named_with_their_menu_in_bold(self):
        # (SPEC.md: <b>File &gt; Save as...</b>, never in italics)
        self.assertNotRegex(manual.HELP_HTML, r"<i>[A-Z][a-z]+ &gt;")
        self.assertIn("<b>File &gt; Save as SVG...</b>", manual.HELP_HTML)
        self.assertIn("<b>Archivo &gt; Guardar como SVG...</b>", HELP_HTML_ES)


class TestManualWindow(unittest.TestCase):
    def setUp(self):
        QSettings("Kanzonas", app.APP_NAME).clear()
        self.w = app.MainWindow()

    def tearDown(self):
        if self.w.help is not None:
            self.w.help.close()
        self.w.close()

    def test_opens_the_template_window(self):
        h = self.w.show_help()
        self.assertIsInstance(h, help_window.ManualDialog)
        self.assertEqual(h.windowTitle(), "KanzonasSVG user manual")
        self.assertEqual(h.title, "KanzonasSVG user manual")
        self.assertFalse(h.isModal())               # (the program can be used beside it)
        self.assertTrue(h.isVisible())
        ids = [c.id for c in h.chapters]
        self.assertEqual(ids[-2:], ["shortcuts", "commands"])
        self.assertEqual(h.chapters[-1].title, "All commands")
        self.assertEqual(len(h.chapters), len(re.findall('<h2 id=', manual.HELP_HTML)) + 1)
        self.assertEqual(h.contents.topLevelItemCount(), len(h.chapters) + 1)    # (+ Contents)

    def test_f1_and_the_menu_open_one_window(self):
        self.assertEqual(self.w.a_help.text(), "User manual")
        self.assertEqual(self.w.a_help.shortcut().toString(), "F1")
        self.w.a_help.trigger()
        h = self.w.help
        self.assertIsNotNone(h)
        h.close()
        self.assertFalse(h.isVisible())
        self.w.a_help.trigger()                     # (asked for again: the same window, shown)
        self.assertIs(self.w.help, h)
        self.assertTrue(h.isVisible())
        self.assertIs(self.w.show_help(), h)

    def test_a_topic_and_a_link(self):
        h = self.w.show_help()
        self.assertTrue(h.show_topic("Snap shapes"))
        self.assertEqual(h.chapters[h.current].id, "settings")
        self.assertFalse(h.show_topic("Nothing called this"))
        from PySide6.QtCore import QUrl
        h._link(QUrl("#erasing"))
        self.assertEqual(h.chapters[h.current].id, "picture-and-colors")

    def test_search(self):
        h = self.w.show_help()
        h.find.setText("dxf")
        self.assertTrue(h.find_next())
        n = len(h.matches)
        self.assertGreater(n, 5)
        self.assertEqual(h.count.text(), "1 of %d" % n)
        self.assertEqual(h.text.textCursor().selectedText().lower(), "dxf")
        h.find.setText("zzqqxx")
        self.assertFalse(h.find_next())
        self.assertEqual(h.count.text(), "Not found")

    def test_the_text_size_is_remembered(self):
        h = self.w.show_help()
        size = h.size
        h.text_size(1)
        self.assertEqual(int(self.w.qs.value("help/text_size")), h.size)
        self.assertGreater(h.size, size)
        h.close()
        self.w.help = None
        h2 = self.w.show_help()
        self.assertEqual(h2.size, h.size)

    def test_dark_follows_the_window(self):
        h = self.w.show_help()
        pal = QPalette(self.w.palette())
        old = QPalette(self.w.palette())
        try:
            pal.setColor(QPalette.ColorRole.Window, QColor("#202020"))
            self.w.setPalette(pal)
            self.assertTrue(h.dark())
            pal.setColor(QPalette.ColorRole.Window, QColor("#f0f0f0"))
            self.w.setPalette(pal)
            self.assertFalse(h.dark())
        finally:
            self.w.setPalette(old)


class TestAllCommands(unittest.TestCase):
    """All commands: one table per menu, made from the menus when the manual opens (SPEC.md)."""

    def setUp(self):
        QSettings("Kanzonas", app.APP_NAME).clear()
        self.w = app.MainWindow()

    def tearDown(self):
        self.w.close()

    def test_every_command_says_what_it_does(self):
        # (its tooltip, on the ribbon too; a test fails if a command has none: SPEC.md)
        for mid, menu, rows in manual.menu_commands(self.w):
            for name, sub, _keys, what in rows:
                self.assertTrue(what, "%s > %s%s says only its name" % (menu, sub + " > " if sub else "", name))

    def test_every_menu_and_command_listed(self):
        menus = manual.menu_commands(self.w)
        self.assertEqual([m for m, _n, _r in menus], list(manual.MENU_IDS))
        listed = {(menu, name) for _m, menu, rows in menus for name, _s, _k, _w in rows}
        for ma in self.w.menuBar().actions():
            menu = ma.text().replace("&", "")
            for a in ma.menu().actions():
                if a.isSeparator():
                    continue
                if a.menu() is not None and a.menu() is not self.w.m_recent:
                    for b in a.menu().actions():
                        self.assertIn((menu, b.text().replace("&", "")), listed)
                else:
                    self.assertIn((menu, a.text().replace("&", "")), listed)
        body = manual.commands_html(self.w)
        self.assertEqual(len(re.findall('<h3 id="commands-', body)), len(manual.MENU_IDS))
        self.assertIn("<b>Save as DXF...</b>", body)
        self.assertIn("<b>English</b><br><small>Language</small>", body)
        self.assertIn("<td>Ctrl+Shift+S</td>", body)
        self.assertIn("For CAD, laser and cutting programs", body)
        self.assertNotIn("<b>Clear the list</b>", body)     # (Open recent's files aren't commands)
        # a table per menu: Command, Shortcut, What it does
        self.assertEqual(body.count("<th align=\"left\">Command</th><th align=\"left\">Shortcut</th>"
                                    "<th align=\"left\">What it does</th>"), len(manual.MENU_IDS))

    def test_in_spanish(self):
        i18n.use("es")
        try:
            w = app.MainWindow()
            try:
                h = w.show_help()
                self.assertEqual(h.windowTitle(), "Manual del usuario de KanzonasSVG")
                self.assertEqual(h.chapters[-1].title, "Todos los comandos")
                self.assertEqual(h.chapters[0].title, "Primeros pasos")
                self.assertIn("<b>Guardar como DXF...</b>", h.chapters[-1].body)
                self.assertEqual(h.prev_btn.text(), "← Capítulo anterior")
                for mid, menu, rows in manual.menu_commands(w):
                    for name, sub, _keys, what in rows:
                        self.assertTrue(what, "%s > %s" % (menu, name))
                h.find.setText("dxf")
                self.assertTrue(h.find_next())
                self.assertRegex(h.count.text(), r"^1 de \d+$")
                h.close()
            finally:
                w.close()
        finally:
            i18n.use("en")
            help_window.set_translator(i18n.tr)


if __name__ == "__main__":
    unittest.main()
