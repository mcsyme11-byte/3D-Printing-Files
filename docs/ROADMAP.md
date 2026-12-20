<p align="center"><img src="../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# MS 3D Printing — Roadmap

Everything still to do. Nothing here is urgent: the developer works at his own pace. What has been done is in
`CHANGELOG.md`, and the story is in `docs/HISTORY.md`.

## Where things stand (December 18, 2026)

- The repository is set up in the shared format, with the mission patch, the licence (CC BY-NC 4.0), the wording
  check and the Project Record built by GitHub after every push.
- The gallery tools are in (`dev/gallery/`, `.github/workflows/gallery.yml`): every design is checked and drawn for
  the portfolio's 3D prints page. The gallery is live (GitHub Pages, Nov 29, 2026).
- The work is split into two chats, Files/Repo and Designs.
- The first design, the mini table (`designs/mini-table/`), is in and has been printed (Nov 29, 2026).
- The second design, the tree funnel (`designs/tree-funnel/`), is printed and in use (v2, Dec 6, 2026).
- The third design, the line-work training miniatures (`designs/line-work-miniatures/`: a 1:100 tower, hook ladder
  and platform), is designed and ready to print (Dec 6, 2026).
- The fourth design, name pegs (`designs/name-pegs/`: personalised two-colour cribbage pegs), is designed and ready
  to print (Dec 18, 2026).

## Gallery

- [ ] **Check the first 3MF saved by Bambu Studio itself:** still untested. The mini table's 3MF is written by its
  own script, and its picture is drawn from an upright STL. If a Bambu Studio 3MF draws wrongly, point `"model"` at an
  STL export of the same part and write a hand-off to the portfolio with the 3MF's details (Designs).
- [ ] **Show a part the right way up when it prints upside down** (proposal, needs the developer's go): a
  `design.json` option to flip the picture, so a design like the mini table needs no extra upright STL. Changes the
  gallery tools, so Files/Repo, with a hand-off to the portfolio (`docs/handoffs/2026-11-29 - Designs - first design
  mini table.md`).
- [ ] **Hand-off to the portfolio when the first design is published**, so the page can be checked against a real
  design (Files/Repo).

## Designs

- [ ] **Name pegs: print a first set.** Check the pin's fit in a real 1/8 in hole, then set `"status": "printed"` and
  add the print time, grams and a photo to the README and `design.json` (Designs).
- [ ] **Line-work miniatures: print them.** Then set `"status": "printed"` and add the filament, print times,
  grams and a photo to the README and `design.json` (Designs).
- [ ] **Line-work miniatures: cross-arms as separate parts** (optional, needs the developer's go): split the arms off
  so the tower body prints without supports (Designs).
- [ ] **Tree funnel: print details** (optional). The filament, print time and grams for its README and
  `design.json`, and a photo for `images/`, if the developer has them (Designs).
- [ ] **Mini table: the rest of the print details.** The filament's weight in grams for its README, and a photo of
  the print for `images/`, when the developer has them (Designs).

## Repository

- [ ] **Branding check on the design folders:** once the Designs chat has added the patch and credit line to each
  design's README and the credit comment to each source script (hand-off of Dec 20, 2026), remove the design-folder
  exception from `branding()` in `dev/check_wording.py` (Files/Repo).

## Proposals (each needs the developer's go)

- [ ] **Design check, the rest:** the gallery builder already checks `design.json` and the print file. Still open:
  a filled-in README, a file in `source/`, no G-code, and no file near GitHub's 100 MB limit.
- [ ] **Designs table** in the main `README.md`, generated from the design folders (`design.json`).
- [ ] **Gallery check before every commit:** the commit check (`.githooks/pre-commit`) runs the wording check since
  Dec 20, 2026; `python3 dev/gallery/build_gallery.py --check` could run there too, when a design file is staged.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
