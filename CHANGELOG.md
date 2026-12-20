<p align="center"><img src="brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Change log

Every change to the project's documents and designs, newest first.

## December 20, 2026

- **Branding check on every design:** the design READMEs and source scripts carry the patch and credit (commit
  224956f), so `dev/check_wording.py` now checks the design folders too.
- **Name pegs printed:** three plates of three pegs printed Dec 19, 2026; marked as printed in its README,
  `design.json` and the README's Designs table, with the sliced time and grams per plate. Print note added: both colours
  must be PLA, since PLA letters did not bond to a PETG base. The pin's fit in a real board is still to be tried.
- **Design files branded:** the four design READMEs now start with the patch, and their Python sources start with a
  credit comment, as decided Dec 20, 2026. No geometry changed.
- **Branding on every document:** the patch on the first line and `© 2026 Malcolm Syme · mcsyme11@gmail.com` as the
  last line of every repository document (design READMEs follow from the Designs chat); a credit comment in
  `brand/build_ms3d_patch.py`. `dev/check_wording.py` now checks both, and takes `--files`.
- **Commit check:** `.githooks/pre-commit`, `dev/read-rules.sh` and `dev/setup-workspace.sh`, adapted from CMGitR's
  checks template: no commit while `CLAUDE.md` is unread since its last change, or while the staged files fail the
  wording check.
- **Change log** sections put back in newest-first order (December 8 was above December 19).
- **CMGitR adopted:** `CLAUDE.md` and `docs/CLAUDE-PROJECT-SETUP.md` point to the CMGitR baseline
  (mcsyme11-byte/CMGitR); its safety, privacy, confidentiality and accuracy rules are the minimum, and this
  repository's own rules win on everything else.
- **Project Record cover colour:** Umber (`3B2616`), from CMGitR's `modules/project-record/COLOURS.md`; the rest of
  the record keeps the shared navy and brass.

## December 19, 2026

- **Name pegs:** outlines are simplified by 0.005 mm to remove micro-edges from the font, which could round into
  zero-area triangles in the print file; coordinates are written to 0.00001 mm; part names can carry a filament note.
  Same shape and size.

## December 18, 2026

- **New design: name pegs v1** (`designs/name-pegs/`): personalised two-colour cribbage pegs, a raised name in
  Poppins Bold on a matching base, with a 16 mm octagonal tapered pin that wedges about 10 mm into a standard 1/8 in
  hole; prints flat with no supports, the colour changing once at 3.2 mm. Python source that makes a plate for any
  name, an example plate ("Alex"), README with print settings and `design.json`. Added to the README's Designs table
  and the Project Record.

## December 8, 2026

- **Credit wording:** the Project Record credits the developer with the design, direction and testing, and states the
  AI assistance once (the code is written with Claude, an AI coding assistant); its cover reads "Compiled
  automatically". The rule is in `CLAUDE.md`.

## December 6, 2026

- **Line-work miniatures:** every print file now opens centred on the A1's 256 × 256 mm plate;
  `line-work-set.3mf` prints the tower, hook ladder and platform together in one run.
- **New design: line-work training miniatures v1** (`designs/line-work-miniatures/`): a 1:100 lattice tower
  (128 × 72 × 243.2 mm on a base plate), hook ladder A (twin J-hooks) and platform B (ladder-style deck with a line
  hook), chosen from three versions of each; tree supports under the cross-arms and hook tips. Python source with the
  alternatives, a `.3mf` per part and one for the set, an assembled `.stl` for the gallery's picture, README with
  print settings and `design.json`. Added to the README's Designs table and the Project Record.
- **Tree funnel v2 printed** and in use; marked as printed in its README, `design.json` and the README's Designs
  table.
- **Tree funnel v2:** spout lengthened from 40 mm to 100 mm to reach under the lowest branches, cone reduced from a
  100 mm to a 60 mm mouth; 86 × 66 × 140 mm overall, still no supports. Print files, README and `design.json` updated.
- **New design: tree funnel v1** (`designs/tree-funnel/`): a funnel for watering a Christmas tree stand, 100 mm
  tall with a 100 mm mouth and a 14 mm spout, air ridges on the spout and a hanging tab; prints upside down with no
  supports. Python source, print-ready `.3mf`, an upright `.stl` for the gallery's picture, README with print
  settings and `design.json`. Added to the README's Designs table and the Project Record.

## November 29, 2026

- **Mini table print details:** printed in wood PLA in about 2 h, added to its README and `design.json` (shown on the
  portfolio's card). Hand-off from the portfolio recorded
  (`docs/handoffs/2026-11-29 - Portfolio - first design checked.md`).
- **First design: mini table v1** (`designs/mini-table/`): a miniature round pedestal table for a playhouse, 88.9 ×
  88.9 × 50.8 mm, one piece with 3 mm curved joints; printed upside down with tree supports under the foot. Python
  source, print-ready `.3mf`, an upright `.stl` for the gallery's picture, README with print settings and
  `design.json`. Added to the README's Designs table and the Project Record. Hand-off to Files/Repo
  (`docs/handoffs/2026-11-29 - Designs - first design mini table.md`).
- **Gallery live:** GitHub Pages set to GitHub Actions; the first Gallery run published the empty list. Hand-off to
  the portfolio (`docs/handoffs/2026-11-29 - Files-Repo - gallery is live.md`).
- **Gallery for the portfolio's 3D prints page:** `dev/gallery/build_gallery.py`, `dev/gallery/render_design.py` and
  `.github/workflows/gallery.yml` copied unchanged from the portfolio (commit 2a7fae2). Every design now has a
  `design.json` (example in `designs/_template/`); GitHub checks every design, draws its picture and publishes them
  with GitHub Pages. `_site/` added to `.gitignore`.
- **Two chats:** the work is split into Files/Repo and Designs (`CLAUDE.md`, `docs/CLAUDE-PROJECT-SETUP.md`, which
  now holds the project's instructions as pasted).
- **Hand-off to the portfolio:** the patch is adopted here (commit 9abbd4d) and this repository is its master copy
  (`docs/handoffs/2026-11-29 - MS3D - patch adopted and repository format done.md`).
- **Shared repository format:** the repository now follows the format of the developer's other projects (modelled on
  Project Alpha): `CHANGELOG.md`, `LICENSE.md`, `docs/PROJECT-NOTES.md`, `docs/ROADMAP.md`, `docs/HISTORY.md`,
  `docs/CLAUDE-PROJECT-SETUP.md` and `docs/handoffs/`; `CLAUDE.md` and `README.md` rewritten to the shared shape.
- **Project Record and wording check:** `docs/record/` and `.github/workflows/project-record.yml` added, so GitHub
  runs `dev/check_wording.py` and rebuilds `docs/MS 3D Printing - Project Record.pdf` after every push.
- **Mission patch adopted** (`brand/`), copied unchanged from the portfolio site (commit d5c375b); it opens the README
  and the Project Record's cover.
- **Licence:** designs and documents under CC BY-NC 4.0; the name, patch and tools not covered.
- **Credit line** changed everywhere to `© 2026 Malcolm Syme · mcsyme11@gmail.com`.
- **Repository set up:** design folder template (`designs/_template/`), printer reference, `.gitignore` (no sliced
  G-code) and `.gitattributes` (3D files as binary).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
