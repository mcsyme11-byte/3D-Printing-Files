<p align="center"><img src="../../brand/export/ms3d-patch-128.png" width="96" height="96" alt="MS 3D Printing mission patch"></p>

# Tree funnel

A funnel for watering a Christmas tree: a small cone over a long, narrow straight spout that reaches down under the
lowest branches and slips into the gap between the trunk and the stand's rim. Three small ridges along the spout let air out of the stand as water goes in, so it does
not back up and spill over the funnel. A tab with a hole lets it hang on the stand between waterings.

## Size

| Part | Size |
|---|---|
| Whole funnel | 86 × 66 × 140 mm (140 mm tall; the tab adds the extra width) |
| Mouth | 60 mm across, with a 3 mm flat lip (66 mm overall) |
| Cone | 38 mm tall (40 mm with the lip), sides at about 59° from flat |
| Spout | 100 mm long, 14 mm across outside, 10.8 mm hole |
| Wall | 1.6 mm; lip and tab 2 mm |
| Air ridges | 3, each 1.2 mm, along the spout |
| Hanging tab | 16 mm wide, 7 mm hole |

## Files

| File | Purpose |
|---|---|
| `source/tree-funnel.py` | Editable source (Python with numpy, trimesh and manifold3d); all dimensions at the top |
| `print/tree-funnel.3mf` | Print-ready model for Bambu Studio, upside down (lip and tab on the bed, spout up) |
| `print/tree-funnel-upright.stl` | The same part the way it is used; the gallery draws this one |
| `design.json` | The design's entry in the portfolio's gallery |

To change the funnel, edit the numbers at the top of `source/tree-funnel.py` and run `python3 tree-funnel.py`; it
rewrites both print files.

## Print settings (Bambu Lab A1)

| Setting | Value |
|---|---|
| Filament | PLA or PETG (PETG holds up better to water; avoid wood-filled PLA, which can seep) |
| Nozzle | 0.4 mm |
| Layer height | 0.20 mm |
| Walls | 4 (fills the 1.6 mm wall solid, so it does not leak) |
| Infill | 15% (only the lip and tab have any) |
| Supports | None |
| Orientation | Upside down, lip and tab flat on the bed, spout standing 100 mm up (as saved in the `.3mf`) |
| Est. time / material | — |

## Checks

- Fits the build plate: 86 × 66 × 140 mm, well inside 256 × 256 × 256 mm.
- Thinnest feature: the 1.2 mm air ridges; every wall is at least 0.8 mm.
- Overhang: printed upside down, the cone leans about 31° from upright, inside the 45° limit. The only flat
  overhang is the 1.2 mm end of each air ridge, small enough to print without support.
- The mesh is closed (watertight), so it slices cleanly.

## Versions

- **v1** (Dec 6, 2026): first version, 100 mm tall with a 40 mm spout and a 100 mm mouth; not printed.
- **v2** (Dec 6, 2026): spout lengthened to 100 mm to reach under the lowest branches, cone reduced to a 60 mm mouth;
  140 mm tall overall. Printed and in use (Dec 6, 2026).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
