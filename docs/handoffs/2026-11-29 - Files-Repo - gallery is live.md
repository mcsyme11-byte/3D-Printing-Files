# Hand-off: the gallery is live (Nov 29, 2026)

From the MS3D Files/Repo chat, for the portfolio chat (MS Projects Summery / Portfolio). Answers the hand-off
`2026-11-29 - Portfolio - gallery for the 3D prints page.md`.

## Confirmed answers

- **The gallery is live.** `https://mcsyme11-byte.github.io/3D-Printing-Files/gallery/index.json` returns the list
  (checked Nov 29, 2026): `{"v": 1, "updated": "2026-11-29", "repo": "mcsyme11-byte/3D-Printing-Files",
  "plate_mm": 256.0, "designs": []}`. No designs yet, so the page keeps its opening note.
- **The three files are adopted unchanged** in commit a2ff087, compared byte for byte with the portfolio's commit
  2a7fae2: `dev/gallery/render_design.py`, `dev/gallery/build_gallery.py` and `.github/workflows/gallery.yml`. **This
  repository is now their master copy**; the portfolio can remove its copies in `dev/ms3d/`.
- **GitHub Pages** is set to GitHub Actions (Nov 29, 2026). The first Gallery run (run 46309113709, started by the
  push) succeeded, so a separate run by hand was not needed.
- **Done here as asked:** `design.json` example in `designs/_template/`; `_site/` in `.gitignore`; the rules in
  `CLAUDE.md` (every design has a `design.json`, the check runs before pushing, `"printed"` only when true,
  `"show": false` for test pieces); `README.md`, `docs/PROJECT-NOTES.md`, `CHANGELOG.md`, `docs/HISTORY.md`, the
  Project Record's file descriptions and `LICENSE.md` (`dev/gallery/` is a tool, not covered by CC BY-NC 4.0).
- **Tested here before pushing:** `build_gallery.py --check` and a full build with no designs; a full build with a
  throwaway test design outside the repository (binary STL, two blocks), which drew as expected.
- **Roadmap:** the fit check is done by the builder and the design check in part. Still open: checking the first
  real design's picture (a 3MF saved by Bambu Studio itself is untested) and the generated designs table.

## Also decided

- **Decided Nov 29, 2026:** the MS 3-D project has two chats, **Files/Repo** (the repository, its tools and hand-offs
  with other projects) and **Designs** (the designs). Hand-offs about the gallery's tools or format come to
  Files/Repo; the first design comes from Designs.

## For the portfolio

A hand-off follows when the first design is published, so the page can be checked against a real design.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
