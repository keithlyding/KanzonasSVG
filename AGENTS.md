# KanzonasSVG: rules for every change (all AI agents and people)

This file is read by every coding agent working on this repo and by people. `CLAUDE.md`
just points here.

A picture-to-SVG program: a tracing engine in C/C++ (`core/`: Inkscape's Trace Bitmap code
with Potrace and Autotrace, fixed and freed from GTK, GLib and 2geom) behind a plain C
interface (`core/src/kzsvg.h`), and a PySide6 window and command line in Python
(`kanzonassvg/`) that call it through ctypes. `.github/workflows/build.yml` builds a Windows
zip and an installer (job `windows`, `installer/KanzonasSVG.iss`) and a Linux AppImage (job `linux`), each running the tests and a
`--selftest` inside the finished program; job `publish` releases both from `main`.

## Branches and releases
- Work on a branch of your own (`<agent>/<task>`), never straight on `main`: a push to `main`
  with a new version number publishes a release. Merge through a pull request once both
  builds on the branch are green. Never skip, disable or weaken a test to get green.
- Versions: the middle number for a new capability (1.1), the last for fixes and small
  additions (1.0.1). Take the number at merge time: merge the latest `main` first, then set
  the next one.

## Every user-facing change updates, in the same commit
1. The user manual (`HELP_HTML` in `kanzonassvg/manual.py`, and the Spanish `HELP_HTML_ES` in
   `kanzonassvg/help_es.py`; Help > User manual, F1): new or changed settings, menu commands,
   shortcuts, written as the help template's SPEC.md says (see "Help template" below). The test
   "help mentions every menu command" fails if a menu command is missing; a new menu command
   also needs a tooltip saying what it does (All commands shows it; a test fails without one).
2. `__version__` in `kanzonassvg/__init__.py`.
3. `CHANGELOG.md` (a row) and `RELEASE_NOTES.md` (a `## <version>` section; publishing fails
   without it).
4. `README.md` when what it says changes.

