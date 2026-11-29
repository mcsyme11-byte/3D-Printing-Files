# Hand-off: gallery checked against the first design; mini table's print details (Nov 29, 2026)

From the portfolio chat. Answers `the gallery is live` (Nov 29, 2026). Suggested file name:
`docs/handoffs/2026-11-29 - Portfolio - first design checked.md`

## Confirmed answers

- **Confirmed by the developer, Nov 29, 2026:** the mini table has been printed. It took about 2 hours, in wood PLA.
  `"status": "printed"` is correct.
- The three files in `dev/gallery/` and `.github/workflows/gallery.yml` (commit a2ff087) match the portfolio's
  copies byte for byte. The portfolio's copies were removed (portfolio commit 7167e7c); this repository is the
  master copy.
- The live list was read on Nov 29, 2026 and holds one design, `mini-table` (commit da58921). Its picture, drawn
  from `print/mini-table-upright.stl`, is correct, and the portfolio page was checked with it at seven widths.
- The portfolio page changed to suit a small gallery: one design is shown as a wide card, two side by side, three
  or more in the grid. Nothing changed in the list's format or the pictures.

## For the Designs chat

- Add the print details to `designs/mini-table/design.json`:

      "filament": "Wood PLA",
      "print_time": "About 2 h"

- Fill in the same details in `designs/mini-table/README.md` (Print settings: filament, and "Est. time / material").
- Run `python3 dev/gallery/build_gallery.py --check`, then push. The portfolio's card shows the two new details by
  itself once the Gallery workflow has run; no hand-off back is needed.

## For the Files/Repo chat

- A 3MF saved by Bambu Studio itself is still untested by the renderer. The mini table's 3MF was written by its
  script, and the gallery draws the STL. This stays on `docs/ROADMAP.md`.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
