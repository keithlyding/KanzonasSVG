# KanzonasSVG

![KanzonasSVG](assets/kanzonassvg-logo.png)

Turn pictures (logos, drawings, scans) into SVG files, on Windows and Linux. Or into PDF, EPS
and DXF, for printers, cutting machines and lasers, or back into a clean PNG or JPG (a PNG with
the background taken off). In English or Spanish (*View > Language*).

![The KanzonasSVG window: the ribbon at the top (Home tab: Open, Paste, Convert many, Save, Save as SVG, Copy SVG, Undo, Redo, Auto settings, Update now, the tools Select colors, Crop and Erase), the bar under it saying what the Select colors tool does; on the left, a picture of a yellow sunflower with a brown center on a dark green cactus; on the right, its SVG traced in 6 flat colors with Auto settings, petals, center and cactus matching the picture, its size above it (161 KB, 6 shapes, 4,079 nodes); the settings panel on the right shows Colors mode, 6 colors, Background: Remove, the Colors box with the six colors traced and a dashed swatch for the see-through background, and Saved width: Picture's pixels, 239 x 292 pixels (2.49 x 3.04 in)](docs/screenshot.png)

KanzonasSVG does one thing: it traces a picture into an SVG. Open a picture and it picks the
settings that suit it (how many colors, smoothing, background) and shows the SVG beside it;
change any setting if you like, then save it. Edit the SVG afterwards in
Inkscape, Illustrator or any vector editor.

The tracing is Inkscape's *Trace Bitmap* (Potrace and Autotrace), taken out of Inkscape and
fixed:

- **Exact colors.** A logo's colors come out exactly as in the picture, not a step or two off.
- **Sharp edges.** No rings of in-between shades around shapes and letters, and no blurred
  edges from smoothing.
- **Holes stay holes.** With Autotrace, the inside of an O is no longer filled in, and big
  areas no longer cover everything else.
- **Faster** on big pictures (a 12-megapixel picture with 8 colors: 6.4 s with Inkscape's
  code before these fixes, 1.8 s here).
- **Small pictures traced at twice the size** (Enlarge first: Auto), for smoother curves.

**Actively maintained.** KanzonasSVG is worked on every week. Bug reports are usually answered
the same day, and fixes often ship within hours: report one on
[GitHub Issues](https://github.com/keithlyding/KanzonasSVG/issues) or at
[support@kanzonas.com](mailto:support@kanzonas.com).

## Download

From [Releases](https://github.com/keithlyding/KanzonasSVG/releases):

- **Windows:** `KanzonasSVG-v<version>-setup.exe`. Run it (no administrator rights needed); it
  adds KanzonasSVG to the Start menu and to "Open with" for pictures, and a newer one installed
  over it updates it. Or, without installing: `KanzonasSVG-windows.zip`; unzip it anywhere and
  run `KanzonasSVG.exe`.
- **Linux (64-bit; Ubuntu 22.04, Debian 12, Fedora 36 or newer):** `KanzonasSVG-x86_64.AppImage`.
  Make it executable (`chmod +x KanzonasSVG-x86_64.AppImage`) and run it.

**Checking a download** (from 1.3 on): each release file comes with a signed record from
GitHub that it was built by this repository's own build workflow, from a given commit. With
the [GitHub command line](https://cli.github.com/) installed, check a file you downloaded:

```
gh attestation verify KanzonasSVG-x86_64.AppImage --owner keithlyding
```

(the same for the setup, the zip and `SHA256SUMS.txt`; the records are also listed under the
repository's Actions > Attestations). It proves the file is genuine. From 1.5.8 on, the Windows
programs and the setup are also code-signed (publisher Keith Lyding); Windows SmartScreen may still
warn about a new version until enough people have downloaded it.

**Updates** (from 1.1 on): KanzonasSVG asks GitHub whether a newer version is out the first time
it's opened each day and at 8 AM if it's open (from 1.5.13; the Kanzonas apps' shared rule;
*Help > Check for updates automatically*; nothing about you or your pictures is sent; a check that
can't reach GitHub says so, with Try again) and says so in a notice in the status bar (no window pops up), with What's new, Update now, Download, Skip
this version and Later, as KanzonasPDF does. **Update now** downloads it, checks it against the
checksum GitHub publishes with the release, and puts it in place: the setup runs over an
installed copy, an unzipped copy gets the new files in its folder, and the AppImage replaces
itself; then KanzonasSVG starts again, settings kept (save your SVG first: it closes without
asking). Nothing is downloaded or installed until you click it. (1.0.x doesn't have this:
install 1.1 by hand once.)

## Using it

The commands are on the ribbon at the top of the window (Home, Picture and View tabs) and in the
menus, by the same names. The bar above the picture says what the tool that's on does, and has
its controls.

1. Open a picture: *File > Open picture* (Ctrl+O), drag it into the window, or copy a picture
   and *File > Paste picture* (Ctrl+V).
2. KanzonasSVG picks the settings for the picture (**Auto settings**: exactly a logo's or a flat illustration's colors, up to 64,
   smoothing for JPEGs and scans, a transparent background kept transparent, black and white
   for a scan of dark lines, and for a drawing or plan of thin lines, its lines' colors and
   enlarging 4 times; every setting, the curve settings too) and the status bar says what it picked. Change any setting on the
   right and the SVG updates (beside each number is its range). The **Auto settings** button
   picks the settings for the mode shown, without changing it: in Black and white and
   Centerline, a threshold that keeps thin lines whole and a drawing's gray areas out.
3. To change the colors it's traced with, click a color on the picture or the SVG (or its
   swatch in the **Colors** box; Ctrl+click for several): the status bar says which color a
   click selects before you click, and the selected colors are marked on the SVG, everything
   else faded. Then **Change color**, **Merge** (several shades into the one you pick, for a
   simpler SVG) or **Leave out** (see-through), on the bar above the picture, the ribbon, the
   Colors menu, or a right-click. The background has a swatch of its own, apart from the same
   color inside the picture.
   The picture itself stays as it is, and *Edit > Undo* (Ctrl+Z) goes back a step. The SVG's
   size shows above it.
4. To trace only part of the picture (a drawing in a screenshot, without the toolbars around
   it), **Crop** (*Trace > Crop picture*, Ctrl+R) and drag across that part.
5. *File > Save as SVG...* (Ctrl+Shift+S), *Save as PDF...*, *Save as EPS...* or
   *Save as DXF...*, *Save as PNG...* or *Save as JPG...* (on the ribbon, **Save as** and its
   arrow), or *File > Copy SVG*
   (Ctrl+Shift+C) to paste it into Inkscape or another program.

The mouse wheel moves the picture, Ctrl+wheel zooms; the settings panel's numbers change with
the wheel only once clicked into, so scrolling the panel never changes them.

**Seeing and fixing**: *View > Show outlines* (Ctrl+L) shows the SVG as its outlines and
nodes; **Erase** (*Trace > Erase on the picture*, Ctrl+E) wipes out parts of the picture before
tracing (a watermark, a smudge, text beside a logo), a circle showing the eraser's size, with Undo; *File > Open recent* lists the last 10
pictures. *Help > User manual* (F1) is in chapters, with a search and a list of every command.

**Many pictures at once**: *File > Convert many pictures...* (Ctrl+Shift+O), or pick or drag
in several pictures (or a folder). Each is traced with Auto settings for it, or with the settings
shown, and saved as SVG, PDF, EPS, DXF, PNG or JPG next to it or in one folder; the list says what happened
to each. It works in the background: the window stays usable.

**For cutting machines and lasers** (Cricut, Silhouette, LightBurn, CNC): each color is a group
of its own, named by its color (a layer in Inkscape, and in the DXF), so programs that show
groups list the colors instead of hundreds of loose shapes. **Saved width** (under Size) saves it at a width in
inches or millimeters (the height follows; otherwise the picture's pixels, 96 to the inch).
The node count above the SVG tells you how much a blade or laser has to turn: fewer nodes cut
cleaner. **Snap shapes** (under Curves) straightens edges that are all but straight, makes nearly
level or upright lines exactly so, and round shapes perfect circles and ellipses: square corners
come out square and the files get smaller (the flat illustration in the screenshots: 4,452 nodes
without, 2,663 with). A DXF holds outlines only (one layer per color), curves as short straight pieces
within 0.025 mm, in millimeters (in inches when the width is in inches).

**Background**: *Remove* makes the picture's background (the color around its edge, light or
dark) see-through and keeps that color inside shapes; *Remove, also inside* removes that color
everywhere.

![Editing colors: the flat illustration's SVG with its sky traced blue instead of orange, its roof slate gray instead of red, and its two darker greens merged into one; the sun's yellow selected, so the SVG shows the yellow parts (the sun, the windows, some flowers) in their color and everything else faded; the bar above the picture says the yellow is selected (2.2% of the picture) and has Change color, Merge and Leave out; the swatches of the colors traced on the right, and the status bar saying 4 colors edited](docs/screenshot-colors.png)

![A flat illustration traced with Auto settings: an orange sky with a pale yellow sun, purple mountains, a green hill, a blue lake, dark green pines, a cream house with a red roof and blue door, and pink, orange, yellow and lilac flowers in the grass; the SVG on the right matches it in 14 flat colors](docs/screenshot-landscape.png)

Modes: **Colors** (best for logos: count the background as a color), Grays, Brightness steps,
Black and white, Edges, Autotrace colors, and Autotrace centerline (single lines along the middle
of what's darker than the threshold, each as wide as its line: for CAD, *Save as DXF* gives open
polylines). *Help > User manual* (F1) explains every setting.

### Command line

The same tracing, for one picture or many (on Windows, `kanzonassvg-cli.exe` in the program's
folder; on Linux, the AppImage with options):

```
kanzonassvg-cli logo.png                      logo.svg next to it, settings picked for it
kanzonassvg-cli --colors 4 *.png -o svgs      every PNG into the svgs folder, 4 colors each
kanzonassvg-cli --no-auto logo.png            the defaults (8 colors) instead of picked settings
kanzonassvg-cli --background remove logo.jpg  a see-through background
kanzonassvg-cli --mode bw scan.jpg -o scan.svg
kanzonassvg-cli logo.png -o logo.dxf --width 100mm   a DXF 100 mm wide (the extension picks the type)
kanzonassvg-cli --format pdf *.png -o pdfs    every PNG as a PDF
kanzonassvg-cli --snap logo.png               straight lines, square corners, perfect circles
kanzonassvg-cli --help                        every option
```

## Compared with Inkscape

KanzonasSVG's tracing is Inkscape's *Trace Bitmap* with fixes. Measured against Inkscape's own
code (its development version of 10 November 2026, whose tracing is the same as Inkscape
1.4.4's, the newest release), on the same pictures, with the same settings (Inkscape's
defaults) and with KanzonasSVG's Auto settings. Every SVG was drawn by the same renderer
(rsvg-convert) and compared with the picture on white.

**Pixels clearly the wrong color** (off by over 25%; lower is better):

| Picture | Inkscape, 8 colors | KanzonasSVG, 8 colors | KanzonasSVG, Auto | Inkscape, Autotrace | KanzonasSVG, Autotrace |
|---|---|---|---|---|---|
| A two-color logo | 1.6% | 0.27% | 0.26% | 3.9% | 0.52% |
| The same logo as a JPEG | 1.5% | 0.34% | 0.34% | 4.2% | 2.3% |
| Sunflower and cactus (transparent) | 6.5% | 1.9% | 2.5% | 8.0% | 4.3% |
| [Smiley](https://commons.wikimedia.org/wiki/File:Smiley.svg) (public domain) | 0.46% | 0.27% | 0.23% | 65% (a black disc) | 0.60% |
| A flat illustration, 15 colors | 1.7% | 0.79% | 0.29% | 3.9% | 0.91% |
| A floor plan (thin gray lines, blue labels) | 0.87% | 0.07% | 0.002% | | |
| [The Starry Night](https://commons.wikimedia.org/wiki/File:Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg) (public domain) | 3.7% | 3.2% | 2.9% | 23% | 8.8% |

**Time and file size**, Inkscape with 8 colors and KanzonasSVG with Auto settings (picking the
settings included). On a 4-core computer; KanzonasSVG uses all its cores, and traces pictures
under 1000 pixels at twice their size (Enlarge first: Auto), the floor plan at four times:

| Picture | Inkscape | KanzonasSVG |
|---|---|---|
| A two-color logo | 0.08 s, 160 KB | 0.06 s, 24 KB |
| The same logo as a JPEG | 0.10 s, 164 KB | 0.03 s, 25 KB |
| Sunflower and cactus | 0.02 s, 152 KB | 0.02 s, 160 KB |
| Smiley | 0.20 s, 39 KB | 0.06 s, 15 KB |
| A flat illustration, 15 colors | 0.07 s, 100 KB | 0.13 s, 182 KB (all 14 colors kept; Inkscape's 8 lose some) |
| A floor plan | 0.08 s, 176 KB | 0.41 s, 185 KB |
| The Starry Night (1280 x 1014) | 1.1 s, 6.3 MB | 0.24 s, 4.1 MB |

What each does:

| | Inkscape's Trace Bitmap | KanzonasSVG |
|---|---|---|
| Picks the settings for each picture | No | Auto settings: colors, smoothing, background, line art |
| Colors | Close to the picture's | Exactly the picture's, for flat colors |
| Edges between colors | In-between shades as extra outlines | Sharp |
| Thin lines (plans, drawings, screenshots) | Thickened and faded by smoothing | Kept, in their colors |
| Autotrace | Big areas cover the rest (the smiley: a black disc), holes filled in | Fixed |
| Leaving the background out | Remove background (the bottom layer) | The color around the edge, around the picture or everywhere, or the transparent part |
| Tracing part of a picture | | Crop |
| The result while you set it up | A small preview | The SVG beside the picture, zooming together |
| Many files at once | | *Convert many pictures* in the window, and the command line |
| Snapping to straight lines, right angles, circles | | Snap shapes |
| Saving as | SVG, PDF, EPS, DXF and more (it's a vector editor) | SVG, PDF, EPS, DXF, PNG, JPG, at a width in inches or mm, one group per color |
| Editing the SVG afterwards | Yes: it's a vector editor | No: open the SVG in Inkscape, Illustrator or another editor |
| Pixel art (Depixelize), selecting the foreground (SIOX) | Yes | No |
| Systems | Windows, macOS, Linux | Windows, Linux |

Costs: keeping strong edges sharp adds about 15% more nodes on detailed pictures (paintings,
screenshots), Autotrace takes longer on big pictures because the colors are reduced first (it
makes far fewer shapes), and line art is traced at four times its size (slower, and a bigger
file, for lines that stay solid).

The same fixes were offered to Inkscape:
[inkscape!8302](https://gitlab.com/inkscape/inkscape/-/merge_requests/8302).

## Building from source

Needs Python 3.10 or newer, CMake 3.16 or newer and a C/C++ compiler (Visual Studio 2022 on
Windows; gcc or clang on Linux).

```
python -m pip install -r requirements.txt -c constraints.txt
python tools/build_engine.py        # the tracing engine, into kanzonassvg/lib
python run.py                       # the window (or: python run.py --help)
QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p "test_*.py" -t .
```

`.github/workflows/build.yml` builds the Windows installer and zip and the Linux AppImage, and
runs the tests and a self test inside each (`KanzonasSVG --selftest selftest.log`).

Batteries that try to break it: `tests/engine_battery.sh` (random pictures and settings through
the engine, with AddressSanitizer and UBSan), `tests/fuzz_engine.sh` (libFuzzer) and
`tests/battery_app.py` (odd and broken picture files, and thousands of random actions in the
window). Short runs of the first and last are in every build.

## License

Free software under the GNU General Public License, version 2 or later (LICENSE). It's built
on code from Inkscape, Potrace (Peter Selinger) and Autotrace (Martin Weber and others), and
Qt for Python; its ribbon's icons are from Material Design Icons (Apache-2.0): see NOTICE.md.
