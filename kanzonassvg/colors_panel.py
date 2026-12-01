"""The Colors panel: the colors a trace uses, to change, merge or leave out before tracing.

The edits are kept as (original color, new color or None, where) and handed to the engine with
the other settings (engine.Options.edits): each traced color takes the edit whose original is
nearest (within engine.EDIT_MATCH levels), so they still apply when the colors are picked again
(another number of colors, Smooth, a crop) and a color comes back a level or two off. The
background (the background color's area reaching the edge, or the transparent part) is a swatch
of its own, so that color inside the picture is edited apart from it (engine.BACKGROUND,
engine.INSIDE). They're for the picture shown: a new picture starts without them.
"""

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QApplication, QColorDialog, QGridLayout, QGroupBox, QHBoxLayout, QLabel, QMenu, \
    QPushButton, QToolButton, QVBoxLayout, QWidget

from kanzonassvg import engine, i18n
from kanzonassvg.i18n import tr

COLUMNS = 6
SWATCH = 30
# the background color's areas inside the picture get a swatch of their own unless they're this
# small a part of it (stray pixels: they go with the background's swatch, and its edits)
TINY_INSIDE = 0.0005
# selected swatches: a thick frame in the highlight color
SWATCH_STYLE = ("QToolButton { border: 3px solid transparent; padding: 0px; } "
                "QToolButton:checked { border: 3px solid palette(highlight); }")


def ctrl_held():
    """Ctrl (on a Mac, Command) is held: a click adds to the selection."""
    return bool(QApplication.keyboardModifiers() & Qt.KeyboardModifier.ControlModifier)


def hex_of(rgb):
    return "#%02x%02x%02x" % tuple(rgb)


