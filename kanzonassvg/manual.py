"""The user manual (Help > User manual, F1), shown in the Kanzonas help window
(help_window.py, the template copied in from Kanzonas-Site; its SPEC.md says how a manual is
written for it). HELP_HTML is the English manual, help_es.HELP_HTML_ES the Spanish one, with the
same chapter and topic ids in the same order. commands_html() makes the last chapter, All
commands, from the window's own menus when the manual opens."""

import html

from kanzonassvg.i18n import tr

HELP_HTML = """
<h1>KanzonasSVG user manual</h1>
<p>KanzonasSVG turns a picture (a logo, a drawing, a scan) into an SVG file: shapes instead of
pixels, sharp at any size. Edit the SVG afterwards in Inkscape, Illustrator or another vector
editor, cut it on a cutting machine, or open it in a CAD program.</p>
<p>Pick a chapter on the left, or type in the search box at the top (Ctrl+F) to find a word in
every chapter. The manual can stay open while you work.</p>

<h2 id="getting-started">Getting started</h2>

<h3 id="making-an-svg">Making an SVG</h3>
<ol>
<li>Open a picture: <b>File &gt; Open picture...</b> (Ctrl+O), drag a file into the window, or
copy a picture and use <b>File &gt; Paste picture</b> (Ctrl+V).</li>
<li>KanzonasSVG picks the settings that suit the picture (see <a href="#auto-settings">Auto
settings</a>) and traces it. The picture is on the left, the SVG on the right.</li>
<li>Change any setting on the right if you want: the SVG updates as you do.</li>
<li>Save it: <b>File &gt; Save as SVG...</b> (Ctrl+Shift+S), or as a PDF, EPS, DXF, PNG or
JPG file (see
<a href="#saving-a-file">Saving a file</a>). Or use <b>File &gt; Copy SVG</b> (Ctrl+Shift+C)
and paste it straight into Inkscape or another program.</li>
</ol>

<h3 id="the-window">The window</h3>
<p>The picture is on the left and the SVG traced from it in the middle; both zoom and move
together. The settings are in the panel on the right. The bar above the picture and the SVG
says what the tool that's on does and has its controls. The status bar at the bottom says what
was traced (how many shapes and nodes, how long it took) and what Auto settings picked.</p>

<h3 id="the-ribbon">The ribbon and the menus</h3>
<p class="shortcut">Ctrl+F1</p>
<p class="where">The ribbon at the top of the window; View &gt; Collapse the ribbon</p>
<p>The commands are on the ribbon, in three tabs: <b>Home</b> (opening, saving, Undo, Auto
settings and the tools), <b>Picture</b> (the tools, the color edits, the crop and the eraser)
and <b>View</b> (zoom, what's shown, help). The same commands are in the menus, by the same
names (the ribbon's are sometimes shorter), with their shortcuts. Hover over a button to see
what it does; a small arrow at the right end of a group lists the commands of that group used
less often.</p>
<p>Double-click a tab, or use <b>View &gt; Collapse the ribbon</b> (Ctrl+F1), to show only the
tabs' names; click a tab to open it again.</p>

<h3 id="opening-pictures">Opening pictures</h3>
<p class="shortcut">Ctrl+O</p>
<p class="where">Home tab, File; File menu</p>
<p><b>File &gt; Open picture...</b> opens a PNG, JPEG, BMP, GIF, WebP, TIFF or ICO picture.
You can also drag a picture file into the window, or copy a picture in another program and use
<b>File &gt; Paste picture</b> (Ctrl+V). Picking or dragging several pictures (or a folder)
opens <a href="#convert-many-pictures">Convert many pictures</a>.</p>
<p><b>File &gt; Open recent</b> (the arrow under <b>Open</b> on the ribbon) lists the last 10
pictures opened; <b>Clear the list</b> empties it.</p>

<h2 id="tracing">Tracing</h2>

<h3 id="auto-settings">Auto settings</h3>
<p class="shortcut">Ctrl+Shift+A</p>
<p class="where">Home tab, Trace; Trace &gt; Auto settings; the Auto settings button in the
settings panel</p>
<p><b>Trace &gt; Auto settings</b> picks the settings that suit the picture in the mode shown:
it never changes the <b>Mode</b> you picked.</p>
<ul>
<li>In <b>Black and white</b> and <b>Autotrace: centerline</b> it sets the <b>Threshold</b>
high enough to keep thin lines whole (their soft edges are lighter than their middle), but
under the darkest gray area of the picture, so shaded areas stay out. On light lines on a dark
background it turns <b>Invert</b> on.</li>
<li>In the other modes it picks how many colors, grays or steps: the fewest after which more
no longer make the SVG visibly closer to the picture. A logo or a flat illustration gets
exactly its colors, up to 64; a photo or a painting a number up to 16 that keeps the file
reasonable.</li>
<li>It turns <b>Smooth</b> on for a picture with JPEG blotches or scan noise, and sets
<b>Background</b> to <b>Remove</b> when the picture's background is transparent, so the
SVG's is too.</li>
<li>For <b>line art</b> (a plan, a drawing or a screenshot of one: thin lines on a plain
background) it keeps the lines' own colors, leaves <b>Smooth</b> off (it would wipe thin lines
out) and sets <b>Enlarge first</b> to 4 times, so lines a pixel or two wide trace as solid
shapes.</li>
<li>It puts the curve settings (<b>Speckles</b>, <b>Smooth corners</b>, <b>Optimize</b>,
<b>Tolerance</b>) back to the values that suit the picture.</li>
</ul>
<p>It sets every setting but <b>Snap shapes</b>, which stays as you set it. The status bar
says what it picked. Change anything after: Auto doesn't change it back.</p>

<h3 id="auto-settings-for-new-pictures">Auto settings for new pictures</h3>
<p class="where">Trace &gt; Auto settings for new pictures; the arrow of the Home tab's Trace
group</p>
<p><b>Trace &gt; Auto settings for new pictures</b> (on at first) runs Auto settings on every
picture you open or paste, and picks the mode as well: <b>Black and white</b> with its
<b>Threshold</b> for a scan of dark lines on a light page, otherwise one of the color modes.
Turn it off to keep your own settings for each new picture.</p>

<h3 id="modes">Modes</h3>
<p class="where">Mode, at the top of the settings panel</p>
<ul>
<li><b>Colors</b>: the picture in a few flat colors, one layer per color. Best for logos.
<b>Colors</b> under it sets how many (count the background too: a red logo on white is
2).</li>
<li><b>Grays</b>: the same in shades of gray.</li>
<li><b>Brightness steps</b>: layers of gray by brightness, from dark to light.</li>
<li><b>Black and white</b>: one black shape for everything darker than <b>Threshold</b>.</li>
<li><b>Edges</b>: the outlines of shapes, found by edge detection.</li>
<li><b>Autotrace: colors</b>: colors traced with Autotrace instead of Potrace: fewer, looser
curves.</li>
<li><b>Autotrace: centerline</b>: single lines along the middle of strokes (handwriting, line
art) instead of outlines: what CAD and cutting programs want from a drawing (saved as a DXF,
they are open polylines). Only what's darker than <b>Threshold</b> (lighter, with
<b>Invert</b>) becomes lines, so a drawing's gray areas are left out; the lines keep their
color.</li>
</ul>
<p>The two Autotrace modes trace pictures up to 65,535 pixels wide and high (the Potrace modes
have no such limit), and <b>Enlarge first</b> never goes past that.</p>
<p class="tip">A line thinner than a pixel can be as light as a gray area of the picture: then
no Threshold keeps the line and leaves out the gray. Enlarge the picture in a photo editor, or
erase the gray area (see <a href="#erasing">Erasing parts of the picture</a>).</p>

<h3 id="updating-the-svg">Updating the SVG</h3>
<p class="shortcut">F5</p>
<p class="where">Home tab, Trace; Trace menu</p>
<p>With <b>Trace &gt; Update automatically</b> on (at first), the SVG is traced again whenever
a setting changes. Turn it off to change several settings first, then use
<b>Trace &gt; Update now</b> (F5).</p>
<p>A big picture (over 3 megapixels) first shows a quick preview, traced from a smaller copy,
while the whole picture is traced; the status bar says so, and saving and <b>Copy SVG</b> wait
for the whole picture's SVG.</p>

<h2 id="settings">Settings</h2>

<h3 id="the-settings-panel">The settings panel</h3>
<p class="where">The right side of the window</p>
<p>The panel shows the settings of the mode chosen, in groups. Beside each number is its range
(as <i>0&#8211;1</i>), smallest to largest; its tooltip says it too. The settings are kept for
next time.</p>
<p>The mouse wheel scrolls the panel even over a number or a list in it: those change with the
wheel only once you've clicked into them.</p>

<h3 id="layers">Layers</h3>
<ul>
<li><b>Colors</b> (or <b>Grays</b>, <b>Steps</b>): how many to trace, the background
included.</li>
<li><b>Smooth</b>: evens out noise, JPEG blotches and texture before the colors are picked,
while keeping edges sharp.</li>
<li><b>Stack</b>: each color layer also covers the area of the layers above it, so no gaps
show between colors. Off: the layers are tiled side by side.</li>
<li><b>Background</b>: <b>Keep</b> traces the background like any color. <b>Remove</b> leaves
out the picture's background around the picture: its transparent part when its edge has one,
otherwise the color that most of its edge has, light or dark. The SVG is see-through there,
and that color inside shapes (the white inside a logo's letters) stays.
<b>Remove, also inside</b> leaves that color out everywhere, so gaps inside shapes are
see-through too.
(Brightness steps: the bottom layer is left out. Autotrace always leaves out white, or with
Remove, the background color, everywhere.)</li>
</ul>

<h3 id="threshold">Threshold and Invert</h3>
<p class="where">The Scan group (Black and white, Autotrace: centerline)</p>
<ul>
<li><b>Threshold</b>: everything darker than this is traced. For a drawing with gray areas,
<b>Auto settings</b> puts it just under the gray.</li>
<li><b>Invert</b>: traces the light parts instead of the dark ones.</li>
</ul>

<h3 id="curves">Curves</h3>
<ul>
<li><b>Speckles</b>: drops spots of up to this many pixels.</li>
<li><b>Smooth corners</b>: 0 keeps every corner sharp; higher rounds them off.</li>
<li><b>Optimize</b>: joins curve segments (smaller files); <b>Tolerance</b> is how far that may
move the curve.</li>
</ul>

<h3 id="snap-shapes">Snap shapes</h3>
<p class="where">The Curves group (not in the Autotrace modes)</p>
<p><b>Snap shapes</b> (off at first): edges that are all but straight become straight lines,
lines within 1.5 degrees of level or upright become exactly level or upright, and round shapes
within half a pixel of a circle or an ellipse (with level axes) become perfect ones. For
cutting machines, lasers, CAD and clean logos: fewer nodes, and square corners stay
square.</p>
<p>It can move an edge by up to half a pixel, and evens out art that was a little uneven on
purpose, so it's yours to turn on: Auto settings leaves it as it is.</p>

<h3 id="autotrace-settings">Autotrace settings</h3>
<p class="where">The Autotrace group (Autotrace: colors, Autotrace: centerline)</p>
<ul>
<li><b>Error threshold</b>: how far a curve may be from the outline, in pixels.</li>
<li><b>Filter passes</b>: how much outlines are smoothed before curves are fitted.</li>
<li><b>Keep line widths</b> (centerline): gives each line its width in the picture (the SVG's
stroke width, with round ends; the PDF and EPS too). Off: lines one pixel wide.</li>
</ul>

<h3 id="enlarge-first">Enlarge first</h3>
<p class="where">The Size group</p>
<p><b>Enlarge first</b> traces the picture at 2 or 4 times its size, for smoother curves on
small pictures. <b>Auto</b> does 2 times for pictures under 1000 pixels. The SVG keeps the
picture's size either way. A picture is never enlarged past 40 megapixels (a big picture gains
nothing from it); the status bar says how much it was.</p>

<h3 id="reset-settings">Reset settings</h3>
<p class="where">Trace &gt; Reset settings; the Reset settings button under the panel; the arrow
of the Home tab's Trace group</p>
<p><b>Trace &gt; Reset settings</b> puts every setting back to how it started, and clears the
color edits.</p>

<h2 id="picture-and-colors">The picture and its colors</h2>

<h3 id="the-tools">The tools</h3>
<p class="shortcut">Esc</p>
<p class="where">Home and Picture tabs, Tools; Trace menu</p>
<p>What a click or a drag on the picture does depends on the tool that's on, one of three. Esc
goes back to <b>Select colors</b>.</p>
<ul>
<li><b>Trace &gt; Select colors</b> (on at first): a click on the picture or the SVG selects
the color traced there, and a drag moves the picture (see <a href="#selecting-colors">Selecting
colors</a>).</li>
<li><b>Trace &gt; Crop picture</b> (Ctrl+R): drag across the part of the picture to trace
(see <a href="#cropping">Cropping</a>).</li>
<li><b>Trace &gt; Erase on the picture</b> (Ctrl+E): drag on the picture to wipe out what
shouldn't be traced (see <a href="#erasing">Erasing parts of the picture</a>).</li>
</ul>

<h3 id="selecting-colors">Selecting colors</h3>
<p class="shortcut">Ctrl+click</p>
<p class="where">The Colors box in the settings panel (Colors, Grays, Autotrace: colors)</p>
<p>The <b>Colors</b> box shows the colors the SVG is traced with, one swatch each. Click a
swatch to select its color, and Ctrl+click more to select them too (Ctrl+click a selected one
to unselect it). With the <b>Select colors</b> tool on, clicking the picture or the SVG does
the same with the color traced there; the status bar says which color a click there selects
before you click.</p>
<p>The selected colors are marked on the SVG, everything else faded, until you select none:
<b>Colors &gt; Select no color</b>, or Esc.</p>

<h3 id="editing-colors">Changing, merging and leaving out colors</h3>
<p class="where">Picture tab, Colors; Colors menu; the Colors box; the bar above the picture;
right-click a swatch, the picture or the SVG</p>
<ul>
<li><b>Colors &gt; Change color...</b> traces the selected colors as another color you pick:
the shapes stay, only their color changes.</li>
<li><b>Colors &gt; Merge colors...</b> traces two or more selected colors as one color, in one
layer: pick which of them in the list it opens (biggest first), or <b>Another color...</b>.
Merged colors show as one swatch.</li>
<li><b>Colors &gt; Leave out</b> (Delete) leaves them out: the SVG is see-through there. Its
swatch is crossed out; select it and use <b>Put back</b> to trace it again, in its own
color.</li>
<li><b>Colors &gt; Reset colors</b> undoes the edits of the selected colors, or of all when none
is selected.</li>
</ul>
<p class="tip">For a picture with too many shades of the same color, merge the shades you don't
need apart, rather than lowering the number of colors for the whole picture.</p>

<h3 id="the-background-swatch">The background's swatch</h3>
<p>The background (the color around the picture, or its transparent part: what
<b>Background: Remove</b> leaves out) has a swatch of its own, with a dashed frame, even when
the same color is
also inside the picture (the white inside a letter): editing one leaves the other as it is.
Clicking the background selects its swatch, clicking that color inside the picture the other.
(The command line's <code>--recolor</code> and <code>--leave-out</code> change a color
everywhere, the background too.)</p>

<h3 id="when-colors-change">When the colors are picked again</h3>
<p>The picture itself never changes, and the color edits are for the picture shown: a new
picture starts without them, and <b>Trace &gt; Reset settings</b> clears them. They still apply
when the colors are picked again (another number of colors, Smooth, a crop, Auto settings):
each edit goes to the color nearest the one it was made on (within 24 levels). An edit no color
matches any more is kept, and the Colors box says so; it applies again if that color comes back.
The status bar says how many colors are edited.</p>

<h3 id="cropping">Cropping</h3>
<p class="shortcut">Ctrl+R, Ctrl+Shift+R</p>
<p class="where">Home and Picture tabs, Tools and Crop; Trace menu</p>
<p>To trace only part of a picture (the drawing in a screenshot, without the program's toolbars
around it; one logo of several):</p>
<ol>
<li>Use <b>Trace &gt; Crop picture</b> (Ctrl+R).</li>
<li>Drag across that part on the left side.</li>
</ol>
<p>Only that part is shown and traced, and the SVG is its size. With
<b>Auto settings for new pictures</b> on, Auto picks the settings for the part. Crop again to
crop further; Esc or
<b>Cancel</b> on the bar stops cropping before you drag. <b>Trace &gt; Remove crop</b>
(Ctrl+Shift+R) brings the whole picture back.</p>

<h3 id="erasing">Erasing parts of the picture</h3>
<p class="shortcut">Ctrl+E, Ctrl+Shift+E</p>
<p class="where">Home and Picture tabs, Tools and Eraser; Trace menu</p>
<p>To leave something out of the trace (a watermark, a smudge, text next to a logo, a stray
mark):</p>
<ol>
<li>Use <b>Trace &gt; Erase on the picture</b> (Ctrl+E). A circle under the mouse shows the
eraser, as big as what it wipes out.</li>
<li>Drag across what to leave out on the left side. It becomes see-through, as a transparent
picture's background is, and the SVG updates when you let go.</li>
<li>Press <b>Done</b> on the bar, Ctrl+E again or Esc to stop erasing.</li>
</ol>
<p>With <b>Background: Remove</b> what you erased is left out; with <b>Keep</b>, it's traced as
white. The <b>Size</b> slider on the bar, <b>Trace &gt; Smaller eraser</b> ([) and
<b>Trace &gt; Bigger eraser</b> (]) change the eraser's size; the middle mouse button still
moves the
picture.</p>
<p><b>Edit &gt; Undo</b> takes strokes back one by one, and
<b>Trace &gt; Restore the picture</b> (Ctrl+Shift+E) brings back everything erased. The picture
file itself never
changes; a new picture starts with nothing erased. Erasing works with a crop too (it's kept
when you crop or remove the crop).</p>

<h3 id="undo">Undo and Redo</h3>
<p class="shortcut">Ctrl+Z, Ctrl+Shift+Z</p>
<p class="where">Home tab, Edit; Edit menu</p>
<p><b>Edit &gt; Undo</b> goes back to the SVG before, as it was traced: its settings, color
edits, crop and erasing. <b>Edit &gt; Redo</b> goes forward again (Ctrl+Shift+Z; on Windows,
also Ctrl+Y). Every SVG traced for the picture shown can be gone back to; a change made after
an Undo drops what Redo would have brought back, and a new picture starts afresh.</p>

<h2 id="looking-at-the-result">Looking at the result</h2>

<h3 id="shapes-and-nodes">Shapes and nodes</h3>
<p>Above the SVG: its size, as saving writes it, how many shapes it has, and how many
<b>nodes</b> (the points its outlines go through). The status bar says the same.</p>
<p class="tip">A cutting machine turns at each node, and fewer nodes cut cleaner. For fewer,
raise <b>Tolerance</b>, <b>Smooth corners</b> or <b>Speckles</b>, turn on <b>Snap shapes</b>,
or use fewer colors.</p>

<h3 id="show-colors-to-trace">Show colors to trace</h3>
<p class="shortcut">Ctrl+T</p>
<p class="where">View tab, Show; View menu</p>
<p>The left side shows the picture; <b>View &gt; Show colors to trace</b> shows it with its
colors reduced, as it will be traced.</p>

<h3 id="show-outlines">Show outlines</h3>
<p class="shortcut">Ctrl+L</p>
<p class="where">View tab, Show; View menu</p>
<p><b>View &gt; Show outlines</b> shows the SVG as its outlines, thin dark lines, with its nodes
as small blue squares (when zoomed to 150% or more, or when there are no more than 3,000 of
them): to see where a cutting machine will go, and what Snap shapes, Tolerance and Speckles
change.</p>

<h3 id="zooming">Zooming and moving</h3>
<p class="shortcut">Ctrl+0, Ctrl+1, Ctrl++, Ctrl+-</p>
<p class="where">View tab, Zoom; View menu</p>
<p>Both sides zoom and move together. The mouse wheel moves the picture up and down
(Shift+wheel: sideways), Ctrl+wheel zooms, and a drag moves it. <b>View &gt; Zoom to fit</b>
(Ctrl+0), <b>View &gt; Actual size</b> (Ctrl+1), <b>View &gt; Zoom in</b> (Ctrl++) and
<b>View &gt; Zoom out</b> (Ctrl+-) do the same from the keyboard.</p>

<h2 id="saving">Saving</h2>

<h3 id="saving-a-file">Saving a file</h3>
<p class="shortcut">Ctrl+Shift+S, Ctrl+S</p>
<p class="where">Home tab, Save; File menu</p>
<p>Pick the kind of file with its command: <b>File &gt; Save as SVG...</b> (Ctrl+Shift+S),
<b>File &gt; Save as PDF...</b>, <b>File &gt; Save as EPS...</b>,
<b>File &gt; Save as DXF...</b>, <b>File &gt; Save as PNG...</b> or
<b>File &gt; Save as JPG...</b>. Each asks where, with the name's extension filled in (never
the picture you opened: a PNG traced from a PNG is offered as its name with -traced). On the
ribbon, <b>Save as</b> saves the kind its face shows, and its arrow lists all six; the face then
shows the one used last.</p>
<p><b>File &gt; Save...</b> (Ctrl+S) asks the first time (as the kind saved last), then saves to
the same file again.</p>

<h3 id="kinds-of-file">Which kind of file</h3>
<ul>
<li><b>SVG</b>: for vector editors (Inkscape, Illustrator, Affinity), cutting machines (Cricut
Design Space, Silhouette Studio) and web pages.</li>
<li><b>PDF</b> and <b>EPS</b>: one page the size of the picture, in its colors, for printers,
sign makers, Illustrator and programs that don't read SVG.</li>
<li><b>DXF</b>: for CAD, laser, CNC and vinyl cutting programs (LightBurn, AutoCAD, LibreCAD,
Fusion): each shape's outlines as lines (curves become short straight pieces, within 0.025 mm
of them), one layer for each color.</li>
<li><b>PNG</b> and <b>JPG</b>: the trace as a picture, drawn as the SVG side shows it, with
clean edges, for programs and places that take pictures, not SVG (a document, a slide, a web
upload). A PNG is transparent where the background was left out (<b>Background</b>:
<b>Remove</b>, see <a href="#the-settings-panel">The settings panel</a>): a quick way to take
the background off a logo. A JPG can't be transparent, so it's white there.</li>
</ul>
<p class="tip">A DXF can't hold fill colors, only outlines, and doesn't say its unit: it's in
millimeters, or in inches when <b>Saved width</b> is in inches, so pick that unit when a
program asks.</p>

<h3 id="groups-and-layers">Colors as groups and layers</h3>
<p>Each color is a group of its own, named by its color (an Inkscape layer; in a DXF, a layer
such as COLOR_B2002D): programs that show groups list the colors instead of hundreds of loose
shapes. (In the Autotrace modes a color can come back above another, and gets a second group,
so the shapes stay in their order.)</p>

<h3 id="saved-width">Saved width</h3>
<p class="where">The Size group in the settings panel</p>
<p><b>Saved width</b> sets how big the file is: <b>Picture's pixels</b> keeps the picture's
own size, 96 pixels to the inch (as browsers, Inkscape and Illustrator count them), or give a
width in <b>Inches</b> or <b>Millimeters</b> and the height follows. The line under it shows the
size the files get. A PNG or JPG has the picture's pixels, or, at a width in inches or
millimeters, 300 pixels to the inch (the line says how many pixels that is; at most 16,000
pixels a side and 64 megapixels, with fewer to the inch for a bigger size). It changes only what's saved (and copied), not the trace, and is kept for
next time.</p>

<h3 id="copy-svg">Copy SVG</h3>
<p class="shortcut">Ctrl+Shift+C</p>
<p class="where">Home tab, Save; File menu</p>
<p><b>File &gt; Copy SVG</b> puts the SVG on the clipboard, at the saved width, to paste it
straight into Inkscape, Illustrator or another program.</p>

<h2 id="many-pictures">Many pictures at once</h2>

<h3 id="convert-many-pictures">Convert many pictures</h3>
<p class="shortcut">Ctrl+Shift+O</p>
<p class="where">Home tab, File; File menu</p>
<p><b>File &gt; Convert many pictures...</b> traces and saves a list of pictures in one go. It
also opens when you pick several pictures in <b>Open picture</b>, or drag several pictures (or
a folder) into the window.</p>
<ol>
<li>Add pictures with <b>Add pictures...</b>, <b>Add a folder...</b> (the pictures in it, not
the SVG, PDF, EPS or DXF files there) or by dragging them into the list.</li>
<li>Choose the <b>Settings</b>: <b>Auto settings for each picture</b> (each gets the settings
that suit it, as when you open it, with <b>Snap shapes</b> as you set it), or
<b>The settings shown now</b>, the same for all (not the color edits, which are for the picture
shown, nor its
crop).</li>
<li>Choose <b>Save as</b>: SVG, PDF, EPS, DXF, PNG or JPG, at the <b>Saved width</b> set
under Size (every picture that wide, or each at its own size in pixels). A PNG saved next to a
PNG picture gets its name with -traced, never the picture's own.</li>
<li>Choose <b>Save to</b>: next to each picture, with its name, or in one folder. Files already
there are skipped unless <b>Replace files that are already there</b> is on.</li>
<li>Press <b>Convert</b>.</li>
</ol>
<p>The list says what happened to each picture: saved, with its shapes and nodes; skipped; or
why it failed (the next one is done anyway). <b>Stop</b> stops at once (the picture being
traced isn't saved, and the rest aren't done). <b>Open the folder</b> shows the files. The
window stays usable while it works.</p>

<h3 id="command-line">Command line</h3>
<p>The same tracing works from a command prompt, for scripts and many files at once (on
Windows, <code>kanzonassvg-cli.exe</code> in the program's folder). Run it with
<code>--help</code> to see every option. For example:</p>
<p><code>kanzonassvg-cli --colors 4 *.png -o svgs</code><br>
<code>kanzonassvg-cli logo.png -o logo.dxf --width 100mm</code><br>
<code>kanzonassvg-cli logo.jpg -o logo.png --background remove --width 4in</code></p>
<p>The extension picks the kind of file; <code>--format pdf</code> picks it for many files;
<code>--width</code> takes <code>in</code> or <code>mm</code>. <code>--crop X,Y,W,H</code>
crops; <code>--list-colors</code>, <code>--recolor FROM=TO</code> and <code>--leave-out
COLOR</code> edit colors. The command line is always in English.</p>

<h2 id="language">Language</h2>

<h3 id="choosing-the-language">Choosing the language</h3>
<p class="where">View &gt; Language</p>
<p><b>View &gt; Language</b>: <b>Automatic (the system's)</b>, <b>English</b> or
<b>Español</b>. KanzonasSVG switches the next time it starts: its menus, settings, messages, this
manual, and Qt's own buttons and dialogs.</p>

<h2 id="updates">Updates and privacy</h2>

<h3 id="checking-for-updates">Checking for updates</h3>
<p class="where">Help menu; View tab, Help</p>
<p><b>When it asks</b>: KanzonasSVG asks GitHub whether a newer version is out the first time
you open it each day (a few seconds after it starts), and at 8 AM if it's open then, your
computer's time; never at any other time. <b>Help &gt; Check for updates automatically</b> turns
it off (on at first).</p>
<p><b>Asleep at 8 AM</b>: left open overnight on a computer that was asleep at 8, it asks within
an hour of waking.</p>
<p><b>A newer version</b>: no window pops up: a notice in the status bar says so, with
buttons:</p>
<ul>
<li><b>What's new</b> shows what changed since your version.</li>
<li><b>Update now</b> updates it (see <a href="#updating">Updating</a>).</li>
<li><b>Download</b> opens the release page.</li>
<li><b>Skip this version</b> stops telling you about that version.</li>
<li><b>Later</b> hides the notice.</li>
</ul>
<p><b>Nothing newer</b>: the status bar says so for a few seconds.</p>
<p><b>Can't reach GitHub</b> (no connection, no answer, or GitHub's limit for your network
reached): a notice in the status bar says so in plain words and stays until you close it or a
check works. <b>Try again</b> asks at once. It doesn't try again by itself.</p>
<p><b>Help &gt; Check for updates...</b> asks at once and answers in a box: what's new since your
version (the notes of
each newer version), with <b>Update now</b>, <b>Download</b> and <b>Later</b>, or that you have
the latest version.</p>

<h3 id="updating">Updating</h3>
<p><b>Update now</b> (this one, not <b>Trace &gt; Update now</b>, F5, which traces the picture
again) downloads the new version, checks it against the checksum GitHub publishes with the
release (nothing is installed if they differ), closes KanzonasSVG, puts the new version in
place and starts it again. Your settings are kept.</p>
<ul>
<li>Installed with the setup, it runs the new setup over this one (installed for all users,
Windows asks for administrator rights first).</li>
<li>Unzipped from KanzonasSVG-windows.zip, it replaces the program files in that folder.</li>
<li>The Linux AppImage replaces its file.</li>
<li>Run from its source code, KanzonasSVG has no <b>Update now</b>: <b>Download</b> opens the
release page.</li>
</ul>
<p class="tip">KanzonasSVG doesn't ask to save when it closes, so save your SVG before you
update.</p>
<p>If the new setup couldn't finish (Windows kept one of its files in use), KanzonasSVG says so
the next time it starts and offers to run the setup again, with its windows, which show what's
in the way.</p>

<h3 id="privacy">Privacy</h3>
<p>Your pictures never leave your computer: KanzonasSVG traces them itself. It goes online
only to check for updates, asking GitHub for its list of releases, and sends nothing about you
or your pictures. Nothing is downloaded or installed until you click <b>Update now</b>; turn
<b>Help &gt; Check for updates automatically</b> off and it doesn't go online at all unless you
use <b>Help &gt; Check for updates...</b>.</p>

<h3 id="about">About KanzonasSVG</h3>
<p class="where">Help menu; View tab, Help</p>
<p><b>Help &gt; About KanzonasSVG</b> shows the version, where the tracing comes from, and the
license.</p>

<h2 id="shortcuts">Keyboard shortcuts</h2>
<table width="100%" border="1" cellpadding="4" cellspacing="0">
<tr><th align="left">Keys</th><th align="left">Command</th></tr>
<tr><td>Ctrl+O</td><td>Open picture</td></tr>
<tr><td>Ctrl+Shift+O</td><td>Convert many pictures</td></tr>
<tr><td>Ctrl+V</td><td>Paste picture</td></tr>
<tr><td>Ctrl+S</td><td>Save</td></tr>
<tr><td>Ctrl+Shift+S</td><td>Save as SVG</td></tr>
<tr><td>Ctrl+Shift+C</td><td>Copy SVG</td></tr>
<tr><td>Ctrl+Q</td><td>Quit (Linux; on Windows, Alt+F4 closes the window)</td></tr>
<tr><td>Ctrl+Z</td><td>Undo</td></tr>
<tr><td>Ctrl+Shift+Z, or Ctrl+Y on Windows</td><td>Redo</td></tr>
<tr><td>F5</td><td>Update now (traces the picture again)</td></tr>
<tr><td>Ctrl+Shift+A</td><td>Auto settings</td></tr>
<tr><td>Esc</td><td>Back to Select colors; then select no color</td></tr>
<tr><td>Ctrl+click</td><td>Select more colors (a swatch, the picture or the SVG)</td></tr>
<tr><td>Delete</td><td>Leave out the selected colors</td></tr>
<tr><td>Ctrl+R</td><td>Crop picture</td></tr>
<tr><td>Ctrl+Shift+R</td><td>Remove crop</td></tr>
<tr><td>Ctrl+E</td><td>Erase on the picture</td></tr>
<tr><td>Ctrl+Shift+E</td><td>Restore the picture</td></tr>
<tr><td>[ and ]</td><td>Smaller eraser, Bigger eraser</td></tr>
<tr><td>Ctrl+T</td><td>Show colors to trace</td></tr>
<tr><td>Ctrl+L</td><td>Show outlines</td></tr>
<tr><td>Ctrl+0</td><td>Zoom to fit</td></tr>
<tr><td>Ctrl+1</td><td>Actual size</td></tr>
<tr><td>Ctrl++ and Ctrl+-</td><td>Zoom in, Zoom out</td></tr>
<tr><td>Ctrl+wheel</td><td>Zoom</td></tr>
<tr><td>Wheel, Shift+wheel</td><td>Move the picture up and down, sideways</td></tr>
<tr><td>Ctrl+F1</td><td>Collapse the ribbon</td></tr>
<tr><td>F1</td><td>User manual</td></tr>
</table>
<p>In the manual: Ctrl+F the search box; Enter or F3 the next place found, Shift+Enter or
Shift+F3 the one before; Alt+Left and Alt+Right back and forward; Ctrl+plus and Ctrl+minus the
text size.</p>
"""

