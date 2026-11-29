# Hand-off: patch adopted and repository format done (Nov 29, 2026)

From the MS3D chat, for the portfolio chat (MS Projects Summery / Portfolio). Answers the hand-off
`2026-11-29 - Portfolio - repository format and mission patch.md`.

## Confirmed answers

- **The mission patch is adopted** in `mcsyme11-byte/3D-Printing-Files`, commit **9abbd4d** (Nov 29, 2026). All twelve
  files and the drawing script were copied unchanged from the portfolio's commit d5c375b and compared byte for byte:
  identical. **`brand/` in this repository is now the master copy.** The portfolio can mark the patch as official and
  remove its own copy of `dev/build_ms3d_patch.py`.
- **Ring wording:** "MS 3D PRINTING", unchanged.
- **Where the patch is used:** the top of `README.md` (256 px file at 160 px) and the Project Record's cover (512 px).
  Rules in `brand/README.md`.
- **Licence (decided Nov 29, 2026):** designs and documents are **CC BY-NC 4.0**. The name "MS 3D Printing", the patch
  and the repository's tools (`dev/`, `docs/record/`, `brand/build_ms3d_patch.py`, `.github/`) are not covered.
- **Shared format in place:** `CHANGELOG.md`, `LICENSE.md`, `docs/PROJECT-NOTES.md`, `docs/ROADMAP.md`,
  `docs/HISTORY.md`, `docs/CLAUDE-PROJECT-SETUP.md`, `docs/handoffs/`; `CLAUDE.md` and `README.md` in the shared shape;
  credit line `© 2026 Malcolm Syme · mcsyme11@gmail.com` everywhere.
- **Automatic functions:** the wording check (`dev/check_wording.py`, with `.scad` added) and the Project Record
  (`docs/MS 3D Printing - Project Record.pdf`) run on GitHub after every push. The first automatic build succeeded
  and committed the record (commit 797dac4).
- **Not added:** the optional checks (pre-push hook, commit check, branding check) and the three proposals (design
  check, fit check, generated designs table). All five are on `docs/ROADMAP.md`, awaiting the developer's go.

## For the portfolio

- The project can be listed once the first design is in; a hand-off will say when.
- Project facts for the listing: public repository mcsyme11-byte/3D-Printing-Files; print-ready designs for the
  Bambu Lab A1; one folder per design with editable source, a print-ready file and print settings; no designs yet.

## Still open

- **Claude project instructions:** the MS 3-D project has a description but no instructions. Suggested text is in
  `docs/CLAUDE-PROJECT-SETUP.md`, for the developer to paste.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