def swatch_icon(rgb, left_out=False, background=False):
    pm = QPixmap(SWATCH, SWATCH)
    p = QPainter(pm)
    if left_out:
        # see-through: a checkerboard, crossed out
        for y in range(0, SWATCH, 6):
            for x in range(0, SWATCH, 6):
                p.fillRect(x, y, 6, 6, QColor(205, 205, 205) if (x + y) // 6 % 2 else QColor(255, 255, 255))
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(QPen(QColor(200, 30, 30), 3))
        p.drawLine(4, SWATCH - 4, SWATCH - 4, 4)
    else:
        p.fillRect(0, 0, SWATCH, SWATCH, QColor(*rgb))
    if background:
        # the background: a dashed frame inside, in a color that shows on it (the area around)
        dark = not left_out and sum(rgb) < 3 * 128
        p.setPen(QPen(QColor(255, 255, 255) if dark else QColor(60, 60, 60), 2, Qt.PenStyle.DashLine))
        p.drawRect(6, 6, SWATCH - 13, SWATCH - 13)
    p.setPen(QColor(120, 120, 120))
    p.drawRect(0, 0, SWATCH - 1, SWATCH - 1)
    p.end()
    return QIcon(pm)


class Group:
    """One swatch: palette colors traced as one color (merged, or alone), or one left out."""

    def __init__(self, color, left_out, background=False):
        self.color = color          # what it's traced as (its own color if not edited)
        self.left_out = left_out
        self.background = background
        self.members = []           # (original color, engine.INSIDE or engine.BACKGROUND)
        self.count = 0              # pixels


class ColorsPanel(QGroupBox):
    """changed: the edits changed (trace again). selection_changed: other swatches selected (or
    the same ones, edited). menu_requested: a swatch was right-clicked (where, on the screen)."""

    changed = Signal()
    selection_changed = Signal()
    menu_requested = Signal(object)

    def __init__(self):
        super().__init__(tr("Colors"))
        self.palette = []           # [((r, g, b), pixels, is_background)] of the last trace, before edits
        self.edits = []             # [((r, g, b), (r, g, b) or None, where)]
        self.groups = []
        self.buttons = []
        self.selected = set()       # the selected swatches' members: (original color, where)
        lay = QVBoxLayout(self)
        self.hint = QLabel(tr("Click a color to select it, Ctrl+click to select more (here, on the picture "
                           "or on the SVG): they're marked on the SVG. Then change, merge or leave them out, "
                           "or right-click for the same."))
        self.hint.setWordWrap(True)
        lay.addWidget(self.hint)
        self.grid_box = QWidget()
        self.grid = QGridLayout(self.grid_box)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setSpacing(3)
        # (at the top left, also when the box keeps room for more rows than it has: see _rebuild)
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        # all six columns always, each as wide as a swatch is on this system (its style's padding
        # varies): the box (and the panel) as wide with 3 colors as with 40
        for c in range(COLUMNS):
            self.grid.setColumnMinimumWidth(c, self.swatch_width())
        # and the spacing between them, also when some columns are empty (Qt leaves an empty
        # column's spacing out: with 3 colors the box needed 6 px less, the panel, which only
        # ever grows, grew once more colors came, and the Colors arrows moved: GitHub's Windows
        # machine caught it)
        self.grid_box.setMinimumWidth(COLUMNS * self.swatch_width() + (COLUMNS - 1) * self.grid.horizontalSpacing())
        lay.addWidget(self.grid_box)
        self.note = QLabel()
        self.note.setWordWrap(True)
        self.note.hide()
        lay.addWidget(self.note)
        row1, row2 = QHBoxLayout(), QHBoxLayout()
        self.b_change = QPushButton(tr("Change color..."))
        self.b_change.setToolTip(tr("Trace the selected colors as another color"))
        self.b_merge = QPushButton(tr("Merge"))
        self.b_merge.setToolTip(tr("Trace the selected colors as one color, picked from them (or another)"))
        self.b_out = QPushButton(tr("Leave out"))
        self.b_out.setToolTip(tr("Leave the selected colors out: the SVG is see-through there (again: put them back)"))
        self.b_reset = QPushButton(tr("Reset colors"))
        self.b_reset.setToolTip(tr("Undo the edits of the selected colors (none selected: of all)"))
        row1.addWidget(self.b_change)
        row1.addWidget(self.b_merge)
        row2.addWidget(self.b_out)
        row2.addWidget(self.b_reset)
        lay.addLayout(row1)
        lay.addLayout(row2)
        self.b_change.clicked.connect(lambda: self.change_color())     # (not clicked's checked flag)
        self.b_merge.clicked.connect(lambda: self.merge())               # (not clicked's checked flag)
        self.b_out.clicked.connect(self.leave_out)
        self.b_reset.clicked.connect(self.reset)
        self._rebuild()

    def swatch_width(self):
        """The width a swatch takes here (measured on one, styled as they are)."""
        probe = QToolButton()
        probe.setCheckable(True)
        probe.setIcon(swatch_icon((0, 0, 0)))
        probe.setIconSize(QSize(SWATCH, SWATCH))
        probe.setStyleSheet(SWATCH_STYLE)
        probe.ensurePolished()
        return probe.sizeHint().width()

    # what the trace gets

    def edits_tuple(self):
        return tuple(self.edits)

    def edited_count(self):
        """How many of the traced colors an edit changes or leaves out."""
        n = 0
        for color, where in self.entries():
            e = engine.edit_for(color, self.edits, where)
            if e is not None and (e[1] is None or tuple(e[1]) != tuple(color)):
                n += 1
        return n

    def entries(self):
        """The colors traced: [(color, where)] (the background's where: engine.BACKGROUND)."""
        return [(tuple(c), engine.BACKGROUND if bg else engine.INSIDE) for c, n, bg in self.palette if n > 0]

    def total(self):
        return sum(n for _c, n, _bg in self.palette) or 1

    def clear(self):
        """A new picture: no edits, no colors yet."""
        changed = bool(self.edits)
        self.edits, self.palette, self.selected = [], [], set()
        self.grid_box.setMinimumHeight(0)       # (compact again: see _rebuild)
        self._rebuild()
        return changed

    def set_palette(self, palette):
        """The colors the last trace used (engine.palette)."""
        self.palette = [(tuple(c), n, bool(bg)) for c, n, bg in (palette or [])]
        self._rebuild()

    # the swatches

    def _groups(self):
        """The swatches: colors traced as one (merged, or alone), the background always its own,
        each left out alone."""
        groups, by_color = [], {}
        total = self.total()
        bg_color = next((tuple(c) for c, n, bg in self.palette if bg and n > 0), None)
        tiny = None                 # (the background color's few pixels inside, if that's all)
        for color, count, bg in self.palette:
            if not bg and bg_color == tuple(color) and 0 < count < TINY_INSIDE * total:
                tiny = (tuple(color), count)
        for color, count, bg in self.palette:
            if count <= 0 or (tiny is not None and not bg and tuple(color) == tiny[0]):
                continue
            where = engine.BACKGROUND if bg else engine.INSIDE
            e = engine.edit_for(color, self.edits, where)
            left_out = e is not None and e[1] is None
            final = tuple(color) if e is None else tuple(e[1] or color)
            if left_out or bg:
                g = Group(final, left_out, bg)
                groups.append(g)
            else:
                g = by_color.get(final)
                if g is None:
                    g = by_color[final] = Group(final, False)
                    groups.append(g)
            g.members.append((tuple(color), where))
            g.count += count
            if bg and tiny is not None:
                g.members.append((tiny[0], engine.INSIDE))      # (edited with it)
                g.count += tiny[1]
        return groups

    def _rebuild(self):
        for b in self.buttons:
            # gone now (deleteLater alone left it shown until the event loop got to it)
            self.grid.removeWidget(b)
            b.hide()
            b.setParent(None)
            b.deleteLater()
        self.buttons = []
        self.groups = self._groups()
        total = self.total()
        present = {m for g in self.groups for m in g.members}
        self.selected &= present
        for i, g in enumerate(self.groups):
            b = QToolButton()
            b.setCheckable(True)
            b.setIcon(swatch_icon(g.color, g.left_out, g.background))
            b.setIconSize(QSize(SWATCH, SWATCH))
            b.setAutoRaise(False)
            b.setStyleSheet(SWATCH_STYLE)
            b.setChecked(bool(set(g.members) & self.selected))
            share = 100.0 * g.count / total
            first = g.members[0][0]
            if g.left_out:
                tip = tr("%s, left out (%s%% of the picture)") % (hex_of(first), i18n.decimal(share, 1))
            elif len(g.members) > 1:
                tip = tr("%s: %d colors merged (%s), %s%% of the picture") % (
                    hex_of(g.color), len(g.members), ", ".join(hex_of(m) for m, _w in g.members), i18n.decimal(share, 1))
            elif first != g.color:
                tip = tr("%s, traced as %s (%s%% of the picture)") % (hex_of(first), hex_of(g.color), i18n.decimal(share, 1))
            else:
                tip = tr("%s (%s%% of the picture)") % (hex_of(g.color), i18n.decimal(share, 1))
            if g.background:
                tip = tr("The background: %s. The same color inside the picture is a swatch of its own.") % tip
            b.setToolTip(tip)
            b.clicked.connect(lambda _checked=False, g=g: self.click_group(g, ctrl_held()))
            # right-click: the color commands for it (selected first, if it isn't already)
            b.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
            b.customContextMenuRequested.connect(lambda pos, g=g, b=b: self._swatch_menu(g, b.mapToGlobal(pos)))
            self.grid.addWidget(b, i // COLUMNS, i % COLUMNS)
            self.buttons.append(b)
        # The box keeps the height it has had for this picture: fewer colors (fewer rows) leave
        # room rather than pulling everything under it up, which moved the panel (and the Colors
        # arrows) under the mouse when it was scrolled to the bottom. A new picture: compact again.
        rows = (len(self.groups) + COLUMNS - 1) // COLUMNS
        if self.buttons:
            row_h = self.buttons[0].sizeHint().height() + self.grid.verticalSpacing()
            self.grid_box.setMinimumHeight(max(self.grid_box.minimumHeight(), rows * row_h))
        # edits that apply to no color now (the colors were picked again): kept, they apply again
        # if a matching color comes back
        used = {id(engine.edit_for(c, self.edits, w)) for c, w in self.entries()}
        unused = [e for e in self.edits if id(e) not in used]
        if unused and self.entries():
            if len(unused) == 1:
                self.note.setText(tr("1 color edit matches no color now (it applies again if the color comes "
                                     "back; Reset colors clears it)."))
            else:
                self.note.setText(tr("%d color edits match no color now (they apply again if the colors come "
                                     "back; Reset colors clears them).") % len(unused))
            self.note.show()
        else:
            self.note.hide()
        self._update_buttons()

    def click_group(self, g, add=False):
        """A click on a swatch (or on the picture or the SVG where it's traced): select just it,
        or with Ctrl held (add) add it to the selection, or take it out if it's in it."""
        members = set(g.members)
        if add:
            if members & self.selected:
                self.selected -= members
            else:
                self.selected |= members
        else:
            self.selected = members
        self.click_group_refresh()

    def _selected_groups(self):
        return [g for g in self.groups if set(g.members) & self.selected]

    def _swatch_menu(self, g, where):
        if not set(g.members) & self.selected:
            self.click_group(g)
        self.menu_requested.emit(where)

    def can(self):
        """What the selection allows: (change, merge, leave out or put back, put back, reset)."""
        sel = self._selected_groups()
        kept = [g for g in sel if not g.left_out]
        return (bool(kept), len(kept) >= 2, bool(sel), bool(sel) and all(g.left_out for g in sel), bool(self.edits))

    def selected_colors(self):
        """The colors the selected swatches are traced as (not those left out)."""
        return [g.color for g in self._selected_groups() if not g.left_out]

    def _update_buttons(self):
        change, merge, out, put_back, reset = self.can()
        self.b_change.setEnabled(change)
        self.b_merge.setEnabled(merge)
        self.b_out.setEnabled(out)
        self.b_out.setText(tr("Put back") if put_back else tr("Leave out"))
        self.b_reset.setEnabled(reset)
        self.selection_changed.emit()

    def group_at(self, color, background=False):
        """The swatch of the traced color nearest to <color> (a picture's pixel; in the
        background or not), or None."""
        if background:
            return next((g for g in self.groups if g.background), None)
        inside = [(c, w) for c, w in self.entries() if w == engine.INSIDE]
        if not inside:
            return None
        nearest = min(inside, key=lambda m: sum((a - b) ** 2 for a, b in zip(m[0], color)))
        return next((g for g in self.groups if nearest in g.members), None)

    def select_at(self, color, add=False, background=False):
        """Select the swatch of the traced color nearest to <color> (a picture's pixel; in the
        background or not) as a click on it does (add: Ctrl held). Returns its group."""
        g = self.group_at(color, background)
        if g is not None:
            self.click_group(g, add)
        return g

    def select_none(self):
        if self.selected:
            self.selected = set()
            self.click_group_refresh()

    def click_group_refresh(self):
        for grp, b in zip(self.groups, self.buttons):
            b.blockSignals(True)
            b.setChecked(bool(set(grp.members) & self.selected))
            b.blockSignals(False)
        self._update_buttons()

    # for Undo: the edits as they are, and put back

    def state(self):
        return tuple(self.edits)

    def set_state(self, edits):
        self.edits = list(edits)
        self._rebuild()

    # the edits

    def _set(self, member, to):
        """member ((original color, where)) is traced as <to> (None: left out)."""
        color, where = member
        self.edits = [e for e in self.edits if not (tuple(e[0]) == color and engine.edit_where(e) == where)]
        if to is None or tuple(to) != color:
            self.edits.append((color, None if to is None else tuple(to), where))
        elif engine.edit_for(color, self.edits, where) is not None:
            # back to its own color, but an edit made for a color a level or two off (or for
            # everywhere) would still apply: say "its own color" outright
            self.edits.append((color, color, where))

    def _drop(self, member):
        """No edit applies to member any more (also one made for a color a level or two off).
        One for everywhere is split: it stays for the other area."""
        color, where = member
        while True:
            e = engine.edit_for(color, self.edits, where)
            if e is None:
                return
            self.edits.remove(e)
            if engine.edit_where(e) == engine.EVERYWHERE:
                other = engine.BACKGROUND if where == engine.INSIDE else engine.INSIDE
                self.edits.append((tuple(e[0]), e[1], other))

    def _done(self):
        self._rebuild()
        self.changed.emit()

    def change_color(self, color=None):
        kept = [g for g in self._selected_groups() if not g.left_out]
        if not kept:
            return
        if color is None:
            picked = QColorDialog.getColor(QColor(*kept[0].color), self, tr("Trace the selected colors as"))
            if not picked.isValid():
                return
            color = (picked.red(), picked.green(), picked.blue())
        for g in kept:
            for m in g.members:
                self._set(m, color)
        self._done()

    def merge(self, target=None, where=None):
        """Trace the selected colors as one: <target>, or the one picked from a list of them
        (or another color), opened at <where> on the screen (or under the Merge button)."""
        kept = [g for g in self._selected_groups() if not g.left_out]
        if len(kept) < 2:
            return
        if target is None:
            target = self._pick_merge_color(kept, where)
            if target is None:
                return
        for g in kept:
            for m in g.members:
                self._set(m, target)
        self._done()

    def _pick_merge_color(self, kept, where=None):
        """The list Merge opens: each selected color (biggest first), and Another color..."""
        total = self.total()
        menu = QMenu(self)
        menu.addSection(tr("Merge into"))
        for g in sorted(kept, key=lambda g: -g.count):
            a = menu.addAction(swatch_icon(g.color, background=g.background), "%s  (%s%%)%s" % (
                hex_of(g.color), i18n.decimal(100.0 * g.count / total, 1), "  " + tr("background") if g.background else ""))
            a.setData(list(g.color))       # (the color on the action: wrappers of it compare unequal)
        menu.addSeparator()
        other = menu.addAction(tr("Another color..."))
        other.setData("other")
        if where is None:
            where = self.b_merge.mapToGlobal(self.b_merge.rect().bottomLeft())
        chosen = self.open_menu(menu, where)
        if chosen is None:
            return None
        if chosen.data() == "other":
            picked = QColorDialog.getColor(QColor(*kept[0].color), self, tr("Merge the selected colors into"))
            return (picked.red(), picked.green(), picked.blue()) if picked.isValid() else None
        return tuple(chosen.data())

    def open_menu(self, menu, where):
        """Show menu at where and return the action chosen (None: none). (A test answers it.)"""
        return menu.exec(where)

    def leave_out(self):
        sel = self._selected_groups()
        if not sel:
            return
        if all(g.left_out for g in sel):
            for g in sel:                 # put back
                for m in g.members:
                    self._drop(m)
        else:
            for g in sel:
                for m in g.members:
                    self._set(m, None)
        self._done()

    def reset(self):
        sel = self._selected_groups()
        if sel:
            for g in sel:
                for m in g.members:
                    self._drop(m)
        else:
            self.edits = []
        self._done()

