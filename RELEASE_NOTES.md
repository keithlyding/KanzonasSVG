# Release notes

Short, plain-language notes for each version; the release text on GitHub is made from them.

## 1.5.14

Fixed:
- Pictures with many small holes inside a shape (a mesh, a halftone screen, a dotted fill)
  traced very slowly: a picture with 39,000 tiny holes took about a minute, and now takes a
  fraction of a second. Noisy pictures in many Brightness steps, and Snap shapes, are faster too.
  The SVGs are the same as before, to the byte.

## 1.5.13

Changed:
- **When it checks for updates**: the first time you open KanzonasSVG each day, and at 8 AM if
  it's open then (your computer's time); never at any other time. When it can't reach GitHub, a
  notice in the status bar says so in plain words, with Try again; before, an automatic check
  that failed said nothing.

Fixed:
- Long one-pixel zigzags and fine checkerboard patterns trace about three times faster (the
  same SVG, to the byte).

## 1.5.12

New:
- **Save as PNG and JPG** (File menu, and on the ribbon under Save as): the trace saved as a
  picture with clean edges. A PNG is transparent where the background was removed (Background:
  Remove), a quick way to take the background off a logo; a JPG is white there. At the
  picture's size, or at a Saved width in inches or millimeters at 300 pixels to the inch. Also
  in Convert many pictures and on the command line.

## 1.5.11

