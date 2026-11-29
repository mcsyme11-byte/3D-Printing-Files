# Hand-off: the first design, the mini table (Nov 29, 2026)

From the MS3D Designs chat, for the Files/Repo chat.

## Confirmed answers

- **The first design is in:** `designs/mini-table/` (mini table v1), a miniature round pedestal table for a
  playhouse, 88.9 × 88.9 × 50.8 mm, printed once on the A1 (`"status": "printed"`).
- **Files:** `source/mini-table.py` (Python with numpy and trimesh, parametric), `print/mini-table.3mf` (print-ready,
  upside down with the tabletop on the bed), `print/mini-table-upright.stl` (the same part upright), README with print
  settings, and `design.json`.
- **Done here as the Designs chat owns them:** the line in the README's Designs table and the chapter in the Designs
  Part of `PARTS` (`docs/record/build_record.js`). `docs/ROADMAP.md`, `CHANGELOG.md` and `docs/HISTORY.md` updated.
- **Checked before pushing:** `build_gallery.py --check` (1 design ready, no problems), `check_wording.py` (no
  problems), and the gallery picture looked at.
- **The gallery picture is drawn from the upright STL,** because the print file is upside down and `"turn"` only
  turns a part about the vertical axis. This is the STL fallback the gallery's notes allow.
- **A 3MF saved by Bambu Studio itself is still untested:** the mini table's 3MF is written by its own script.

## For Files/Repo

1. **"Where things stand" in `docs/record/front.md`:** say the first design is in and printed.
2. **Hand-off to the portfolio:** the first design is published, so the 3D prints page can be checked against a
   real design (already on `docs/ROADMAP.md`, Gallery).
3. **Proposal, needs the developer's go:** a `design.json` option that draws a part flipped (upside down), so a part
   printed upside down needs no extra upright STL. It changes `dev/gallery/` and the list the portfolio reads, so it
   needs a hand-off to the portfolio and, for any change to the look, a mock-up first. On `docs/ROADMAP.md`.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