# the menus' ids in All commands, in the menu bar's order (the same in every language)
MENU_IDS = ("commands-file", "commands-edit", "commands-view", "commands-trace", "commands-colors",
            "commands-help")


def _name(action):
    return action.text().replace("&&", "\0").replace("&", "").replace("\0", "&")


def _plain(text):
    return " ".join(text.replace("&", "").replace("...", "").split()).lower()


def described(action):
    """What a command does, for All commands: its tooltip, when it says more than its name
    (every command has one: tests/test_help_window.py checks)."""
    tip = action.toolTip()
    return tip if tip and _plain(tip) != _plain(action.text()) else ""


def menu_commands(window):
    """[(menu id, menu name, [(command, submenu name or "", shortcut, what it does)])] of the
    window's menus. Open recent's pictures aren't commands: the submenu itself is listed."""
    out = []
    menus = [a for a in window.menuBar().actions() if a.menu() is not None]
    for mid, top in zip(MENU_IDS, menus):
        rows = []
        for a in top.menu().actions():
            if a.isSeparator() or not a.isVisible():
                continue
            sub = a.menu()
            if sub is not None and sub is not getattr(window, "m_recent", None):
                for b in sub.actions():
                    if not b.isSeparator():
                        rows.append((_name(b), _name(a), b.shortcut().toString(), described(b)))
                continue
            rows.append((_name(a), "", a.shortcut().toString(), described(a)))
        out.append((mid, _name(top), rows))
    return out


def commands_html(window):
    """The All commands chapter: one table for each menu (SPEC.md, "All commands")."""
    parts = ["<p>%s</p>" % html.escape(tr("Every command in the menus, with its shortcut and what "
                                          "it does. Most are on the ribbon too."))]
    for mid, menu, rows in menu_commands(window):
        parts.append('<h3 id="%s">%s</h3>' % (mid, html.escape(menu)))
        parts.append('<table width="100%%" border="1" cellpadding="4" cellspacing="0">'
                     '<tr><th align="left">%s</th><th align="left">%s</th><th align="left">%s</th></tr>'
                     % (html.escape(tr("Command")), html.escape(tr("Shortcut")),
                        html.escape(tr("What it does"))))
        for name, sub, keys, what in rows:
            cell = "<b>%s</b>" % html.escape(name)
            if sub:
                cell += "<br><small>%s</small>" % html.escape(sub)
            parts.append("<tr><td>%s</td><td>%s</td><td>%s</td></tr>"
                         % (cell, html.escape(keys), html.escape(what)))
        parts.append("</table>")
    return "".join(parts)
