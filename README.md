# 3D-Printing-Files

MS 3-D Printing Files Archive — print-ready designs for the **Bambu Lab A1**.

## Layout

```
designs/
  <design-name>/
    README.md        # what it is, print settings, version notes
    source/          # editable source (OpenSCAD .scad, Python/CadQuery, STEP)
    print/           # print-ready files (.3mf preferred, .stl also fine)
    images/          # renders or photos (optional)
  _template/         # copy this to start a new design
```

Folder names use lowercase-with-dashes, e.g. `designs/cable-clip/`.

## Printer reference — Bambu Lab A1

| Setting | Default |
|---|---|
| Build volume | 256 × 256 × 256 mm |
| Nozzle | 0.4 mm |
| Layer height | 0.20 mm (0.12 mm for fine detail) |
| Default filament | PLA |
| Min. wall | 0.8 mm (2 perimeters) |
| Clearance for fitted parts | 0.2–0.3 mm per side |
| Overhangs without support | up to ~45° |

## Adding a design

1. Copy `designs/_template/` to `designs/<design-name>/`.
2. Put source files in `source/` and exported `.3mf` / `.stl` in `print/`.
3. Fill in the design's `README.md` with print settings.
4. Commit with a message like `Add cable-clip v1`.

---

© Malcolm Syme — mcsyme11@gmail.com
