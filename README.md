<p align="center"><img src="brand/export/ms3d-patch-256.png" width="160" height="160" alt="MS 3D Printing mission patch"></p>

# MS 3D Printing

**Print-ready designs for the Bambu Lab A1, by Malcolm Syme.** Each design comes with its editable source, a
print-ready file and the settings it was printed with, and is checked against the printer's limits before it is
added. Every design is also shown on the developer's portfolio, on the
[3D prints page](https://mcsyme11-byte.github.io/prints/), a minute or two after it is pushed.

## Designs

| Design | What it is | Status |
|---|---|---|
| [Name pegs](designs/name-pegs/) | Personalised two-colour cribbage pegs with a tapered pin for standard 1/8 in holes | Designed (v1) |
| [Line-work training miniatures](designs/line-work-miniatures/) | A 1:100 lattice tower, hook ladder and insulated platform for showing helicopter line-work ideas | Designed (v1) |
| [Tree funnel](designs/tree-funnel/) | A funnel with a narrow spout for watering a Christmas tree stand | Printed (v2) |
| [Mini table](designs/mini-table/) | A miniature round pedestal table for a playhouse, printed as one piece | Printed (v1) |

## Printer reference: Bambu Lab A1

| Setting | Default |
|---|---|
| Build volume | 256 × 256 × 256 mm |
| Nozzle | 0.4 mm |
| Layer height | 0.20 mm (0.12 mm for fine detail) |
| Default filament | PLA |
| Minimum wall | 0.8 mm (2 perimeters) |
| Clearance for fitted parts | 0.2–0.3 mm per side |
| Overhangs without support | up to about 45° |

## What's here

| Path | What it is |
|---|---|
| [`designs/`](designs/) | One folder per design: `source/`, `print/`, `images/` and a README with print settings |
| [`designs/_template/`](designs/_template/) | The folder to copy for a new design, with an example `design.json` |
| [`dev/gallery/`](dev/gallery/) | Checks every design and draws its picture for the portfolio's gallery |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | Everything still to do |
| [`docs/HISTORY.md`](docs/HISTORY.md) | How the project came about |
| [`docs/PROJECT-NOTES.md`](docs/PROJECT-NOTES.md) | Decisions, conventions and tools |
| [`CHANGELOG.md`](CHANGELOG.md) | Every change, newest first |
| [`brand/`](brand/) | The MS 3D Printing mission patch |
| [`docs/MS 3D Printing - Project Record.pdf`](docs/) | The whole project in one document, rebuilt automatically after every update |

## Adding a design

1. Copy `designs/_template/` to `designs/<design-name>/` (lowercase, words joined by hyphens, for example
   `designs/cable-clip/`).
2. Put the editable source in `source/` (OpenSCAD or Python/CadQuery preferred, STEP accepted) and the print-ready
   `.3mf` or `.stl` in `print/`.
3. Fill in the design's `README.md`, including the print-settings table, and its `design.json` (name, summary,
   status, date, version and the print file to draw).
4. Check the part fits the build plate, has walls of at least 0.8 mm and no unsupported overhang past about 45°.
5. Run `python3 dev/gallery/build_gallery.py --check`.
6. Commit with a short message such as `Add cable-clip v1`.

## Licence

Designs and documents: CC BY-NC 4.0 (print, share and remix with credit, not for sale). The name and patch are not
covered. See [`LICENSE.md`](LICENSE.md).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com · MS 3D Printing and its patch are marks of Malcolm Syme.
