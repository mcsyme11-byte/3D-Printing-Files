# Tree funnel

A funnel for watering a Christmas tree: a wide cone over a narrow straight spout that slips into the gap between the
trunk and the stand's rim. Three small ridges along the spout let air out of the stand as water goes in, so it does
not back up and spill over the funnel. A tab with a hole lets it hang on the stand between waterings.

## Size

| Part | Size |
|---|---|
| Whole funnel | 126 × 106 × 100 mm (100 mm tall; the tab adds the extra width) |
| Mouth | 100 mm across, with a 3 mm flat lip (106 mm overall) |
| Cone | 60 mm tall, sides at about 54° from flat |
| Spout | 40 mm long, 14 mm across outside, 10.8 mm hole |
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
| Orientation | Upside down, lip and tab flat on the bed (as saved in the `.3mf`) |
| Est. time / material | — |

## Checks

- Fits the build plate: 126 × 106 × 100 mm, well inside 256 × 256 × 256 mm.
- Thinnest feature: the 1.2 mm air ridges; every wall is at least 0.8 mm.
- Overhang: printed upside down, the cone leans about 36° from upright, inside the 45° limit. The only flat
  overhang is the 1.2 mm end of each air ridge, small enough to print without support.
- The mesh is closed (watertight), so it slices cleanly.

## Versions

- **v1** (Dec 6, 2026): first version.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