Fixed:
- When run from its source code with the full PySide6 package, Add a folder in Convert many
  pictures took the PDFs in the folder as pictures to trace, including the ones KanzonasSVG
  had just saved there. It now leaves out SVG, PDF, EPS and DXF files. (The Windows programs and
  the AppImage weren't affected.)

## 1.5.10

New:
- **A new user manual** (Help > User manual, F1), in the Kanzonas help window shared by the
  Kanzonas apps: one chapter at a time with the contents on the left, Back and Forward, a search that
  lists every place found, and larger or smaller text. Its last chapter, All commands, lists
  every menu command with its shortcut and what it does.
- Hovering over a command on the ribbon now says what it does.

Fixed:
- The help said Ctrl+Q quits and Ctrl+Y redoes everywhere: Ctrl+Q works on Linux (on Windows,
  Alt+F4 closes the window), and Redo is Ctrl+Shift+Z (Ctrl+Y on Windows too).

## 1.5.9

Fixed:
- **Security:** Qt, which KanzonasSVG uses to open pictures and draw its window, is updated to
  6.12.1, with its fixes for security problems, among them one in reading SVG files.

## 1.5.8

New:
- **The Windows programs and the setup are code-signed** (the publisher shows as Keith Lyding),
  so Windows no longer calls KanzonasSVG an unknown publisher. SmartScreen may still warn about
  a new version for a while, until enough people have downloaded it.

## 1.5.7

New:
- **Auto settings keeps the mode you picked** and finds the best settings for it. In Black and
  white and Centerline it sets the threshold so thin lines stay whole and a drawing's gray areas
  stay out. (Auto settings for new pictures still picks the mode.)
- **Centerline for CAD drawings:** it traces single lines along what's darker than the
  Threshold (now shown for Centerline, with Invert), leaves gray areas out, and keeps each line's
  width. Save as DXF gives open polylines.
- Beside each number in the settings panel is its range (for example 0–1).

Fixed:
- Centerline strokes were drawn a quarter of a pixel wide on enlarged pictures, so the SVG looked
  nearly empty; Keep line widths now gives each line its width, in the window, the SVG, PDF and EPS.
- In Spanish, decimals in the status bar and tooltips are written with a comma (0,67).

## 1.5.6

Fixed:
- **Security:** a fix from Autotrace's own project for a memory error (memory freed twice)
  after an internal error while the Autotrace modes fit curves. It's very unlikely to happen
  on a real picture, but it's fixed.

## 1.5.5

Fixed:
- A very long, thin picture with a repeating one-pixel pattern (a checkerboard, fine stripes)
  now traces in seconds: it could take many minutes in the Potrace modes. The SVGs are exactly
  the same as before.

## 1.5.4

Fixed:
- Auto settings now traces with exactly the numbers the settings panel shows. It used a more
  precise Black and white threshold than the panel keeps (0.576 for 0.58), so tracing again
  could give a slightly different SVG.
- Cancel, or picking another setting, no longer waits on a picture that's very long and thin
  with a one-pixel pattern (it could take minutes): the trace stops at once. Tracing such a
  picture to the end can still take a long time.

## 1.5.3

Changed:
- The update notice and the update box now look and work the same as in KanzonasPDF: a notice in
  the status bar when a new version is out (What's new, Update now, Download, Skip this version,
  Later, each with a tip saying what it does), and the box with what's new since your version.
  When the daily check finds nothing newer, the status bar says so.
- The box says exactly what Update now will do for your copy (setup, unzipped copy or AppImage),
  including that KanzonasSVG closes without asking to save, so save your SVG first.

Fixed:
- If an update with the setup couldn't finish (Windows kept a file in use), KanzonasSVG now says
  so the next time it starts and offers to run the setup again.

## 1.5.2

Fixed:
- **Security:** *Autotrace: centerline* crashed on a picture more than 32,767 pixels wide or high
  (it read memory outside the picture). Fixed with the change Autotrace's own project made.
- A picture more than 65,535 pixels wide or high traced with one of the Autotrace modes came out
  empty. KanzonasSVG now says the picture is too big for Autotrace (the other modes trace it),
  and *Enlarge first* never makes a picture bigger than that.

## 1.5.1

Fixed:
- The setup (installing or updating) shows KanzonasSVG's orange icon at the top right of its
  window, next to its own blue icon at the top left. It showed the blue one in both places.

## 1.5

New:
- **A ribbon** at the top of the window, with tabs for Home, Picture and View: every command
  with an icon and its name, the same commands as the menus. Double-click a tab (or Ctrl+F1)
  to make it smaller.
- **The tools say what they do**: Select colors, Crop and Erase are on the ribbon, one on at a
  time, and a bar above the picture tells you what the one that's on does, with its controls
  (the eraser's size, Done, Cancel). Esc goes back to selecting colors.
- **Easier color editing**: the colors you select are marked on the SVG (everything else
  fades), the status bar tells you which color a click will select before you click, and a
  right-click on the picture, the SVG or a swatch gives you Change color, Merge and Leave out.
  There's a new Colors menu, and Delete leaves the selected colors out.
- **Save as SVG, PDF, EPS or DXF**: a command for each kind of file, instead of picking the type
  in the save dialog.
- The eraser shows as a circle the size of what it wipes out.

Changed:
- The mouse wheel moves the picture (Shift+wheel: sideways) and **Ctrl+wheel zooms**. In the
  settings panel, the wheel scrolls the panel: a number or a list changes with the wheel only
  after you click into it.

Fixed:
- The settings panel no longer shifts sideways now and then when the number of colors changes.
- Tiny shapes (a pixel or two across) keep their exact color instead of a mix of two close colors.

## 1.4

New:
- **Convert many pictures** (File menu, Ctrl+Shift+O): trace a whole list of pictures, or a
  folder, in one go, each with Auto settings or all with the settings shown, and save them as
  SVG, PDF, EPS or DXF next to each picture or in one folder. Picking or dragging several
  pictures into the window opens it too.
- **Snap shapes** (under Curves): edges that are almost straight come out straight, nearly
  level or upright lines exactly level or upright, and round shapes perfect circles and
  ellipses. Square corners stay square, and files get smaller, for cutting machines, lasers,
  CAD and clean logos. It's off at first; Auto leaves it as you set it.
- **Show outlines** (View menu, Ctrl+L): see the SVG as its outlines, with its nodes.
- **Erase on the picture** (Trace menu, Ctrl+E): wipe out parts of the picture (a watermark, a
  smudge, text beside a logo) before it's traced. Undo takes strokes back; the picture file
  never changes.
- **Open recent** (File menu): the last 10 pictures you opened.
- The help (F1) is in numbered chapters, with a list to jump to them and a search box that
  marks every match. It can stay open while you work.
- **KanzonasSVG in Spanish** (View > Language: Automatic, English or Español): menus, settings,
  messages and the help. It switches the next time KanzonasSVG starts.

Fixed:
- **Centerline** on a big picture is much faster (a scanned page: 22 seconds before, 5 now;
  big solid areas took minutes), and changing a setting while it traces no longer waits for it
  to finish. KanzonasSVG could look frozen, and closing it waited too.

## 1.3

New:
- Save as **PDF**, **EPS** or **DXF** as well as SVG (*File > Save...*: pick the type), for
  printers, Illustrator, cutting machines, lasers and CAD. A DXF has one layer for each color.
- **Saved width** (under Size): save at a width in inches or millimeters; the height follows.
- Each color is its own group in the SVG, named by its color (a layer in Inkscape), so programs
  that show groups list the colors instead of hundreds of loose shapes.
- The number of **nodes** is shown above the SVG: fewer nodes cut more cleanly.
- Command line: `--format pdf` and `--width 100mm`; `-o logo.dxf` saves a DXF.

## 1.2.3

Fixed:
- The settings panel no longer shifts when you change the number of colors, so the mouse stays
  over the Colors arrows.

## 1.2.2

Fixed:
- In the Colors box, the background has a swatch of its own (with a dashed frame), apart from
  the same color inside the picture. Merging or changing the white inside a letter no longer
  changes the whole background with it, and the background can still be edited on its own.

## 1.2.1

New:
- **Undo** and **Redo** (Edit menu, Ctrl+Z and Ctrl+Y): go back to any SVG you traced for the
  picture, with its settings, color edits and crop.
- Ctrl+click to select several colors, on the swatches, the picture or the SVG; a plain click
  selects just one.
- **Merge** asks which of the selected colors to keep (or another color).
- The size of the SVG, as it will be saved, is shown above it.

## 1.2

New:
- Edit the colors before tracing: the **Colors** box shows a swatch for each color the SVG
  is traced with. Select colors (or click the picture), then **Change color...**, **Merge**
  several shades into one for a simpler SVG, or **Leave out** a color so the SVG is see-through
  there. The picture itself never changes, and the edits still apply when you change the
  number of colors or crop.
- On the command line: `--list-colors`, `--recolor FROM=TO` and `--leave-out COLOR`.

## 1.1.1

New:
- Crop: *Trace > Crop picture* (Ctrl+R), then drag across the part of the picture to trace,
  for example the drawing in a screenshot without the program's toolbars around it. Auto
  settings picks the settings for that part. *Trace > Remove crop* (Ctrl+Shift+R) brings the
  whole picture back. On the command line: `--crop X,Y,W,H`.

Fixed:
- Background: Remove on a picture with transparent parts at its edge removes those parts, not
  a shape that covers most of the edge.
- Drawings, plans and screenshots of them trace much better with Auto settings: thin lines
  are kept (gray outlines used to disappear), in their own colors, and the picture is enlarged
  4 times first so lines a pixel wide trace cleanly.
- Auto settings now sets every setting, including Speckles, Smooth corners, Optimize,
  Tolerance and Enlarge first.
- Auto settings gives flat pictures with more than 16 colors (illustrations, maps, charts)
  all their colors, up to 64. Before, it stopped at 16 and treated them like a photo, so
  some colors were lost or swapped. Photos and paintings are handled as before.

## 1.1

New:
- KanzonasSVG updates itself. Once a day it checks GitHub for a newer version and says so in the
  status bar, with what's new since your version; **Update now** downloads it, checks it
  against the checksum published with the release, installs it and starts KanzonasSVG again
  (installed with the setup, unzipped, or the Linux AppImage). Your settings are kept.
- *Help > Check for updates...* checks at once; *Help > Check for updates automatically*
  turns the daily check off or on. Nothing is downloaded or installed until you click
  Update now.

Faster:
- Autotrace on very detailed pictures in many colors (a quarter faster on a noisy photo in
  256 colors).

This version is the first one that updates itself: from 1.0.x, install it by hand once.

## 1.0.4

This release brings together 1.0.2 and 1.0.3 (1.0.2 wasn't published on its own).

Faster:
- The window never freezes: SVGs are drawn by KanzonasSVG itself, 8 to 20 times faster, in the
  background, and pictures are opened in the background.
- Tracing uses all the computer's cores (a 12-megapixel photo: 1.9 s, now 1.0 s).
- Big pictures show a quick preview of the SVG within moments, then the full one.
- Changing the number of colors, Auto settings, and settings that don't change the colors
  (speckles, corners, background) are two to three times faster.

Fixed (found by a new battery of tests that tries to break it):
- On Windows, detailed pictures (photos, paintings) were traced with worse colors than on Linux.
- Quitting right after Copy SVG could crash the program.
- An SVG of thousands of small shapes could show only in part.
- With Smooth on, a clean picture could get near-copies of its colors as extra layers.
- Enlarge first on a big picture could use gigabytes of memory; very noisy pictures with very
  many colors could make SVGs of gigabytes. Both now have limits.
- A threshold of "nan" on the command line, and Auto settings keeping the threshold shown.

## 1.0.3

Faster:
- Big pictures show a quick preview of the SVG within moments, then the full one: a
  12-megapixel photo shows its first SVG in about a second instead of three.
- Changing the number of colors is about twice as fast, and Auto settings too.

## 1.0.2

Faster:
- The window never freezes: zooming, moving and new results used to freeze it for up to a
  second on photos. SVGs are now drawn by KanzonasSVG itself, 8 to 20 times faster, in the
  background, and pictures are opened in the background.
- Tracing uses all the computer's cores (a 12-megapixel photo: 1.9 s, now 1.0 s), and changing
  a setting that doesn't change the colors (speckles, corners, optimize, background) traces again
  about three times faster.

Fixed (found by a new battery of tests that tries to break it):
- On Windows, detailed pictures (photos, paintings) were traced with worse colors than on Linux
  (an overflow in the color reduction, from Inkscape's code). They now trace the same on both.
- Quitting right after Copy SVG could crash the program.
- An SVG of thousands of small shapes could show only in part in the window (and in some other
  programs). Very long paths are now split, and the window always shows the whole SVG.
- On a clean picture with Smooth on and many colors, near-copies of the picture's colors could
  come out as extra layers.
- Enlarge first on a big picture could use gigabytes of memory; pictures are now enlarged to at
  most 40 megapixels.
- A very noisy picture with very many colors could make an SVG of gigabytes; tracing now stops
  past 500 MB and says to use fewer colors, Smooth or Speckles.
- A threshold of "nan" on the command line, and Auto settings keeping the threshold shown.

## 1.0.1

New:
- A new icon and logo, matching KanzonasPDF and KanzonasCAD: the cactus and sunflower with an
  orange "SVG" (the logo is in Help > About KanzonasSVG).
- A Windows installer: download the setup file and run it (no administrator rights needed). It
  adds KanzonasSVG to the Start menu and to "Open with" for pictures, and installing a newer
  version over it updates it. The zip is still there if you'd rather not install.

## 1.0

New:
- Turn pictures into SVG files: open, drag or paste a picture and see the SVG beside it, then
  save it or copy it into another program.
- Auto settings: each picture gets the settings that suit it (exactly a logo's colors,
  smoothing for JPEGs and scans, transparent backgrounds kept, black and white for scans of
  dark lines). Change anything after.
- Remove a solid background, white or any color: around the picture only (that color inside
  the logo stays), or everywhere.
- Every mode of Inkscape's Trace Bitmap: colors, grays, brightness steps, black and white,
  edges, Autotrace colors and centerline.
- Exact colors and sharp edges, holes that stay holes, and faster on big pictures than
  Inkscape's own Trace Bitmap.
- Small pictures are traced at twice their size for smoother curves.
- A command line for many pictures at once (`kanzonassvg-cli.exe --help`).
