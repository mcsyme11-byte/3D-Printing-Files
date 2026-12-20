<p align="center"><img src="../../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Mini table

A miniature round pedestal table for a playhouse: a round top on a single post with a small round foot, printed as
one piece. Curved joints (3 mm fillets) where the post meets the top and the foot make it stronger and softer to the
eye. The dimensions were set in inches from a hand sketch and the model is exported in millimetres.

## Size

| Part | Diameter | Thickness / height |
|---|---|---|
| Top | 88.9 mm (3.5 in) | 12.7 mm (0.5 in) |
| Post | 12.7 mm (0.5 in) | 31.75 mm (1.25 in) |
| Foot | 38.1 mm (1.5 in) | 6.35 mm (0.25 in) |
| **Whole table** | 88.9 × 88.9 mm | **50.8 mm (2.0 in) tall** |

## Files

| File | Purpose |
|---|---|
| `source/mini-table.py` | Editable source (Python with numpy and trimesh); all dimensions at the top |
| `print/mini-table.3mf` | Print-ready model for Bambu Studio, already upside down (tabletop on the bed) |
| `print/mini-table-upright.stl` | The same part standing upright; the gallery draws this one |
| `design.json` | The design's entry in the portfolio's gallery |

To change the table, edit the numbers at the top of `source/mini-table.py` and run `python3 mini-table.py`; it
rewrites both print files.

## Print settings (Bambu Lab A1)

| Setting | Value |
|---|---|
| Filament | Wood PLA as printed (plain PLA or PETG also suit) |
| Nozzle | 0.4 mm |
| Layer height | 0.20 mm |
| Walls | 2 |
| Infill | 15% (Bambu Studio default) |
| Supports | **Tree (auto)**, under the foot only |
| Orientation | Upside down, tabletop flat on the bed (as saved in the `.3mf`) |
| Est. time / material | About 2 h (as printed) / weight not recorded |

**Why supports:** printed upside down, the foot stands out about 10 mm past the curved joint as a flat ledge, which
is past the A1's 45° limit. Tree supports catch only that ledge and snap off cleanly. Printed the right way up, the
tabletop would overhang 38 mm instead, so upside down is the better orientation.

## Checks

- Fits the build plate: 88.9 × 88.9 × 50.8 mm, well inside 256 × 256 × 256 mm.
- Thinnest section: the 6.35 mm foot, well over the 0.8 mm minimum wall.
- Overhang: the foot's ledge needs supports (noted above); everything else prints without.
- The mesh is closed (watertight), so it slices cleanly.

## Versions

- **v1** (Nov 29, 2026): first version; printed in wood PLA, about 2 h.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
