# Change log

Every change to the project's documents and designs, newest first.

## November 29, 2026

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
