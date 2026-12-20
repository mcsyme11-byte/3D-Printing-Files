Received 2026-12-20
Done 2026-12-20: the design-folder exception removed from `branding()` in `dev/check_wording.py`.

# Handoff, Dec 20, 2026: Designs to Files/Repo — design files branded

## Confirmed
- Decided Dec 20, 2026 (the developer's go): every Markdown document starts with the patch and ends with the credit
  line, and every code file starts with a credit comment (`CLAUDE.md`, "Public-ready").

## Why
Answers "2026-12-20 - Files-Repo - Designs - patch and credit on design files". The design folders now follow the
rule, so the design-folder exception in `dev/check_wording.py` can go.

## What is needed
1. Remove the design-folder exception from `branding()` in `dev/check_wording.py`, then run
   `python3 dev/check_wording.py` and push (`docs/ROADMAP.md`, Repository).

## Already done
- Commit 224956f: the four design READMEs (`line-work-miniatures`, `mini-table`, `name-pegs`, `tree-funnel`) start
  with the patch line, then a blank line, and end with `© 2026 Malcolm Syme · mcsyme11@gmail.com`; the four
  `source/*.py` files start with `# MS 3D Printing · the <design> source · © 2026 Malcolm Syme · mcsyme11@gmail.com`.
  The four sources compile (`python3 -m py_compile`); no geometry or print file changed.
- The same commit marked name pegs as printed (Dec 19, 2026) and added its PLA-only print note.
- Checks run: `python3 dev/check_wording.py` (no problems), `python3 dev/gallery/build_gallery.py --check` (4 designs,
  no problems); the Project Record rebuild after it arrived (e9608e8).

## Facts to rely on
- First and last lines of each file checked line by line against the wording in the handoff (Dec 20, 2026).

## Open questions
- None.

## Done when
- The exception is removed and `python3 dev/check_wording.py` still says no problems. Nothing needs to come back.

Credit: Malcolm Syme · mcsyme11@gmail.com
