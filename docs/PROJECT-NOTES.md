<p align="center"><img src="../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Project notes

Decisions, conventions and tools. Dated facts; newest at the top of each section.

## Decisions

- **Decided Dec 20, 2026:** every Markdown document starts with the patch and ends with the credit line, every code
  file starts with a credit comment, and a commit check (`.githooks/pre-commit`) refuses a commit while `CLAUDE.md`
  is unread since its last change; both follow CMGitR (`modules/repo-format.md`, `modules/checks/`).
- **Decided Dec 20, 2026:** the project follows the CMGitR baseline (mcsyme11-byte/CMGitR, private). Its safety,
  privacy, confidentiality and accuracy rules are the minimum; on everything else, this repository's rules win. The
  Project Record's cover band is Umber (`3B2616`).
- **Decided Nov 29, 2026:** the developer's portfolio shows every design on a 3D prints page that fills itself in.
  After every push that changes a design, GitHub checks every design, draws its picture from its print file and
  publishes a list and the pictures with GitHub Pages (`dev/gallery/`, `.github/workflows/gallery.yml`); the
  portfolio reads them, with no work in the portfolio chat. The tools were copied from the portfolio (commit
  2a7fae2), and this repository is now their master copy.
- **Decided Nov 29, 2026:** the work is split into two chats, Files/Repo and Designs (`CLAUDE.md`, "Chats").
- **Decided Nov 29, 2026:** designs and documents are licensed CC BY-NC 4.0 (print, share and remix with credit, not
  for sale). "MS 3D Printing", the patch and the repository's tools are not covered (`LICENSE.md`).
- **Decided Nov 29, 2026:** the MS 3D Printing mission patch, drawn for the developer's portfolio site, is the
  project's logo, with the ring wording "MS 3D PRINTING"; `brand/` here is its master copy.
- **Decided Nov 29, 2026:** the repository follows the shared format of the developer's other projects, with the
  Project Record (PDF) built by GitHub after every push. No Word files are kept in the repository.
- **Decided Nov 29, 2026:** the repository is public.
- **Decided Nov 29, 2026:** the project's designs live in the GitHub repository mcsyme11-byte/3D-Printing-Files, one
  folder per design, each with its editable source, a print-ready file and its print settings.

## Conventions

- **Design folders:** `designs/<design-name>/`, lowercase with hyphens, copied from `designs/_template/`:
  `source/` (OpenSCAD `.scad` or Python/CadQuery preferred; STEP accepted), `print/` (`.3mf` preferred, `.stl`
  accepted), `images/` (renders or photos), and `README.md` (what it is, files, print settings, versions).
- **`design.json`:** every design has one: `name` (3–40 characters), `summary` (20–140 characters, one plain
  sentence), `status` (`designed`, or `printed` only once it has really been printed), `date`, `version` and `model`
  (the `.3mf` or `.stl` to draw); optional `show` (`false` for test pieces), `turn` (90, 180 or 270), `filament`,
  `layer_mm` and `print_time`. Folders starting with "_" are left out of the gallery.
- **Versions:** a design's README lists its versions (v1, v2…); file names may carry the version when several are
  kept side by side.
- **Printer limits** (Bambu Lab A1): 256 × 256 × 256 mm build volume, 0.4 mm nozzle, 0.20 mm default layer height,
  walls of at least 0.8 mm, overhangs up to about 45° without support, 0.2–0.3 mm clearance per side for fitted parts.
- **No sliced G-code** in the repository; each print is sliced from the `.3mf` in Bambu Studio.
- **Credit line:** `© 2026 Malcolm Syme · mcsyme11@gmail.com`, at the foot of every README.
- **Commit messages:** short and plain English, for example `Add cable-clip v1`.

## Tools

| Tool | Used for |
|---|---|
| Bambu Studio | Slicing and sending prints to the A1 |
| OpenSCAD, or Python with CadQuery | Editable, parametric design source |
| GitHub Actions | The wording check and the Project Record, after every push; the gallery, after every design change |
| GitHub Pages | Publishes the gallery's list and pictures for the portfolio |

## Declined ideas

- Declined ideas: none yet.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