## Help template
The help window is the Kanzonas help template, shared by every Kanzonas app (the owner's
decision, 10 Dec 2026), kept in the Kanzonas-Site repository's `help/` folder, the single source
of truth for it, as `brand/` is for the logos: `help/help_window.py` (the window), `help/SPEC.md`
(how to call it, the look, and how to write a manual for it: read it before changing the manual)
and `help/README.md`.
- Never edit `kanzonassvg/help_window.py` here. A change to the window or the template is made
  in Kanzonas-Site first, with the owner's approval through the Kanzonas-Site session; then, on a
  branch here, `python tools/update_help.py <Kanzonas-Site commit> --sha256 <its SHA-256>`
  copies it in unchanged and records it in `assets/HELP_SOURCE.txt`
  (tests/test_help_source.py fails if the copy doesn't match the record). `.gitattributes`
  keeps its line endings as they are (`-text`): git on Windows would otherwise check it out
  with CRLF, and the record wouldn't match.
- When the template changes, nothing is done here right away (the owner, 10 Dec 2026): the
  newest `help_window.py` is copied in the next time KanzonasSVG's own help changes, or when
  the owner asks.
- The help's contents are KanzonasSVG's own: the manual (`kanzonassvg/manual.py`,
  `kanzonassvg/help_es.py`, the same chapter and topic ids in the same order) and its All
  commands chapter (`manual.commands_html`, made from the menus).
- Every change to the help (the manual's text, its All commands chapter) is checked with the
  Kanzonas-Site session before it merges: send it what changes (with a picture when it shows),
  one message per change; it checks the change against SPEC.md and answers. What that check
  may require is only what SPEC.md and the template set (structure, ids, where/shortcut/tip
  lines, menu names as the menu shows them, working links, American spelling); its notes on
  wording or content are suggestions, and how a feature works is for this app and the owner
  (the owner, 10 Dec 2026).
- Tell the Kanzonas-Site session when a change alters what the app keeps or sends (its privacy
  page says so).

## Update schedule
When the app checks for updates by itself (the first start of the day, and 8 AM if it's open;
never otherwise, no retries, and a check that can't reach GitHub always says so with Try again)
is the Kanzonas apps' shared standard, kept in the Kanzonas-Site repository's `updates/` folder
(`updates/SPEC.md`; the owner's decision, 10 Dec 2026). Its code, `kanzonassvg/update_schedule.py`,
is copied in unchanged: never edit it here. Change it there first, then here run
`python tools/update_schedule_source.py <that site commit> --sha256 <its SHA-256>` on a branch
(it records the commit and SHA-256 in `assets/UPDATES_SOURCE.txt`; tests/test_update_source.py
fails if the copy doesn't match that record; `.gitattributes` keeps its line endings), as a
user-facing change checked with the Kanzonas-Site session. Asking GitHub, the update box and
Update now stay this app's own (`kanzonassvg/updates.py`). When the standard changes there,
nothing is done here right away: it's built in with the next release that fixes or upgrades
something anyway.

## Testing (the owner's rule, as in KanzonasPDF and KanzonasCAD: exhaustive on major revisions,
## lighter on minor ones)
Every change, minor (1.0.1, 1.0.2) or major, before pushing:
- `python tools/build_engine.py` (after any change in `core/`).
- `QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -p "test_*.py" -t .`: the unit
  tests, with short runs of the app battery, the tracing quality on the reference pictures
  against the baseline (`tools/quality.py`), and the speed budgets (`tests/test_speed.py`).
- `QT_QPA_PLATFORM=offscreen python run.py --selftest selftest.log`
- The slop check, `python tools/slop_check.py` (also in the unit tests, so every build runs it):
  debugging left in, TODO/FIXME notes, unused imports, functions nothing uses, stray files; in
  what people read, filler and buzzwords ("seamless", "robust", "leverage"...), placeholders,
  British spellings, doubled words; and claims that aren't true (a menu command the help or
  README names that the window doesn't have, a README link to a missing file, a version
  without notes). Fix what it finds; widen its lists when new slop turns up, never narrow them
  to get green.
- After a change in `core/`: `tests/engine_battery.sh 3000 SEED` with one or two seeds (random
  pictures and settings through the engine, with AddressSanitizer, UBSan and leak checks; it
  names the seed and step of each failure, `KZ_STEP=N` reruns one).
- After a change in the window: `python tests/battery_app.py --steps 4000 --seed S` with one or
  two seeds (odd and broken files, then random window actions; the SVG shown must be the trace
  of the picture and settings shown).
- Every build (GitHub) also runs 400 steps of the engine battery with the sanitizers and a new
  seed, the self test inside the finished programs, and installs, updates and uninstalls the
  Windows installer.
- Every night (`.github/workflows/nightly.yml`, 05:23 UTC, and by hand from Actions): the engine
  battery with ASan/UBSan (4 seeds x 3,000) and ThreadSanitizer (2 x 1,000), the fuzzer (20
  minutes), the window battery (2 seeds x 4,000) and the unit tests on Windows and Linux; the
  seeds are the date and a digit (`20261124` + 1-6), new each night and rerun the same way. A
  failure opens (or adds to) one issue labeled `nightly`: treat it as a battery failure: rerun
  the seed, fix the cause with its own regression test, close the issue. A pull request that
  changes nightly.yml runs it too.

A major revision (a new middle number: 1.1, 1.2; or 2.0), before merging, adds the full checks:
`python tools/full_battery.py` (about two hours; writes `docs/test-reports/<version>.md`,
committed with the release): the engine battery with ASan/UBSan (5 seeds x 3,000) and
ThreadSanitizer (2 x 1,000), the fuzzer (30 minutes), the app battery (5 seeds x 4,000), the same
SVG on 1-8 threads, the engine's drawing against Qt's, big pictures (24-100 megapixels), the
window's speed, and the quality check with its time limits. Then, by hand: the installed
Windows program used for a while, and the AppImage on a Linux desktop (the report lists what).
Plus a break-it pass on what's new: new checks in the batteries for each new feature, so the
next runs cover it too.

Rules for all of it:
- Never skip, disable or weaken a test, battery check or budget to get green: fix the cause.
  (A check that was wrong itself, e.g. it expected exact colors from a picture with more colors
  than were asked for, is corrected with the reason in the commit.)
- A bug a battery finds gets its own regression test in the unit tests.
- `tests/reference/quality.json` changes only with a change meant to change tracing, with
  before and after numbers in the commit message.

## Security updates
- `.github/workflows/security-check.yml` runs every Monday (and by hand), as in KanzonasPDF and
  KanzonasCAD: pip-audit on `constraints.txt`, and `tools/check_dependencies.py` for newer
  releases of what reads untrusted pictures: Qt (PySide6_Essentials decodes every picture
  opened; its fixes often have no PyPI advisory) and the Potrace and Autotrace code copied into
  `core/third_party/` (no package manager knows about them). It reports in one open issue labeled
  `security`. Act on it promptly: on a branch, bump the pin in `constraints.txt` (or bring the
  upstream fixes into `core/third_party/`, saying so in its README.md, and update the versions
  in `tools/check_dependencies.py`), read the release notes, and release when the builds are
  green.

## Speed (the owner's priority: fast, efficient, never clunky)
- The window never waits: tracing, reading picture files and drawing (both sides) happen in
  background threads, and the window only shows finished drawings (moved and scaled to the
  current view until the new one is ready). Nothing that can take more than a few
  milliseconds runs on the window's thread.
- SVGs are drawn by the engine (`core/src/drawing.cpp`, `engine.Drawing`), not by Qt's SVG
  renderer: Qt holds Python's lock while it draws, so the window froze whatever thread drew.
  Calls through ctypes let go of the lock: heavy work belongs in the engine.
- The engine uses all cores (`core/src/parallel.h`): independent rows and layers in parallel,
  progress and cancelling only on the calling thread, results in a fixed order (the same SVG
  on any number of threads: `KZ_THREADS=1` runs on one; check with ThreadSanitizer,
  `SAN="-fsanitize=thread ..." tests/engine_battery.sh`).
- The reduced colors are cached by picture and settings: a setting that doesn't change them
  must not reduce them again. The smoothed picture and its color histogram are cached by
  picture and Smooth (another number of colors starts from them). The caches hold two pictures
  (a big picture's quick-preview copy and the picture).
- A big picture (over 3 megapixels) shows a quick preview (a 1-megapixel copy traced) when its
  colors have to be reduced again, then the full trace: the window shows something within a
  few tenths of a second.
- Budgets in `tests/test_speed.py` (several times today's numbers): never weaken one to get
  green. Profile with `KZ_PROFILE=1` (the engine's steps).

## Conventions
- Tracing quality is the point: a change to the engine is measured on real pictures
  (public-domain ones, never a company's logo in the repo) before and after, with the
  numbers in the commit message. Keep colors exact (tests check them to the level).
- The engine stays dependency-free (no GLib, GTK, 2geom, Boost): it must build with Visual
  Studio on Windows and gcc/clang on Linux.
- The SVG is written with a decimal point whatever the locale (Qt sets the C library's).
- Anything platform-specific goes behind `sys.platform` and keeps the other platform's
  behavior the same. The AppImage builds on Ubuntu 22.04 and fails if a bundled file needs a
  newer glibc or C++ runtime.
- American spelling in all user-visible text.
- Updates inside the app (`kanzonassvg/updates.py`, the same design as KanzonasPDF's): copies
  already out there look for the release files by name (`KanzonasSVG-v<version>-setup.exe`,
  `KanzonasSVG-windows.zip` with a `KanzonasSVG/` folder inside, `KanzonasSVG-x86_64.AppImage`),
  for the notes between `<!-- kanzonas-notes -->` marks in the release text, and for the setup's
  AppId and `/RELAUNCH`: never change those, or every installed copy stops updating. An update is
  only ever taken from GitHub's release hosts over https with the sha256 GitHub publishes for
  the file; never loosen that. The Windows build runs the zip swap and the quiet setup on the
  finished program (`tools/test_windows_update.py`).
- Logos: no Kanzonas logo is made or edited here; logos come from the Kanzonas-Site
  repository's `brand/` folder (`brand/make_logos.py`). KanzonasSVG's are copied in unchanged
  (`assets/kanzonassvg-logo.png` for the README, `kanzonassvg/logo.png` for Help > About) and
  `assets/LOGO_SOURCE.txt` records the Kanzonas-Site commit and each file's SHA-256
  (tests/test_logo_source.py fails if a file doesn't match it): to change the logo, change it
  there, copy the new files and update the record. The icons are drawn by `tools/make_icon.py` from the owner's
  cactus and sunflower (`assets/kanzonas-mark-source.png`, from KanzonasPDF, unchanged), as
  KanzonasPDF's are: orange tile and orange "SVG" tag (KanzonasPDF is red, KanzonasCAD
  purple); the installer's icon has the same orange letters on a blue tile.
- Third-party code in `core/third_party/` says where it came from and what was changed in its
  README.md; keep that true.
